"""The Line shape and Data items sections of a code page (spec §3.2 rows 5 and 7).

Data items are the registry's paths into the bundle (spec §4.3), grouped by structure.
"""

from __future__ import annotations

import json
import re

from svcv4_model.explorer.build import Context
from svcv4_model.explorer.links import Linker
from svcv4_model.explorer.pages.code_facts import (
    REL,
    CodeInfo,
    code_link,
    fields_seen,
    master_id,
    md_cell,
)

#: Registry examples not shown: a rule condition such as a gate's threshold (§1.3), or the
#: configuration model of derived specifications (out of scope for now, §12 Q17).
_HIDDEN_EXAMPLE = re.compile(r"\bunless\b|\bmust\b|[≥≤]|[<>]=?\s*\d|configur", re.I)


def hides_example(text: str | None) -> bool:
    """Whether a registry data-item example is left off the code page."""
    return bool(text) and bool(_HIDDEN_EXAMPLE.search(text or ""))


def _split_path(path: str) -> tuple[str, list[str]]:
    """`<structure>.<field>[.<key>]` -> structure and the rest; `line:X.score` keeps its colon."""
    head, *rest = path.split(".")
    return head, rest


def _structure_md(ctx: Context, linker: Linker, head: str) -> str:
    if head.startswith("line:*"):  # a shared step reads the line beside it
        return f"score on the `{head.removeprefix('line:*')}` line beside it"
    if head.startswith("line:"):
        return "score on the " + code_link(ctx, linker, head.removeprefix("line:")) + " line"
    if head.startswith("evidence:"):
        rtype = head.removeprefix("evidence:")
        return f"record [`{rtype}`]({REL}explore/blocks/records/{rtype}.md)"
    if head == "proposition":
        return "`proposition`"
    return f"[`{head}`]({REL}explore/blocks/data-items/{head}.md)"


def _data_item_specs(ctx: Context, code: str, rows: list[str]) -> list[dict]:
    """The code's registry data items, then its cells', one entry per path."""
    by_path: dict[str, dict] = {}
    for reader in [code, *rows]:
        if not ctx.nodes.in_registry(reader):
            continue
        for di in ctx.nodes.node(reader).get("dataItems", []):
            if not di.get("path"):
                continue
            entry = by_path.setdefault(di["path"], {**di, "readers": []})
            entry["readers"].append(reader)
    return list(by_path.values())


def path_blocks(ctx: Context, code: str, rows: list[str]) -> dict[str, set[str]]:
    """Building blocks the Data items table links: DataItem names and `evidence:` records."""
    out: dict[str, set[str]] = {"data-items": set(), "records": set()}
    for s in _data_item_specs(ctx, code, rows):
        head = _split_path(s["path"])[0]
        if head.startswith("evidence:"):
            out["records"].add(head.removeprefix("evidence:"))
        elif ":" not in head and head != "proposition":
            out["data-items"].add(head)
    return out


def _readers(code: str, readers: list[str]) -> str:
    """`CODE` and the cells that read a path; more than three cells are counted, not listed."""
    cells = [r for r in readers if r != code]
    parts = [f"`{code}`"] if code in readers else []
    if len(cells) > 3:
        parts.append(f"{len(cells)} cells")
    else:
        parts += [f"`{c}`" for c in cells]
    return ", ".join(parts)


def data_items_section(ctx: Context, linker: Linker, info: CodeInfo, rows: list[str]) -> list[str]:
    specs = _data_item_specs(ctx, info.code, rows)
    out = ["## Data items", ""]
    if specs:
        with_readers = any(ctx.nodes.in_registry(r) for r in rows)
        out += [
            f"Where the rule for `{info.code}` reads its inputs, as paths into the bundle. Each "
            "structure links to its building-block page.",
            "",
            "| Structure | Path | Role | Example |" + (" Read by |" if with_readers else ""),
            "|---|---|---|---|" + ("---|" if with_readers else ""),
        ]
        groups: dict[str, list[dict]] = {}
        for s in specs:
            groups.setdefault(_split_path(s["path"])[0], []).append(s)
        for head, items in groups.items():
            for i, s in enumerate(items):
                example = s.get("example") or ""
                example = "" if hides_example(example) else md_cell(example)
                row = (
                    f"| {_structure_md(ctx, linker, head) if i == 0 else ''} | `{s['path']}` "
                    f"| {s.get('role') or ''} | {example} |"
                )
                if with_readers:
                    row += f" {_readers(info.code, s['readers'])} |"
                out.append(row)
        out.append("")
    elif info.in_registry:
        out += [f"The registry lists no data items for `{info.code}`.", ""]
    if ctx.published:
        seen = fields_seen(ctx, {info.code, *rows})
        if seen:
            out += ["**Fields seen in practice:**", ""]
            out += [
                f"- [`{name}`]({REL}explore/blocks/data-items/{name}.md): "
                + ", ".join(f"`{f}`" for f in fields)
                for name, fields in seen.items()
            ]
            out.append("")
    return out


