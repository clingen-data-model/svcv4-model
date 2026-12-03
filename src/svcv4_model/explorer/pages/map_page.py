"""The code map, `explore/map.md` and `explore/map-data.json` (spec §5).

The page is a static nested list of every code: the codes with a page of their own, the cells
shown as rows on their leaf's page, and page-minted codes beneath their bundle parent. Each item
links to its page or row. `docs/assets/javascripts/explorer-map.js` turns the list into a
collapsible tree; without JavaScript the list still reads. Master codes only (spec §12, Q17).
"""

from __future__ import annotations

import html
import json
import re

from svcv4_model.explorer.build import GENERATED_HEADER, Context
from svcv4_model.explorer.pages.code_facts import (
    code_info,
    host_of,
    index_entries,
    line_refs,
    master_id,
    minted_lines,
    plural,
)
from svcv4_model.explorer.tree import HIDDEN

INDENT = "    "  # Python-Markdown nests a list four spaces in
_MD_SPECIAL = re.compile(r"([\\`*_{}\[\]])")


def _shown(ctx: Context, code: str | None) -> str | None:
    """The code the map shows in place of `code`: hidden nodes give way to their parent."""
    while code in HIDDEN:
        code = ctx.nodes.parent(code)
    return code


def map_tree(ctx: Context) -> tuple[list[str], dict[str, list[str]]]:
    """The map's top-level codes and each code's children: registry children (hidden nodes
    skipped), then page-minted codes beneath their first bundle line's parent."""
    nodes = ctx.nodes
    codes = [c for c in nodes.all_codes() if c not in HIDDEN]
    kids = {c: nodes.children(c) for c in codes}
    top = [c for c in codes if nodes.parent(c) is None]
    minted = sorted(minted_lines(ctx))
    for code in minted:
        kids.setdefault(code, [])
    for code in minted:
        parent = _shown(ctx, line_refs(ctx, code)[0].parent_code)
        (kids[parent] if parent in kids and parent != code else top).append(code)
    return top, kids


def _counts(ctx: Context, code: str) -> tuple[int, int]:
    entries = index_entries(ctx, code)
    return len(entries), len({e["slug"] for e in entries})


def _kind(ctx: Context, code: str) -> str:
    return "cell" if ctx.nodes.is_cell(code) else code_info(ctx, code).kind


def _url(ctx: Context, code: str) -> str:
    host = host_of(ctx, code)
    return f"codes/{host}.md" + (f"#{code}" if host != code else "")


def _badges(ctx: Context, code: str) -> list[str]:
    info = code_info(ctx, code)
    out = [_kind(ctx, code)]
    if info.provisional:
        out.append("provisional")
    if not info.in_registry:
        out.append("not in registry")
    lines, _ = _counts(ctx, code)
    if lines:
        out.append(plural(lines, "line"))
    return out


def _text(s: str) -> str:
    """Plain text for inside a raw HTML element that Markdown still reads: HTML-escaped, with
    Markdown's inline markers backslash-escaped so they show as typed."""
    return _MD_SPECIAL.sub(r"\\\1", html.escape(s))


def _item(ctx: Context, code: str, depth: int) -> str:
    badges = " ".join(f'<span class="xm-badge">{html.escape(b)}</span>' for b in _badges(ctx, code))
    label = _text(code_info(ctx, code).label)
    return (
        f'{INDENT * depth}- [`{code}`]({_url(ctx, code)}){{ data-code="{html.escape(code)}" }} '
        f'<span class="xm-label">{label}</span> {badges}'
    )


def _walk(ctx: Context, kids: dict[str, list[str]], codes: list[str], depth: int):
    for code in codes:
        yield depth, code
        yield from _walk(ctx, kids, kids[code], depth + 1)


def render_map(ctx: Context) -> str:
    """The Markdown for `docs/explore/map.md`."""
    top, kids = map_tree(ctx)
    out = [
        GENERATED_HEADER,
        "",
        "# Code map",
        "",
        "Every SVCv4 method code as one tree, from the classification down through the "
        "families and leaves to the cells shown as rows on a leaf's page. Each code links to its "
        "page or row. The badges say whether a code is a leaf, a combining code or a cell, and "
        "whether it is provisional.",
        "",
    ]
    if ctx.published:
        out += [
            "Codes used in the practice bundles show how many lines use them. Codes marked "
            "*not in registry* appear in a bundle but not in the registry.",
            "",
        ]
    out += [
        "Use + and − to open and close a branch, or the arrow keys once the tree has focus. "
        "Type in the box to find a code by its code, full id or label.",
        "",
        '<input id="map-filter" type="search" placeholder="Filter by code, id or label…" '
        'aria-label="Filter the code map" hidden>',
        "",
        '<div id="explorer-map" markdown>',
        "",
        *(_item(ctx, code, depth) for depth, code in _walk(ctx, kids, top, 0)),
        "",
        "</div>",
    ]
    return "\n".join(out) + "\n"


def render_map_data(ctx: Context) -> str:
    """`docs/explore/map-data.json`: `{code: {id, label, kind, provisional, lines, variants}}`
    for every code on the map, keys sorted."""
    top, kids = map_tree(ctx)
    data = {}
    for _, code in _walk(ctx, kids, top, 0):
        info = code_info(ctx, code)
        lines, variants = _counts(ctx, code)
        data[code] = {
            "id": master_id(code),
            "label": info.label,
            "kind": _kind(ctx, code),
            "provisional": info.provisional,
            "lines": lines,
            "variants": variants,
        }
    return json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
