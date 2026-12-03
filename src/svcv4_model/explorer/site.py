"""The set of generated pages (spec §2.5); `build_all` writes what `pages_for` returns."""

from __future__ import annotations

from svcv4_model.explorer.build import Context
from svcv4_model.explorer.pages.blocks import block_names, render_block, render_blocks_index, usage
from svcv4_model.explorer.pages.catalog import render_catalog
from svcv4_model.explorer.pages.code_facts import minted_page_codes
from svcv4_model.explorer.pages.code_page import render_code_page
from svcv4_model.explorer.pages.codes_index import render_codes_index
from svcv4_model.explorer.pages.variant_page import render_variant_page

PVS_DIR = "examples/practice-variant-set"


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
