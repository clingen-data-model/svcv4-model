"""Load practice-variant bundles, index their evidence lines, build pvs-index.json (spec §2.4)."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from svcv4_model.assessment import UNSCORED_OUTCOMES

SUPPORTED_BUNDLE_FORMATS = frozenset({"0.1.0"})


@dataclass(frozen=True)
class LineRef:
    slug: str
    code: str
    id: str
    anchor: str
    pointer: str
    parent_code: str | None
    parent_anchor: str | None
    status: str  # scored | ND | NA | NE | not selected
    score: float | None
    n_child_lines: int
    data_items: tuple[dict, ...]
    line: dict


def load_bundles(root: Path) -> dict[str, dict]:
    """Read ``<root>/<slug>/bundle.json`` for every slug, refusing unknown formats."""
    out: dict[str, dict] = {}
    for path in sorted(root.glob("*/bundle.json")):
        try:
            bundle = json.loads(path.read_text())
        except json.JSONDecodeError as e:
            raise ValueError(f"{path}: invalid JSON: {e}") from e
        fmt = bundle.get("bundleFormat")
        if fmt not in SUPPORTED_BUNDLE_FORMATS:
            raise ValueError(
                f"{path}: bundleFormat {fmt!r} not in {sorted(SUPPORTED_BUNDLE_FORMATS)}"
            )
        out[path.parent.name] = bundle
    return out


def selected_code(line: dict) -> str | None:
    """The code of the child line a scored ``select_one`` line selected (its outcome)."""
    if line.get("specifiedBy", {}).get("methodType") != "select_one":
        return None
    if "scoreOfEvidenceProvided" not in line:
        return None
    return line.get("evidenceOutcome", {}).get("primaryCoding", {}).get("code")


def _status(slug: str, line: dict, parent: dict | None) -> str:
    """``ND`` / ``NA`` / ``NE`` for an unscored line with that coded outcome; ``not selected``
    for a family line whose ``select_one`` parent selected another child; else ``scored``."""
    score = line.get("scoreOfEvidenceProvided", line.get("score"))
    if score is None and "evidenceOutcome" in line:
        code = line["evidenceOutcome"]["primaryCoding"]["code"]
        if code not in UNSCORED_OUTCOMES:
            raise ValueError(f"{slug}: unexpected evidenceOutcome code {code!r}")
        return code
    picked = selected_code(parent) if parent else None
    if picked is not None and picked != line["specifiedBy"]["name"]:
        return "not selected"
    return "scored"


def _children_key(line: dict) -> str:
    if "hasEvidenceLines" in line and "hasEvidenceItems" in line:
        code = line.get("specifiedBy", {}).get("name", "?")
        raise ValueError(f"line {code} has both hasEvidenceLines and hasEvidenceItems")
    return "hasEvidenceLines" if "hasEvidenceLines" in line else "hasEvidenceItems"


def _escape(key: str) -> str:
    return key.replace("~", "~0").replace("/", "~1")


def bundle_parents(lines: list[LineRef], slug: str) -> dict[str, str]:
    """Map each line's code to its parent line's code, for one bundle."""
    return {x.code: x.parent_code for x in lines if x.slug == slug and x.parent_code}


def index_lines(bundles: dict[str, dict]) -> list[LineRef]:
    """Every evidence line (and the root Statement) in every bundle, parents first."""
    out: list[LineRef] = []

    def walk(slug, line, path, pointer, parent, taken):
        code = line["specifiedBy"]["name"]
        base = "line-" + ".".join([*path, code])
        anchor, n = base, 1
        while anchor in taken:
            n += 1
            anchor = f"{base}-{n}"
        taken.add(anchor)
        key = _children_key(line)
        items = line.get(key, [])
        score = line.get("scoreOfEvidenceProvided", line.get("score"))
        ref = LineRef(
            slug=slug,
            code=code,
            id=line["specifiedBy"]["id"],
            anchor=anchor,
            pointer=pointer,
            parent_code=parent.code if parent else None,
            parent_anchor=parent.anchor if parent else None,
            status=_status(slug, line, parent.line if parent else None),
            score=score,
            n_child_lines=sum(1 for i in items if i.get("type") == "EvidenceLine"),
            data_items=tuple(i for i in items if i.get("type") == "DataItem"),
            line=line,
        )
        out.append(ref)
        for i, item in enumerate(items):
            if item.get("type") == "EvidenceLine":
                walk(slug, item, [*path, code], f"{pointer}/{key}/{i}", ref, taken)

    for slug, bundle in sorted(bundles.items()):
        statements = bundle["classification"]
        if len(statements) != 1:
            raise ValueError(f"{slug}: expected one Statement, found {len(statements)}")
        sid, statement = next(iter(statements.items()))
        walk(slug, statement, [], f"#/classification/{_escape(sid)}", None, set())
    return out


def build_index(bundles: dict[str, dict], lines: list[LineRef]) -> dict:
    """The pvs-index.json content: lines, data items, records and concepts (§2.4)."""
    formats = {b["bundleFormat"] for b in bundles.values()}
    if len(formats) > 1:
        raise ValueError(f"bundles mix bundleFormat values {sorted(formats)}")
    idx: dict = {
        "bundleFormat": formats.pop() if formats else max(SUPPORTED_BUNDLE_FORMATS),
        "lines": {},
        "dataItems": {},
        "records": {},
        "concepts": {},
    }
    for ref in lines:
        idx["lines"].setdefault(ref.code, []).append(
            {
                "slug": ref.slug,
                "id": ref.id,
                "anchor": ref.anchor,
                "pointer": ref.pointer,
                "parentCode": ref.parent_code,
                "parentAnchor": ref.parent_anchor,
                "status": ref.status,
                "score": ref.score,
                "nChildLines": ref.n_child_lines,
                "nDataItems": len(ref.data_items),
            }
        )
        key = _children_key(ref.line)
        for i, item in enumerate(ref.line.get(key, [])):
            if item.get("type") != "DataItem":
                continue
            value = item.get("value")
            idx["dataItems"].setdefault(item["name"], []).append(
                {
                    "slug": ref.slug,
                    "pointer": f"{ref.pointer}/{key}/{i}",
                    "lineCode": ref.code,
                    "lineAnchor": ref.anchor,
                    "lineId": ref.id,
                    "fields": sorted(value) if isinstance(value, dict) else [],
                }
            )
    for slug, bundle in sorted(bundles.items()):
        for key, rec in bundle.get("evidence", {}).items():
            rtype = rec["name"] if rec.get("type") == "DataItem" else rec.get("type", "")
            idx["records"].setdefault(rtype, []).append(
                {"slug": slug, "key": key, "pointer": f"#/evidence/{_escape(key)}"}
            )
        for key, con in bundle.get("concepts", {}).items():
            ctype = con.get("conceptType", "MappableConcept")
            idx["concepts"].setdefault(ctype, []).append(
                {"slug": slug, "key": key, "pointer": f"#/concepts/{_escape(key)}"}
            )
    return idx


def title_of(notes_path: Path) -> str:
    """The first ``# `` heading of a notes file."""
    for line in notes_path.read_text().splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return notes_path.parent.name


_HEADING = re.compile(r"^(#{1,3}) (.*?)(?: \{#([^}]+)\})?\n(.*?)(?=^#{1,3} |\Z)", re.S | re.M)


@dataclass(frozen=True)
class NoteSection:
    """One `#`, `##` or `###` section of a notes file; deeper headings stay in the body."""

    id: str | None  # the heading's ``{#id}``, if any
    heading: str
    level: int
    body: str


def notes_sections(path: Path) -> list[NoteSection]:
    """Every section of a notes file, in document order, with heading text, level and id."""
    return [
        NoteSection(
            id=m.group(3),
            heading=m.group(2).strip(),
            level=len(m.group(1)),
            body=m.group(4).strip(),
        )
        for m in _HEADING.finditer(path.read_text())
    ]
