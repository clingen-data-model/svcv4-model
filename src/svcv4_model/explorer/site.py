"""The set of generated pages (spec §2.5); `build_all` writes what `pages_for` returns."""

from __future__ import annotations

import json
from itertools import islice
from pathlib import Path

from svcv4_model.explorer.build import GENERATED_HEADER, Context, load_block_sidecars
from svcv4_model.explorer.bundles import load_bundles
from svcv4_model.explorer.pages.blocks import block_names, render_block, render_blocks_index, usage
from svcv4_model.explorer.pages.catalog import render_catalog
from svcv4_model.explorer.pages.code_facts import minted_page_codes
from svcv4_model.explorer.pages.code_page import render_code_page
from svcv4_model.explorer.pages.codes_index import render_codes_index
from svcv4_model.explorer.pages.variant_page import render_variant_page
from svcv4_model.explorer.tree import load_nodes

PVS_DIR = "examples/practice-variant-set"
PVS_INDEX = "_generated/pvs-index.json"
#: Every path `build_all` wrote on its last run, so it can delete JSON it no longer produces.
MANIFEST = "_generated/explorer-manifest.json"
#: Directories under the docs root that hold only generated pages (and any hand-made extras).
GENERATED_DIRS = ("explore/codes", "explore/blocks")
#: Lines searched for `GENERATED_HEADER`; on code pages it follows the front matter.
HEADER_LINES = 10


def pages_for(ctx: Context) -> dict[str, str]:
    """Every generated Markdown page, by path relative to the docs directory.

    Code pages, building-block pages and their indexes are always written. Variant pages and the
    catalog are written only when bundles are present; otherwise the tracked, hand-maintained
    practice-variant pages stay.
    """
    out = {
        f"explore/codes/{code}.md": render_code_page(code, ctx)
        for code in [*ctx.nodes.page_codes(), *minted_page_codes(ctx)]
    }
    out["explore/codes/index.md"] = render_codes_index(ctx)
    use = usage(ctx)
    for kind, names in block_names(ctx).items():
        for name in names:
            out[f"explore/blocks/{kind}/{name}.md"] = render_block(kind, name, ctx, use)
    out["explore/blocks/index.md"] = render_blocks_index(ctx, use)
    if ctx.published:
        for slug in sorted(ctx.bundles):
            out[f"{PVS_DIR}/{slug}.md"] = render_variant_page(slug, ctx)
        out[f"{PVS_DIR}/index.md"] = render_catalog(ctx)
    return out


def files_for(ctx: Context) -> dict[str, str]:
    """Every generated file, by path relative to the docs directory: the pages, plus, when
    published, `pvs-index.json` and a copy of each `bundle.json` beside its variant page."""
    out = pages_for(ctx)
    if ctx.published:
        out[PVS_INDEX] = json.dumps(ctx.index, indent=2, ensure_ascii=False) + "\n"
        assert ctx.bundles_root is not None
        for slug in sorted(ctx.bundles):
            out[f"{PVS_DIR}/{slug}.bundle.json"] = (
                ctx.bundles_root / slug / "bundle.json"
            ).read_text()
    return out


def _is_generated(path: Path) -> bool:
    with path.open(encoding="utf-8", errors="replace") as f:
        return any(GENERATED_HEADER in line for line in islice(f, HEADER_LINES))


def _stale(docs_dir: Path, produced: set[str]) -> list[Path]:
    """Generated files this run did not produce: pages carrying `GENERATED_HEADER` under the
    generated directories or beside the practice variants, and JSON the last run's manifest
    lists. Hand-written files, which carry no header, are never returned."""
    pages = [p for d in GENERATED_DIRS for p in (docs_dir / d).rglob("*.md")]
    pages += (docs_dir / PVS_DIR).glob("*.md")
    out = [p for p in pages if p.relative_to(docs_dir).as_posix() not in produced]
    out = [p for p in out if _is_generated(p)]
    manifest = docs_dir / MANIFEST
    previous = json.loads(manifest.read_text()) if manifest.is_file() else []
    for rel in previous:
        json_output = rel == PVS_INDEX or (
            rel.startswith(f"{PVS_DIR}/") and rel.endswith(".bundle.json") and rel.count("/") == 2
        )
        if json_output and rel not in produced and (docs_dir / rel).is_file():
            out.append(docs_dir / rel)
    return out


def _write_if_changed(path: Path, text: str) -> bool:
    if path.is_file() and path.read_text() == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return True


def build_all(repo_root: Path, docs_dir: Path) -> list[Path]:
    """Generate the explorer into `docs_dir` and return the paths written (spec §2.5).

    Reads the bundles under `examples/practice-variant-set/` and the sidecars under `explorer/`
    in `repo_root`. A file is written only when its content changed, so `mkdocs serve` does not
    loop. Generated files no longer produced are deleted; hand-written ones never are.
    """
    pvs_root = repo_root / PVS_DIR
    sidecars = {
        p.stem: p.read_text() for p in sorted((repo_root / "explorer" / "codes").glob("*.md"))
    }
    ctx = Context.create(
        load_nodes(),
        load_bundles(pvs_root),
        docs_dir,
        bundles_root=pvs_root,
        sidecars=sidecars,
        block_sidecars=load_block_sidecars(repo_root / "explorer"),
    )
    files = files_for(ctx)
    written = [
        docs_dir / rel for rel, text in files.items() if _write_if_changed(docs_dir / rel, text)
    ]
    for path in _stale(docs_dir, set(files)):
        path.unlink()
    for d in GENERATED_DIRS:  # drop directories the deletions emptied
        for sub in sorted((docs_dir / d).glob("**/"), reverse=True):
            if sub.is_dir() and not any(sub.iterdir()):
                sub.rmdir()
    manifest = json.dumps(sorted(files), indent=2) + "\n"
    if _write_if_changed(docs_dir / MANIFEST, manifest):
        written.append(docs_dir / MANIFEST)
    return written
