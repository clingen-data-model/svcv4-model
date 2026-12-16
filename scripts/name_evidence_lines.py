"""Name every evidence line in the practice-variant bundles.

Each line gets (or has refreshed) a ``name``: the method code followed by its
result in parentheses. A scored line gives its score, e.g.
``CLN_AFF_MONO_CONS_EXCL(0.5)``, the number's own JSON text (``4.0``, ``-1.0``);
an unscored line gives its outcome code, e.g. ``NCG_FXN(ND)``, ``LOC_SEG(NA)``.
The code is ``specifiedBy.name``. The name is a label; the score and direction,
or the coded ``evidenceOutcome``, carry the result. It sits right after
``"type": "EvidenceLine"``. A scored line carries no ``evidenceOutcome``, so any
is removed (a scored ``select_one`` line keeps the one naming its selection).
The classification Statement is left as it is.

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
    """``CODE(score)`` with the score exactly as written, or ``CODE(ND)`` for an unscored line."""
    if "scoreOfEvidenceProvided" in line:
        result = json.dumps(line["scoreOfEvidenceProvided"])
    else:
        result = line["evidenceOutcome"]["primaryCoding"]["code"]
    return f"{line['specifiedBy']['name']}({result})"


def with_name(line: dict) -> dict:
    """The line named, its name right after ``type``.

    A scored line drops any ``evidenceOutcome``, unless it is a ``select_one``
    line, whose outcome names the selected child line.
    """
    scored = "scoreOfEvidenceProvided" in line
    keeps_outcome = not scored or line["specifiedBy"].get("methodType") == "select_one"
    out: dict = {}
    for k, v in line.items():
        if k == "name" or (k == "evidenceOutcome" and not keeps_outcome):
            continue
        out[k] = v
        if k == "type":
            out["name"] = line_name(line)
    return out


def name_lines(obj: object) -> tuple[object, int]:
    """Return ``obj`` with every line named, and how many lines changed."""
    changed = 0
    if isinstance(obj, dict):
        if obj.get("type") == "EvidenceLine":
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
