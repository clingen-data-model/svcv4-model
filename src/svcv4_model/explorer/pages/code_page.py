"""One code page, `explore/codes/<CODE>.md` (spec §3.2), with its cells and back references.

The page names the rule pattern and links out; it never restates points, thresholds or caps
(spec §1.3, §3.3). Only master `svcv4:<CODE>:4.0` ids appear (spec §12, Q17).
"""

from __future__ import annotations

from collections import Counter

from svcv4_model.explorer.build import GENERATED_HEADER, Context
from svcv4_model.explorer.links import Linker
from svcv4_model.explorer.pages.code_facts import (
    REL,
    CodeInfo,
    code_description,
    code_info,
    code_link,
    fields_seen,
    index_entries,
    line_refs,
    master_id,
    md_cell,
    minted_children,
    minted_lines,
    minted_page_codes,
    plural,
    row_codes,
    trail,
    variant_url,
)
from svcv4_model.explorer.pages.code_shape import data_items_section, line_shape, path_blocks

#: Codes with a "Rules as documented" page, `reference/rules/<code>.md`; the first one on a
#: code's trail names its page.
RULE_FAMILIES = ("POP", "CLN", "LOC", "PFD")
STATUSES = ("scored", "ND", "NA", "NE", "not selected")


def _backref_links(ctx: Context, code: str) -> str:
    """One link per line; a variant's second and later lines get `(2)`, `(3)`."""
    seen: Counter[str] = Counter()
    links = []
    for r in line_refs(ctx, code):
        seen[r.slug] += 1
        text = md_cell(ctx.title(r.slug)) + (f" ({seen[r.slug]})" if seen[r.slug] > 1 else "")
        links.append(f"[{text}]({variant_url(r.slug, r.anchor)})")
    return "; ".join(links)


def _cells_section(ctx: Context, linker: Linker, code: str, rows: list[str]) -> list[str]:
    if any(ctx.nodes.in_registry(c) for c in rows):
        intro = (
            f"The case-type cells beneath `{code}`. They are part of the specification's "
            f"rule for `{code}`, so they are rows here, not pages. A line whose `specifiedBy.id` "
            "names a cell links to its row."
        )
    else:
        intro = (
            f"Codes the practice bundles use beneath `{code}`. A line with one of these ids "
            "links to its row."
        )
    if not all(ctx.nodes.in_registry(c) for c in rows):
        intro += " Rows marked *not in registry* are codes the registry has no node for."
    out = [
        "## Cells",
        "",
        intro,
        "",
        "| Cell | Under | Meaning |" + (" In practice |" if ctx.published else ""),
        "|---|---|---|" + ("---|" if ctx.published else ""),
    ]
    for c in rows:
        if ctx.nodes.in_registry(c):
            under = [ctx.nodes.parent(c)]
            meaning = md_cell(code_description(ctx, c))
        else:
            under = sorted({r.parent_code for r in minted_lines(ctx)[c] if r.parent_code})
            meaning = "*not in registry* · " + md_cell(code_description(ctx, c))
        row = (
            f'| <span id="{c}"></span>`{c}`<br><small>`{master_id(c)}`</small> '
            f"| {', '.join(code_link(ctx, linker, u) for u in under if u)} | {meaning} |"
        )
        if ctx.published:
            row += f" {_backref_links(ctx, c) or '—'} |"
        out.append(row)
    return [*out, ""]


def _record_types(ctx: Context, codes: list[str]) -> tuple[Counter[str], dict[str, set[str]]]:
    """Record type -> references, and record type -> slugs, through `sourceRecords`."""
    refs_by_type: Counter[str] = Counter()
    slugs: dict[str, set[str]] = {}
    for code in codes:
        for r in line_refs(ctx, code):
            for di in r.data_items:
                value = di.get("value")
                pointers = value.get("sourceRecords", []) if isinstance(value, dict) else []
                for p in pointers:
                    rtype = _record_type(ctx.bundles[r.slug], p)
                    if rtype:
                        refs_by_type[rtype] += 1
                        slugs.setdefault(rtype, set()).add(r.slug)
    return refs_by_type, slugs


def _record_type(bundle: dict, pointer: str) -> str | None:
    if not pointer.startswith("#/evidence/"):
        return None
    key = pointer.removeprefix("#/evidence/").split("/")[0].replace("~1", "/").replace("~0", "~")
    rec = bundle.get("evidence", {}).get(key)
    if rec is None:
        return None
    return rec.get("name") if rec.get("type") == "DataItem" else rec.get("type")


def _records_section(ctx: Context, codes: list[str]) -> list[str]:
    refs_by_type, slugs = _record_types(ctx, codes)
    if not refs_by_type:
        return []
    out = [
        "## Records it draws on",
        "",
        "The data items' `sourceRecords` point to these record types in the bundle's `evidence` "
        "section.",
        "",
    ]
    for rtype in sorted(refs_by_type):
        out.append(
            f"- [`{rtype}`]({REL}explore/blocks/records/{rtype}.md): "
            f"{plural(refs_by_type[rtype], 'reference')} in "
            f"{plural(len(slugs[rtype]), 'practice variant')}"
        )
    return [*out, ""]


