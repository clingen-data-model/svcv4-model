"""Recover the practice-variant bundles and notes from the artifact pages.

The pages (one ``<slug>.html`` per variant, as ``scripts/export_pv_artifact.py`` writes them,
or as the hand-built artifact had them) show each bundle split into JSON windows. This script
puts each bundle back together (``svcv4_model.explorer.artifact.recover``) and writes
``<root>/<slug>/bundle.json`` and ``<root>/<slug>/notes.md``. It applies the name fixes agreed
when the bundles were first recovered; they change nothing on pages written from the repo, and
``--no-fixes`` skips them.

Usage: uv run python scripts/recover_pvs_bundles.py <dir-of-html-pages> [--root DIR] [--no-fixes]
``--root`` is the folder holding the ``<slug>/`` folders (default
``examples/practice-variant-set``); each must already exist.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from svcv4_model.explorer.artifact.recover import dump_bundle, recover_page

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "examples" / "practice-variant-set"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("src", type=Path, help="folder of <slug>.html pages")
    ap.add_argument("--root", type=Path, default=OUT, help="folder of <slug>/ folders")
    ap.add_argument("--no-fixes", action="store_true", help="skip the agreed name fixes")
    args = ap.parse_args(argv)
    pages = sorted(p for p in args.src.glob("*.html") if p.name != "index.html")
    for page in pages:
        slug = page.stem
        dest = args.root / slug
        if not dest.is_dir():
            raise SystemExit(f"no example folder for {slug}")
        got = recover_page(page.read_text(), fixes=not args.no_fixes)
        (dest / "bundle.json").write_text(dump_bundle(got.bundle))
        (dest / "notes.md").write_text(got.notes)
        n = {s: len(got.bundle[s]) for s in ("variants", "concepts", "evidence")}
        print(f"{slug}: {n}" + (f"; renamed {len(got.log)}" if got.log else ""))
        for entry in got.log:
            print(f"    {entry}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
