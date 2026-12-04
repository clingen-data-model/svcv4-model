"""Recover the practice-variant bundles from the published evidence-line pages.

One-off. The pages (private artifact, one ``<slug>.html`` per variant) show each
bundle split into JSON windows: a skeleton of the four sections, the Statement,
one window per evidence line down to each family, and one per variant, concept
and evidence record. Windows refer to each other through placeholder comments
(``/* HOD line, below */``, ``/* Allele, below */``). This script puts them back
together, applies the agreed name fixes, and writes
``examples/practice-variant-set/<slug>/bundle.json``.

Usage: uv run python scripts/recover_pvs_bundles.py <dir-of-html-pages>
"""

from __future__ import annotations

import html
import json
import re
import subprocess
import sys
from collections import defaultdict, deque
from pathlib import Path

BUNDLE_FORMAT = "0.1.0"
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "examples" / "practice-variant-set"

PANE = re.compile(r'<pre class="pane json"[^>]*>(.*?)</pre>', re.S)
PLACEHOLDER = re.compile(r"/\*\s*(.*?)\s*\*/")
LINE_PH = re.compile(r"^(\w+) line, below$")

# Agreed with Larry 2026-12-02: a case looked at but not counted keeps the
# line's own DataItem name, with notCountedReason (the MYH7 pattern).
CASE_NAME_BY_FAMILY = {
    "CLN_AFF": "affectedCaseObservation",
    "CLN_UAF": "unaffectedIndividualObservation",
    "LOC_PHE": "locusPhenotypeSpecificity",
}


def panes(page: str) -> list[str]:
    return [html.unescape(re.sub(r"<[^>]+>", "", p)) for p in PANE.findall(page)]


def parse(text: str) -> tuple[object, list[str]]:
    """Parse one window; each placeholder becomes a token, returned in order."""
    labels: list[str] = []

    def sub(m: re.Match) -> str:
        labels.append(m.group(1))
        return json.dumps(f"\x00PH{len(labels) - 1}")

    return json.loads(PLACEHOLDER.sub(sub, text)), labels


def assemble(windows: list[str]) -> dict:
    skeleton, _ = parse(windows[0])
    statement, st_labels = parse(windows[1])
    lines: dict[str, deque] = defaultdict(deque)
    by_id: dict[str, object] = {}
    for w in windows[2:]:
        obj, labels = parse(w)
        if obj.get("type") == "EvidenceLine":
            lines[obj["specifiedBy"]["name"]].append((obj, labels))
        else:
            by_id[obj["id"]] = obj

    def fill(obj, labels):
        if isinstance(obj, str) and obj.startswith("\x00PH"):
            label = labels[int(obj[3:])]
            m = LINE_PH.match(label)
            if not m:
                raise ValueError(f"unexpected placeholder inside a line: {label!r}")
            child, child_labels = lines[m.group(1)].popleft()
            return fill(child, child_labels)
        if isinstance(obj, dict):
            return {k: fill(v, labels) for k, v in obj.items()}
        if isinstance(obj, list):
            return [fill(v, labels) for v in obj]
        return obj

    statement = fill(statement, st_labels)
    leftovers = {k: len(v) for k, v in lines.items() if v}
    if leftovers:
        raise ValueError(f"line windows not placed: {leftovers}")

    bundle: dict = {"bundleFormat": BUNDLE_FORMAT}
    for section in ("variants", "concepts", "evidence"):
        bundle[section] = {}
        for key in skeleton[section]:
            if key not in by_id:
                raise ValueError(f"{section}: no window for {key}")
            bundle[section][key] = by_id.pop(key)
    (sid,) = skeleton["classification"]
    if statement.get("id") != sid:
        raise ValueError(f"classification key {sid} != Statement id {statement.get('id')}")
    bundle["classification"] = {sid: statement}
    if by_id:
        raise ValueError(f"windows not placed: {sorted(by_id)}")
    return bundle


