"""Name every scored evidence line in the practice-variant bundles.

Each line with a ``scoreOfEvidenceProvided`` gets (or has refreshed) a ``name``:
the method code followed by the score in parentheses, e.g.
``CLN_AFF_MONO_CONS_THOR(0.5)``. The code is ``specifiedBy.name``; the score is
the number's own JSON text (``4.0``, ``-1.0``). The name is a label; the score
and direction carry the result. It sits right after ``"type": "EvidenceLine"``.
A scored line carries no ``evidenceOutcome``, so any is removed. ND / NA lines
and the classification Statement are left as they are.

Bundles are written back in their own form (2-space indent, keys in order,
trailing newline). Running it twice changes nothing.

Usage: uv run python scripts/name_evidence_lines.py [bundle.json ...]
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


def line_name(line: dict) -> str:
    """``CODE(score)``, with the score exactly as it is written in the bundle."""
    return f"{line['specifiedBy']['name']}({json.dumps(line['scoreOfEvidenceProvided'])})"


def with_name(line: dict) -> dict:
    """The line named, its name right after ``type``, with no ``evidenceOutcome``."""
    out: dict = {}
    for k, v in line.items():
        if k in ("name", "evidenceOutcome"):
            continue
        out[k] = v
        if k == "type":
            out["name"] = line_name(line)
    return out


def name_lines(obj: object) -> tuple[object, int]:
    """Return ``obj`` with every scored line named, and how many lines changed."""
    changed = 0
    if isinstance(obj, dict):
        if obj.get("type") == "EvidenceLine" and "scoreOfEvidenceProvided" in obj:
            new = with_name(obj)
            changed += list(new.items()) != list(obj.items())
            obj = new
        out = {}
        for k, v in obj.items():
            out[k], n = name_lines(v)
            changed += n
        return out, changed
    if isinstance(obj, list):
        items = []
        for v in obj:
            item, n = name_lines(v)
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
        bundle["classification"], n = name_lines(bundle["classification"])
        if n:
            path.write_text(dump(bundle))
        total += n
        print(f"{path.relative_to(ROOT) if path.is_relative_to(ROOT) else path}: {n} line(s)")
    print(f"\n{total} line(s) changed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
