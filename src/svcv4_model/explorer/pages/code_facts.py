"""Facts about a code shared by the explorer's code pages: registry node or bundle lines.

A code the registry lacks but a bundle uses is page-minted (spec §3.1); it is shown as a row
beneath its leaf, or on a page of its own, with the *not in registry* marker.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from svcv4_model.explorer.build import Context
from svcv4_model.explorer.bundles import LineRef
from svcv4_model.explorer.links import Linker

REL = "../../"  # from docs/explore/codes/<CODE>.md up to docs/
PVS = "examples/practice-variant-set"


def master_id(code: str) -> str:
    return f"svcv4:{code}:4.0"


@dataclass(frozen=True)
class CodeInfo:
    """What the page says about a code, from the registry or, if absent, its first bundle line."""

    code: str
    label: str
    in_registry: bool
    parent: str | None
    kind: str  # leaf | combining
    pattern: str | None
    pattern_title: str | None
    group: str | None
    output_kind: str | None
    provisional: bool


def line_refs(ctx: Context, code: str) -> list[LineRef]:
    """The bundle lines specified by the code's master id, in bundle order."""
    return ctx.lines_by_code.get(code, [])


def minted_lines(ctx: Context) -> dict[str, list[LineRef]]:
    """Bundle lines whose code the registry lacks, by code."""
    return {c: refs for c, refs in ctx.lines_by_code.items() if not ctx.nodes.in_registry(c)}


def minted_page_codes(ctx: Context) -> list[str]:
    """Codes not in the registry that get a page of their own (not a row beneath a leaf)."""
    return sorted(
        code
        for code, refs in minted_lines(ctx).items()
        if any(ctx.nodes.page_host(code, r.parent_code) == code for r in refs)
    )


def generated_pages(ctx: Context) -> set[str]:
    """Every code whose page `build_all` writes."""
    return set(ctx.nodes.page_codes()) | set(minted_page_codes(ctx))


def code_info(ctx: Context, code: str) -> CodeInfo:
    nodes = ctx.nodes
    if nodes.in_registry(code):
        n = nodes.node(code)
        return CodeInfo(
            code=code,
            label=n["label"],
            in_registry=True,
            parent=nodes.parent(code),
            kind=nodes.display_kind(code),
            pattern=n.get("methodType"),
            pattern_title=n.get("patternTitle"),
            group=n.get("group"),
            output_kind=n.get("outputKind"),
            provisional=bool(n.get("provisional")),
        )
    refs = line_refs(ctx, code)
    if not refs:
        raise KeyError(f"{code}: not in the registry and in no bundle")
    sb = refs[0].line["specifiedBy"]
    return CodeInfo(
        code=code,
        label=sb.get("description") or code,
        in_registry=False,
        parent=refs[0].parent_code,
        kind="combining" if any(r.n_child_lines for r in refs) else "leaf",
        pattern=None,
        pattern_title=None,
        group=None,
        output_kind=None,
        provisional=False,
    )


def _bundle_parent(ctx: Context, code: str) -> str | None:
    refs = line_refs(ctx, code)
    return refs[0].parent_code if refs else None


def host_of(ctx: Context, code: str) -> str:
    """The code whose page shows this code; page-minted codes go through their bundle parent."""
    parent = None if ctx.nodes.in_registry(code) else _bundle_parent(ctx, code)
    return ctx.nodes.page_host(code, parent)


def code_link(ctx: Context, linker: Linker, code: str, rel: str = REL) -> str:
    """A Markdown link to the code's page or row, or plain `` `CODE` `` when no page is written.

    Page-minted codes find their host through their bundle parent. `rel` is the path from the
    linking page up to docs/.
    """
    parent = None if ctx.nodes.in_registry(code) else _bundle_parent(ctx, code)
    if not ctx.nodes.in_registry(code) and not line_refs(ctx, code):
        return f"`{code}`"  # e.g. a registry path naming a code no bundle or registry node has
    if ctx.nodes.page_host(code, parent) not in generated_pages(ctx):
        return f"`{code}`"
    return linker.code_md(code, rel, parent)


def trail(ctx: Context, code: str) -> list[str]:
    """Root-first path to the code: registry ancestors, then any chain of page-minted parents."""
    chain = [code]
    while not ctx.nodes.in_registry(chain[-1]):
        parent = _bundle_parent(ctx, chain[-1])
        if parent is None or parent in chain:
            return chain[::-1]
        chain.append(parent)
    return ctx.nodes.ancestors(chain[-1]) + chain[-2::-1]


def minted_children(ctx: Context, code: str) -> list[str]:
    """Page-minted codes with their own page whose bundle parent is `code`."""
    return [
        c for c in minted_page_codes(ctx) if any(r.parent_code == code for r in line_refs(ctx, c))
    ]


def row_codes(ctx: Context, code: str) -> list[str]:
    """Registry cells and page-minted codes shown as rows on this code's page, in order."""
    nodes = ctx.nodes
    cells = [
        c
        for c in nodes.all_codes()
        if c != code and nodes.is_cell(c) and nodes.page_host(c) == code
    ]
    minted = [
        c
        for c, refs in sorted(minted_lines(ctx).items())
        if any(nodes.page_host(c, r.parent_code) == code and c != code for r in refs)
    ]
    return cells + minted


def code_description(ctx: Context, code: str) -> str:
    """The one-line meaning: registry (first sentence), else the bundle line's description."""
    if ctx.nodes.in_registry(code):
        return ctx.descriptions.get(code) or ctx.nodes.short_description(code)
    refs = line_refs(ctx, code)
    return refs[0].line["specifiedBy"].get("description", "") if refs else ""


_CODE_SPAN = re.compile(r"(`+)(.+?)\1", re.S)
_CELL_ESCAPES = str.maketrans({"[": "\\[", "]": "\\]", "<": "&lt;", ">": "&gt;"})


def md_cell(text: str) -> str:
    """Plain text made safe for one Markdown table cell, or the text of a link built around it.

    `|` is escaped everywhere; `[`, `]`, `<` and `>` only outside code spans, where an escape
    would show literally.
    """
    out, pos = [], 0
    for m in _CODE_SPAN.finditer(text):
        out += [text[pos : m.start()].translate(_CELL_ESCAPES), m.group(0)]
        pos = m.end()
    out.append(text[pos:].translate(_CELL_ESCAPES))
    return "".join(out).replace("|", "\\|").replace("\n", " ")


def plural(n: int, word: str) -> str:
    return f"{n} {word}" if n == 1 else f"{n} {word}s"


def variant_url(slug: str, anchor: str | None = None) -> str:
    return f"{REL}{PVS}/{slug}.md" + (f"#{anchor}" if anchor else "")


def index_entries(ctx: Context, code: str) -> list[dict]:
    """The pvs-index `lines` entries specified by the code's master id."""
    return [e for e in ctx.index.get("lines", {}).get(code, []) if e["id"] == master_id(code)]


def fields_seen(ctx: Context, codes: set[str]) -> dict[str, list[str]]:
    """DataItem name -> the value fields seen on lines of these codes, across the bundles."""
    out: dict[str, set[str]] = {}
    for name, entries in ctx.index.get("dataItems", {}).items():
        for e in entries:
            if e["lineCode"] in codes:
                out.setdefault(name, set()).update(e["fields"])
    return {name: sorted(fields) for name, fields in sorted(out.items())}
