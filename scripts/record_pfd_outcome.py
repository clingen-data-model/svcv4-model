"""Record which family each PFD line selected as its ``evidenceOutcome``.

A ``select_one`` line (``PFD``) takes the score of one of its family lines (``MIS``,
``NUL``, ``CDS``, ``SPL``). The choice used to be marked by an extension on each family
line, ``{"name": "svcv4Contributing", "value": true|false}``. This script moves it onto
the ``select_one`` line itself:

    "evidenceOutcome": {"type": "MappableConcept", "name": "MIS",
                        "primaryCoding": {"system": "SVCv4", "code": "MIS"}}

The code is the selected family's ``specifiedBy.name``. The key sits right after
``specifiedBy``, where it sits on ND / NA lines. Every ``svcv4Contributing`` extension
is removed, and an ``extensions`` array left empty is removed too. Scores, names,
directions and every other line stay as they are.

The selected family is the one flagged ``true``; exactly one child must be, and its
score must equal the ``select_one`` line's. Once the flags are gone the script reads the
choice back from the outcome and changes nothing, so running it twice is safe.

Bundles are written back in their own form (2-space indent, keys in order, trailing
newline).

Usage: uv run python scripts/record_pfd_outcome.py [bundle.json ...]
With no paths it updates ``examples/practice-variant-set/*/bundle.json`` and the
explorer test fixture.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PATHS = (
    *sorted((ROOT / "examples" / "practice-variant-set").glob("*/bundle.json")),
    ROOT / "tests" / "fixtures" / "explorer" / "tiny" / "bundle.json",
)
FLAG = "svcv4Contributing"


def outcome(code: str) -> dict:
    """The ``evidenceOutcome`` naming the selected family."""
    return {
        "type": "MappableConcept",
        "name": code,
        "primaryCoding": {"system": "SVCv4", "code": code},
    }


def child_lines(line: dict) -> list[dict]:
    items = line.get("hasEvidenceLines", line.get("hasEvidenceItems", []))
    return [i for i in items if isinstance(i, dict) and i.get("type") == "EvidenceLine"]


def flag(line: dict) -> bool | None:
    """The line's ``svcv4Contributing`` value, or None when it has none."""
    for ext in line.get("extensions", []):
        if ext.get("name") == FLAG:
            return bool(ext["value"])
    return None


def without_flag(line: dict) -> dict:
    """The line with its ``svcv4Contributing`` extension removed (and an emptied array)."""
    if flag(line) is None:
        return line
    rest = [e for e in line["extensions"] if e.get("name") != FLAG]
    return {
        k: (rest if k == "extensions" else v) for k, v in line.items() if k != "extensions" or rest
    }


def selected(line: dict, where: str) -> str:
    """The code of the family a scored ``select_one`` line selected."""
    kids = child_lines(line)
    code = line["specifiedBy"]["name"]
    if any(flag(k) is not None for k in kids):
        chosen = [k for k in kids if flag(k)]
        if len(chosen) != 1:
            raise SystemExit(f"{where} ({code}): {len(chosen)} children flagged {FLAG} true")
        pick = chosen[0]
    else:
        have = line.get("evidenceOutcome", {}).get("primaryCoding", {}).get("code")
        picks = [k for k in kids if k["specifiedBy"]["name"] == have]
        if len(picks) != 1:
            raise SystemExit(f"{where} ({code}): no {FLAG} flags and no outcome naming a child")
        pick = picks[0]
    if pick["scoreOfEvidenceProvided"] != line["scoreOfEvidenceProvided"]:
        raise SystemExit(
            f"{where} ({code}): score {line['scoreOfEvidenceProvided']} is not the selected "
            f"child's {pick['scoreOfEvidenceProvided']}"
        )
    return pick["specifiedBy"]["name"]


def with_outcome(line: dict, code: str) -> dict:
    """The line with an ``evidenceOutcome`` naming ``code``, right after ``specifiedBy``."""
    out: dict = {}
    for k, v in line.items():
        if k == "evidenceOutcome":
            continue
        out[k] = v
        if k == "specifiedBy":
            out["evidenceOutcome"] = outcome(code)
    return out


def migrate(obj: object, where: str, picks: list[str]) -> tuple[object, int]:
    """Return ``obj`` migrated, and how many lines changed; ``picks`` collects the choices."""
    changed = 0
    if isinstance(obj, dict):
        new = obj
        if obj.get("type") == "EvidenceLine":
            new = without_flag(new)
            method = obj.get("specifiedBy", {}).get("methodType")
            if method == "select_one" and "scoreOfEvidenceProvided" in obj:
                code = selected(obj, where)
                picks.append(code)
                new = with_outcome(new, code)
            changed += list(new.items()) != list(obj.items())
        out = {}
        for k, v in new.items():
            out[k], n = migrate(v, f"{where}/{k}", picks)
            changed += n
        return out, changed
    if isinstance(obj, list):
        items = []
        for i, v in enumerate(obj):
            item, n = migrate(v, f"{where}/{i}", picks)
            items.append(item)
            changed += n
        return items, changed
    return obj, 0


def dump(bundle: dict) -> str:
    return json.dumps(bundle, indent=2, ensure_ascii=False) + "\n"


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("paths", nargs="*", type=Path)
    args = ap.parse_args(argv)
    total = 0
    for path in args.paths or DEFAULT_PATHS:
        text = path.read_text()
        bundle = json.loads(text)
        if dump(bundle) != text:
            raise SystemExit(f"{path}: not in the bundles' own JSON form; refusing to rewrite")
        picks: list[str] = []
        bundle["classification"], n = migrate(bundle["classification"], "#/classification", picks)
        if n:
            path.write_text(dump(bundle))
        total += n
        shown = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
        print(f"{shown}: selected {', '.join(picks) or '-'}; {n} line(s) changed")
    print(f"\n{total} line(s) changed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