def _specification(ctx: Context, info: CodeInfo) -> list[str]:
    code = info.code
    seen = sorted(
        {r.line["specifiedBy"].get("methodType", "") for r in line_refs(ctx, code)} - {""}
    )
    out = ["## Specification", ""]
    if info.in_registry:
        title = f" ({info.pattern_title})" if info.pattern_title else ""
        out += [
            f"- **Ruleset id:** `{master_id(code)}`, in the master specification `svcv4:4.0`",
            f"- **Pattern** (registry `methodType`): `{info.pattern}`{title}",
            f"- **Group:** {info.group} · **Output kind:** {info.output_kind}",
        ]
    else:
        out.append(f"- **Ruleset id:** none in the registry; the bundles use `{master_id(code)}`")
    if seen:
        out.append(
            "- **`methodType` in the practice bundles:** " + ", ".join(f"`{m}`" for m in seen)
        )
    out += [
        "",
        "The pattern names the rule; the specification defines it, and this page does not restate "
        "it.",
        "",
    ]
    return out


def _outcomes(ctx: Context, info: CodeInfo) -> list[str]:
    code = info.code
    if info.pattern == "select_one":
        scored = (
            f"A scored `{code}` line's `evidenceOutcome` names the family it selected, coded in "
            f"`SVCv4` (for example `MIS`); its `name` is `{code}(<score>)`."
        )
    else:
        scored = (
            f"A scored line has no `evidenceOutcome`; its `name` is `{code}(<score>)`, "
            "such as `CLN_AFF_MONO_CONS_EXCL(0.5)`."
        )
    out = [
        "## Outcomes without a score",
        "",
        f"A `{code}` line carries no score when it is **ND** (no data: none is available now), "
        "**NA** (not applicable: not relevant to the variant and the MDE's mechanism) or **NE** "
        "(not evaluated: not searched). Each is a coded `evidenceOutcome` in the `SVCv4` "
        "system, with code `ND`, `NA` or `NE`. " + scored,
        "",
    ]
    if ctx.published:
        counts = Counter(e["status"] for e in index_entries(ctx, code))
        if counts:
            shown = [s for s in STATUSES if counts[s]] + sorted(set(counts) - set(STATUSES))
            out += [
                "In the practice variants: " + " · ".join(f"{s} {counts[s]}" for s in shown),
                "",
            ]
    return out


def _in_practice(ctx: Context, code: str, has_rows: bool) -> list[str]:
    out = ["## In practice", ""]
    if not ctx.published:
        return [
            *out,
            '!!! note "Practice examples not yet published"',
            f"    This section will list every line specified by `{master_id(code)}` once the "
            "practice variant bundles are published.",
            "",
        ]
    entries = sorted(index_entries(ctx, code), key=lambda e: e["slug"])  # stable: keeps line order
    if not entries:
        out.append(f"No practice variant has a line specified by `{master_id(code)}` yet.")
    else:
        out += [
            f"Every line specified by `{master_id(code)}` across the practice variants, one row "
            "per line.",
            "",
            "| Variant | Line | Parent | Status | Score | Contents |",
            "|---|---|---|---|---|---|",
        ]
        for e in entries:
            parent = (
                f"[`{e['parentCode']}`]({variant_url(e['slug'], e['parentAnchor'])})"
                if e["parentCode"]
                else "—"
            )
            score = "—" if e["score"] is None else f"{e['score']:g}"
            contents = (
                plural(e["nChildLines"], "child line")
                if e["nChildLines"]
                else plural(e["nDataItems"], "data item")
                if e["nDataItems"]
                else "—"
            )
            out.append(
                f"| [{md_cell(ctx.title(e['slug']))}]({variant_url(e['slug'])}) "
                f"| [`{e['anchor'].removeprefix('line-')}`]({variant_url(e['slug'], e['anchor'])}) "
                f"| {parent} | {e['status']} | {score} | {contents} |"
            )
    if has_rows:
        out += ["", "Lines for the cells are listed on their rows under *Cells*."]
    return [*out, ""]


def _rules(ctx: Context, code: str) -> list[str]:
    family = next((a for a in trail(ctx, code) if a in RULE_FAMILIES), None)
    if (
        family is None
        or not (ctx.docs_dir / "reference" / "rules" / f"{family.lower()}.md").is_file()
    ):
        return []
    return [
        "## Rules as documented",
        "",
        f"The scoring tables for `{family}`, as written in the SVCv4 drafts, are on "
        f"[Rules as documented: {family}]({REL}reference/rules/{family.lower()}.md). The rules "
        "belong to the specification, not to this model.",
        "",
    ]


# --- the page -------------------------------------------------------------------------------