# --- line shape -----------------------------------------------------------------------------


def _item_stub(name: str, fields: list[list[str]]) -> dict:
    value: dict = {}
    for parts in fields:
        node = value
        for p in parts[:-1]:
            if not isinstance(node.get(p), dict):  # a field read whole and by one key
                node[p] = {}
            node = node[p]
        node.setdefault(parts[-1], "<…>")
    value["…"] = "…"
    return {"type": "DataItem", "name": name, "value": value}


def _item_stubs(ctx: Context, codes: list[str]) -> list[dict]:
    """DataItem stubs from the codes' registry paths, else from the fields seen in practice."""
    names: dict[str, list[list[str]]] = {}
    for code in codes:
        if not ctx.nodes.in_registry(code):
            continue
        for di in ctx.nodes.node(code).get("dataItems", []):
            head, rest = _split_path(di.get("path") or "")
            if rest and ":" not in head and head != "proposition":
                names.setdefault(head, []).append(rest)
    if not names:
        names = {n: [[f] for f in fs] for n, fs in fields_seen(ctx, set(codes)).items()}
    return [_item_stub(n, fs) for n, fs in names.items()] or ["<DataItem>"]


def _line_stub(code: str, items: list) -> dict:
    return {
        "type": "EvidenceLine",
        "name": f"{code}(<number>)",
        "specifiedBy": {
            "type": "Method",
            "id": master_id(code),
            "name": code,
            "description": "<…>",
            "methodType": "<…>",
        },
        "directionOfEvidenceProvided": "supports | disputes | neutral",
        "scoreOfEvidenceProvided": "<number>",
        "hasEvidenceItems": items,
    }


def _child_stub(code: str) -> dict:
    return {"type": "EvidenceLine", "specifiedBy": {"id": master_id(code), "name": code}, "…": "…"}


def line_shape(ctx: Context, info: CodeInfo, children: list[str], rows: list[str]) -> list[str]:
    code = info.code
    if info.kind == "combining":
        # a combining line may carry DataItems of its own (PFD reads variantConsequence)
        own = _item_stubs(ctx, [code]) if path_blocks(ctx, code, [])["data-items"] else []
        items: list = [*own, *(_child_stub(c) for c in children)]
        text = f"holds one line per child code ({', '.join(f'`{c}`' for c in children)})"
        if own:
            names = ", ".join(f"`{s['name']}`" for s in own)
            text = f"holds its own {names} `DataItem` and one line per child code (" + (
                ", ".join(f"`{c}`" for c in children) + ")"
            )
    elif cells := [r for r in rows if ctx.nodes.in_registry(r)]:
        first = next((c for c in cells if not ctx.nodes.children(c)), cells[0])
        items = [_line_stub(first, _item_stubs(ctx, [first, code])), "…"]
        text = "holds cell lines, and each cell line holds `DataItem`s"
    else:
        items = _item_stubs(ctx, [code])
        text = "holds `DataItem`s"
    minted = [r for r in rows if not ctx.nodes.in_registry(r)]
    if minted:
        text += (
            ". In the practice bundles, its lines also hold child lines for "
            + ", ".join(f"`{m}`" for m in minted)
            + ", which the registry has no node for"
        )
    if info.parent is None:
        shape = {
            "type": "Statement",
            "proposition": {"type": "VariantPathogenicityProposition", "…": "…"},
            "direction": "supports | disputes | neutral",
            "score": "<number>",
            "classification": {"type": "MappableConcept", "primaryCoding": {"system": "SVCv4"}},
            "specifiedBy": _line_stub(code, [])["specifiedBy"],
            "hasEvidenceLines": items,
        }
        lead = f"The `{code}` classification is a `Statement` whose `hasEvidenceLines` {text}."
    else:
        shape = _line_stub(code, items)
        lead = f"A `{code}` line is an `EvidenceLine` whose `hasEvidenceItems` {text}."
    return [
        "## Line shape",
        "",
        lead + " Values in angle brackets are placeholders.",
        "",
        "```json",
        json.dumps(shape, indent=2, ensure_ascii=False),
        "```",
        "",
    ]
