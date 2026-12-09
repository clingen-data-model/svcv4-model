"""Write the practice-variant artifact pages from the repo, or check that they round-trip.

Writes ``index.html`` and one ``<slug>.html`` per bundle in
``examples/practice-variant-set/`` (``svcv4_model.explorer.artifact.pages``). The pages are
the source for the private "SVCv4 Practice Variants" artifact; publishing them is a separate,
manual step.

``--check`` writes the pages to a temporary folder, reads each one back with the recovery
(``svcv4_model.explorer.artifact.recover``, without the old name fixes) and compares the result
with the repo's ``bundle.json`` (byte for byte) and ``notes.md`` (exactly). It never writes
into the repo. Needs ``pandoc`` on the PATH.

Usage:
    uv run python scripts/export_pv_artifact.py build/pv-artifact     # write the pages
    uv run python scripts/export_pv_artifact.py --check               # round-trip check
    uv run python scripts/export_pv_artifact.py --check v4-hnf4a      # one variant
"""

from __future__ import annotations

import argparse
import difflib
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from svcv4_model.explorer.artifact.pages import context, pages, render_variant
from svcv4_model.explorer.artifact.recover import dump_bundle, recover_page

ROOT = Path(__file__).resolve().parents[1]
PVS = ROOT / "examples" / "practice-variant-set"


def write(out: Path, pvs_root: Path = PVS) -> list[Path]:
    """Write every page into `out`; return the paths written."""
    out.mkdir(parents=True, exist_ok=True)
    ctx = context(pvs_root, ROOT / "docs")
    written = []
    for name, text in pages(ctx):
        (out / name).write_text(text)
        written.append(out / name)
    return written


def round_trip(slug: str, page: str, pvs_root: Path = PVS) -> list[str]:
    """What differs between the repo's files and the files recovered from `page`."""
    got = recover_page(page, fixes=False)
    problems = []
    want_bundle = (pvs_root / slug / "bundle.json").read_text()
    if dump_bundle(got.bundle) != want_bundle:
        problems.append(_diff(f"{slug}/bundle.json", want_bundle, dump_bundle(got.bundle)))
    want_notes = (pvs_root / slug / "notes.md").read_text()
    if got.notes != want_notes:
        problems.append(_diff(f"{slug}/notes.md", want_notes, got.notes))
    return problems


def _diff(name: str, want: str, got: str) -> str:
    lines = difflib.unified_diff(
        want.splitlines(), got.splitlines(), f"repo/{name}", f"recovered/{name}", lineterm="", n=1
    )
    return "\n".join(list(lines)[:40])


def check(slugs: list[str], pvs_root: Path = PVS) -> int:
    """Round-trip each bundle through a page written to a temporary folder."""
    ctx = context(pvs_root, ROOT / "docs")
    slugs = slugs or sorted(ctx.bundles)
    with tempfile.TemporaryDirectory(prefix="pv-artifact-") as tmp:

        def one(slug: str) -> tuple[str, list[str]]:
            page = Path(tmp) / f"{slug}.html"
            page.write_text(render_variant(ctx, slug))
            return slug, round_trip(slug, page.read_text(), pvs_root)

        with ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(one, slugs))
    failed = 0
    for slug, problems in results:
        if problems:
            failed += 1
            print(f"FAIL {slug}")
            for p in problems:
                print(p)
    ok = len(results) - failed
    print(f"round trip: {ok}/{len(results)} pages give back bundle.json and notes.md")
    return 1 if failed else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("out", nargs="?", type=Path, help="folder to write the pages into")
    ap.add_argument("--check", nargs="*", metavar="SLUG", help="round-trip check (all or some)")
    args = ap.parse_args(argv)
    if args.check is not None:
        if args.out is not None:
            args.check.insert(0, str(args.out))
        return check(args.check)
    if args.out is None:
        ap.error("give an output folder, or --check")
    written = write(args.out)
    print(f"wrote {len(written)} pages to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