def _header(ctx: Context, linker: Linker, info: CodeInfo, has_lines: bool) -> list[str]:
    code = info.code
    facts = [f"**Method id:** `{master_id(code)}`", info.kind]
    facts.append(f"pattern `{info.pattern}`" if info.in_registry else "not in registry")
    if ctx.published:
        entries = index_entries(ctx, code)
        n_variants = len({e["slug"] for e in entries})
        facts.append(f"{plural(len(entries), 'line')} in {plural(n_variants, 'practice variant')}")
    crumbs = [f"`{c}`" if c == code else code_link(ctx, linker, c) for c in trail(ctx, code)]
    out = [
        "---",
        "search:",
        "  boost: 2",
        "---",
        "",
        GENERATED_HEADER,
        "",
        f"# `{code}` — {info.label}",
        "",
        " · ".join(facts),
        "",
        " › ".join(crumbs),
        "",
    ]
    if ctx.published and not has_lines and info.in_registry:
        out += [
            '!!! note "No practice example yet"',
            "    The registry has this code, but no practice variant has a line for it yet.",
            "",
        ]
    if not info.in_registry:
        out += [
            '!!! warning "Not in registry"',
            "    The practice bundles use this code, but the registry has no node for it.",
            "",
        ]
    if info.provisional:
        out += ['!!! info "Provisional"', "    The registry flags this node as provisional.", ""]
    return out


def _where(ctx: Context, linker: Linker, info: CodeInfo, children: list[str]) -> list[str]:
    out = ["## Where it sits", ""]
    used_under = ctx.nodes.used_under(info.code)
    if used_under:  # a shared step: registered once, used under several lines
        out.append(f"- **Registered under:** {code_link(ctx, linker, info.parent)}")
        out.append("- **Used under:** " + ", ".join(code_link(ctx, linker, u) for u in used_under))
    elif info.parent:
        out.append(f"- **Parent:** {code_link(ctx, linker, info.parent)}")
        sibs = ctx.nodes.children(info.parent) + minted_children(ctx, info.parent)
        sibs = [s for s in sibs if s != info.code]
        out.append(
            "- **Siblings:** " + (", ".join(code_link(ctx, linker, s) for s in sibs) or "none")
        )
    else:
        out.append("- **Parent:** none; this is the top of the tree")
    if info.kind == "combining":
        out.append("- **Children:** " + ", ".join(code_link(ctx, linker, c) for c in children))
    return [*out, ""]


def _children(ctx: Context, linker: Linker, info: CodeInfo, children: list[str]) -> list[str]:
    out = [
        "## Children",
        "",
        f"How the children combine is named by the pattern `{info.pattern}` and defined in the "
        "specification; see *Specification* below."
        if info.in_registry
        else "How the children combine is set by the specification.",
        "",
        "| Code | Label | Group | Output kind |",
        "|---|---|---|---|",
    ]
    for c in children:
        k = code_info(ctx, c)
        label = md_cell(k.label) + ("" if k.in_registry else " · *not in registry*")
        out.append(
            f"| {code_link(ctx, linker, c)} | {label} | {k.group or '—'} | {k.output_kind or '—'} |"
        )
    return [*out, ""]


def _page_parts(ctx: Context, code: str) -> tuple[CodeInfo, list[str]]:
    info = code_info(ctx, code)
    return info, (row_codes(ctx, code) if info.kind == "leaf" else [])


def linked_blocks(ctx: Context) -> dict[str, set[str]]:
    """Every building block a code page links to, by kind, so that page is generated."""
    out: dict[str, set[str]] = {"data-items": set(), "records": set(), "concepts": set()}
    for code in [*ctx.nodes.page_codes(), *minted_page_codes(ctx)]:
        info, rows = _page_parts(ctx, code)
        for kind, names in path_blocks(ctx, code, rows).items():
            out[kind] |= names
        if info.kind == "leaf" and ctx.published:
            out["data-items"] |= set(fields_seen(ctx, {code, *rows}))
        out["records"] |= set(_record_types(ctx, [code, *rows])[0])
    return out


def render_code_page(code: str, ctx: Context) -> str:
    """The Markdown for `docs/explore/codes/<code>.md` (spec §3.2)."""
    linker = Linker(ctx.nodes, REL)
    info, rows = _page_parts(ctx, code)
    children = (
        (ctx.nodes.children(code) + ctx.nodes.steps_used_under(code)) if info.in_registry else []
    ) + minted_children(ctx, code)
    has_lines = any(line_refs(ctx, c) for c in [code, *rows])
    what = ctx.sidecars.get(code) or code_description(ctx, code)
    out = _header(ctx, linker, info, has_lines)
    out += ["## What it means", "", what.strip(), ""]
    out += _where(ctx, linker, info, children)
    out += line_shape(ctx, info, children, rows)
    if info.kind == "combining":
        out += _children(ctx, linker, info, children)
        if any(path_blocks(ctx, code, []).values()):  # its own DataItems (PFD)
            out += data_items_section(ctx, linker, info, rows)
    else:
        out += data_items_section(ctx, linker, info, rows)
    if rows:
        out += _cells_section(ctx, linker, code, rows)
    out += _records_section(ctx, [code, *rows])
    out += _specification(ctx, info)
    out += _outcomes(ctx, info)
    out += _in_practice(ctx, code, bool(rows))
    out += _rules(ctx, code)
    return "\n".join(out).rstrip("\n") + "\n"
