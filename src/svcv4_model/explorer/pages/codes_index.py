"""The code index, `explore/codes/index.md` (spec §3.4): the A–Z lookup when search is not enough.

One row per page code and per row on a code page (registry cells and page-minted codes), in tree
order, with a text filter.
"""

from __future__ import annotations

from svcv4_model.explorer.build import GENERATED_HEADER, Context
from svcv4_model.explorer.links import Linker
from svcv4_model.explorer.pages.catalog import filter_script
from svcv4_model.explorer.pages.code_facts import (
    REL,
    code_description,
    code_info,
    code_link,
    index_entries,
    line_refs,
    master_id,
    md_cell,
    minted_lines,
)
from svcv4_model.explorer.tree import HIDDEN


def ordered_codes(ctx: Context) -> list[str]:
    """Registry codes in pre-order (hidden nodes left out), each followed by the page-minted
    codes whose bundle parent it is."""
    minted: dict[str | None, list[str]] = {}
    for code in sorted(minted_lines(ctx)):
        minted.setdefault(line_refs(ctx, code)[0].parent_code, []).append(code)
    out: list[str] = []

    def emit(code: str) -> None:
        out.append(code)
        for child in minted.pop(code, []):
            emit(child)

    for code in ctx.nodes.all_codes():
        if code not in HIDDEN:
            emit(code)
    for orphans in list(minted.values()):  # a parent no row shows, e.g. a hidden node
        for code in orphans:
            if code not in out:
                emit(code)
    return out


def _kind(ctx: Context, code: str) -> str:
    if ctx.nodes.is_cell(code):
        return "cell"
    info = code_info(ctx, code)
    return info.kind if info.in_registry else f"{info.kind} · *not in registry*"


def render_codes_index(ctx: Context) -> str:
    """The Markdown for `docs/explore/codes/index.md`."""
    linker = Linker(ctx.nodes, REL)
    out = [
        GENERATED_HEADER,
        "",
        "# Code index",
        "",
        "Every method code, in tree order: the codes with a page of their own, and the cells, "
        "bands and subtotals shown as rows on their leaf's page. Type in the box to show only the "
        "rows that contain that text.",
        "",
    ]
    if ctx.published:
        out += [
            "*Lines* and *Variants* count the practice-bundle lines whose `specifiedBy.id` is the "
            "code's full id, and the variants they are in.",
            "",
        ]
    out += [
        '<input id="codes-filter" type="search" placeholder="Filter by code, id or description…" '
        'aria-label="Filter the codes">',
        "",
        "| Code | Full id | Description | Kind |"
        + (" Lines | Variants |" if ctx.published else ""),
        "|---|---|---|---|" + ("---|---|" if ctx.published else ""),
    ]
    for code in ordered_codes(ctx):
        row = (
            f"| {code_link(ctx, linker, code)} | `{master_id(code)}` "
            f"| {md_cell(code_description(ctx, code))} | {_kind(ctx, code)} |"
        )
        if ctx.published:
            entries = index_entries(ctx, code)
            row += f" {len(entries)} | {len({e['slug'] for e in entries})} |"
        out.append(row)
    out += ["", filter_script("codes-filter")]
    return "\n".join(out) + "\n"