def normalize(bundle: dict) -> list[str]:
    """Apply the agreed DataItem name fixes; return a log of what changed."""
    log: list[str] = []

    def walk(o, code=None, path="#"):
        if isinstance(o, dict):
            if o.get("type") == "EvidenceLine":
                code = o["specifiedBy"]["name"]
            if o.get("type") == "DataItem" and o.get("name") == "caseObservation":
                family = next((f for f in CASE_NAME_BY_FAMILY if code and code.startswith(f)), None)
                if family is None:
                    raise ValueError(f"caseObservation on {code} at {path}: no rule")
                o["name"] = CASE_NAME_BY_FAMILY[family]
                log.append(f"{path}: caseObservation -> {o['name']} (on {code})")
            for k, v in o.items():
                walk(v, code, f"{path}/{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, code, f"{path}/{i}")

    walk(bundle)
    merge_homozygotes(bundle, log)
    fix_schema_placeholders(bundle, log)
    return log


def fix_schema_placeholders(bundle: dict, log: list[str]) -> None:
    """A bare ``reportedIn`` string is wrapped in a list, as on every other record.

    Bracketed placeholders for values still to be looked up (e.g. gnomAD
    ``locusCount``, which VA-Spec requires) are kept; the validator reports
    them as pending data.
    """
    for sec in ("evidence",):
        for key, rec in bundle[sec].items():
            if isinstance(rec.get("reportedIn"), str):
                rec["reportedIn"] = [rec["reportedIn"]]
                log.append(f"#/{sec}/{key}: reportedIn wrapped in a list")


PER_INDIVIDUAL = ("zygosity", "group", "karyotypicSex")


def merge_homozygotes(bundle: dict, log: list[str]) -> None:
    """Agreed with Larry 2026-12-02: one ``homozygoteTally`` per POP_HMZ line.

    Per-individual ``homozygousObservation`` items become ``observations`` in
    the tally; ``count`` is their number. Shared fields must agree.
    """

    def walk(o, path="#"):
        if isinstance(o, dict):
            items = o.get("hasEvidenceItems", [])
            obs = [
                i for i in items if isinstance(i, dict) and i.get("name") == "homozygousObservation"
            ]
            if obs:
                shared = [
                    {k: v for k, v in i["value"].items() if k not in PER_INDIVIDUAL} for i in obs
                ]
                if any(s != shared[0] for s in shared):
                    raise ValueError(
                        f"{path}: homozygousObservation items differ beyond {PER_INDIVIDUAL}"
                    )
                tally = {"count": len(obs)}
                tally.update({k: v for k, v in shared[0].items() if k != "sourceRecords"})
                tally["observations"] = [
                    {k: i["value"][k] for k in PER_INDIVIDUAL if k in i["value"]} for i in obs
                ]
                tally["sourceRecords"] = shared[0]["sourceRecords"]
                first = items.index(obs[0])
                o["hasEvidenceItems"] = [i for i in items if i not in obs]
                o["hasEvidenceItems"].insert(
                    first, {"type": "DataItem", "name": "homozygoteTally", "value": tally}
                )
                log.append(
                    f"{path}: {len(obs)} homozygousObservation -> homozygoteTally "
                    f"(count {len(obs)})"
                )
            for k, v in o.items():
                walk(v, f"{path}/{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, f"{path}/{i}")

    walk(bundle)


HEADING = re.compile(r"<(h[1-3])([^>]*)>(.*?)</\1>", re.S)


def notes(page: str) -> str:
    """The page prose, per heading, as Markdown. JSON windows are left out."""
    body = page[page.index("<h1") :]
    body = re.sub(r"<script.*?</script>", "", body, flags=re.S)
    body = re.sub(r'<section class="win".*?</section>', "", body, flags=re.S)
    # Record and variant headings (class="rid") only label JSON windows.
    body = re.sub(r'<h3[^>]*class="rid"[^>]*>.*?</h3>', "", body, flags=re.S)
    parts = HEADING.split(body)
    out: list[str] = []
    # parts: [pre, tag, attrs, text, chunk, tag, attrs, text, chunk, ...]
    for i in range(1, len(parts), 4):
        tag, attrs, text, chunk = parts[i : i + 4]
        m = re.search(r'id="([^"]+)"', attrs)
        title = html.unescape(re.sub(r"<[^>]+>", "", text)).strip()
        md = subprocess.run(
            ["pandoc", "-f", "html", "-t", "gfm", "--wrap=none"],
            input=chunk,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        level = "#" * int(tag[1])
        anchor = f" {{#{m.group(1)}}}" if m else ""
        out.append(f"{level} {title}{anchor}\n\n{md}".rstrip())
    return "\n\n".join(out) + "\n"


def main(src: str) -> int:
    pages = sorted(p for p in Path(src).glob("*.html") if p.name != "index.html")
    for page in pages:
        slug = page.stem
        bundle = assemble(panes(page.read_text()))
        log = normalize(bundle)
        dest = OUT / slug
        if not dest.is_dir():
            raise SystemExit(f"no example folder for {slug}")
        (dest / "bundle.json").write_text(json.dumps(bundle, indent=2, ensure_ascii=False) + "\n")
        (dest / "notes.md").write_text(notes(page.read_text()))
        n = {s: len(bundle[s]) for s in ("variants", "concepts", "evidence")}
        print(f"{slug}: {n}" + (f"; renamed {len(log)}" if log else ""))
        for entry in log:
            print(f"    {entry}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
