"""Building-block pages, `explore/blocks/<kind>/<name>.md`, and their index (spec §4).

A block is a data item, a record type or a concept type. Its page shows the shape seen in the
practice bundles (or, before they are published, the fields the registry reads), what uses it, and
where it appears. It shows data shapes only, never point values, thresholds or caps (spec §1.3).
"""

from __future__ import annotations

import json
import re
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field

from svcv4_model.explorer.build import BLOCK_KINDS, GENERATED_HEADER, Context
from svcv4_model.explorer.links import Linker, record_anchor
from svcv4_model.explorer.pages.code_facts import code_link, host_of, master_id, md_cell
from svcv4_model.explorer.pages.code_page import linked_blocks
from svcv4_model.explorer.pages.code_shape import hides_example
from svcv4_model.explorer.pages.variant_page import pointers
from svcv4_model.explorer.tree import HIDDEN

REL = "../../../"  # from docs/explore/blocks/<kind>/<name>.md up to docs/
PVS = "examples/practice-variant-set"
EXAMPLE_MAX = 60
#: More cells than this beneath one host are counted, not listed (as on the code pages).
MAX_CELLS = 3

#: Record types written whether or not a bundle carries them (plan Task 7).
FIXED_RECORDS = (
    "CaseObservation",
    "CohortAlleleFrequencyStudyResult",
    "ComputationalVariantFunctionalImpactAnalysisResult",
    "ExperimentalVariantFunctionalImpactStudyResult",
    "Statement",
    "epidemiologyRecord",
    "locusPhenotypeRecord",
)
FIXED_CONCEPTS = ("Gene", "Disease", "MOI", "Transcript", "MappableConcept")
#: The proposition slot that points to each concept type, for registry `proposition.<slot>` paths.
SLOT_CONCEPTS = {
    "geneContextQualifier": "Gene",
    "objectCondition": "Disease",
    "modeOfInheritanceQualifier": "MOI",
    "transcriptQualifier": "Transcript",
}
NOUNS = {"data-items": "data item", "records": "record type", "concepts": "concept type"}
HEADINGS = {"data-items": "Data items", "records": "Record types", "concepts": "Concept types"}
NOT_PUBLISHED = [
    '!!! note "Practice examples not yet published"',
    "    This section will show what the practice variant bundles carry once they are published.",
    "",
]


@dataclass(frozen=True)
class RegistryPath:
    """One registry data-item path, read as `(kind, name)` plus the field the rule reads."""

    code: str
    kind: str
    name: str
    field: str
    role: str
    example: str


def registry_paths(ctx: Context) -> list[RegistryPath]:
    """The registry's paths into the bundle that name a building block (spec §4.3).

    `<dataItem>.<field>` names a data item, `evidence:<type>.<field>` a record type and
    `proposition.<slot>` the concept type the slot points to; `line:` paths name no block.
    """
    out = []
    for code in ctx.nodes.all_codes():
        if code in HIDDEN:
            continue
        for di in ctx.nodes.node(code).get("dataItems", []):
            head, *rest = (di.get("path") or "").split(".")
            if head.startswith("evidence:"):
                kind, name = "records", head.removeprefix("evidence:")
            elif head == "proposition":
                kind, name = "concepts", SLOT_CONCEPTS.get(rest[0] if rest else "", "")
            elif head and ":" not in head:
                kind, name = "data-items", head
            else:
                continue
            if name:
                out.append(
                    RegistryPath(
                        code=code,
                        kind=kind,
                        name=name,
                        field=".".join(rest),
                        role=di.get("role") or "",
                        example=di.get("example") or "",
                    )
                )
    return out


def block_names(ctx: Context) -> dict[str, list[str]]:
    """Every block that gets a page, by kind: those the code pages link, the fixed lists, the
    registry paths' blocks and, when published, every block the bundles carry."""
    out: dict[str, set[str]] = {kind: set() for kind in BLOCK_KINDS}
    for kind, names in linked_blocks(ctx).items():
        out[kind] |= names
    out["records"] |= set(FIXED_RECORDS)
    out["concepts"] |= set(FIXED_CONCEPTS)
    for p in registry_paths(ctx):
        out[p.kind].add(p.name)
    if ctx.published:
        out["data-items"] |= set(ctx.index["dataItems"])
        out["records"] |= set(ctx.index["records"])
        out["concepts"] |= set(ctx.index["concepts"])
    return {kind: sorted(names - {""}) for kind, names in out.items()}


# --- reading the bundles --------------------------------------------------------------------


def _unescape(token: str) -> str:
    return token.replace("~1", "/").replace("~0", "~")


def resolve(bundle: dict, pointer: str) -> object:
    """The value a `#/…` JSON Pointer names inside the bundle."""
    node: object = bundle
    for token in pointer.removeprefix("#/").split("/"):
        token = _unescape(token)
        node = node[int(token)] if isinstance(node, list) else node[token]  # type: ignore[index]
    return node


def record_type(rec: dict) -> str:
    """A record's block name: its `type`, or its `name` when it is a plain `DataItem`."""
    return rec.get("name", "") if rec.get("type") == "DataItem" else rec.get("type", "")


def concept_type(con: dict) -> str:
    return con.get("conceptType", "MappableConcept")


@dataclass
class Usage:
    """Who uses each block in the practice bundles; empty when nothing is published."""

    #: (kind, name) -> codes whose lines carry the data item, or carry one that cites the record
    line_codes: dict[tuple[str, str], set[str]] = field(default_factory=dict)
    #: record type -> data-item names that point to it, and the reverse
    cited_by: dict[str, set[str]] = field(default_factory=dict)
    cites: dict[str, set[str]] = field(default_factory=dict)
    #: concept type -> proposition slots, and record types, that point to it
    slots: dict[str, set[str]] = field(default_factory=dict)
    record_refs: dict[str, set[str]] = field(default_factory=dict)


def usage(ctx: Context) -> Usage:
    out = Usage()
    for name, entries in ctx.index.get("dataItems", {}).items():
        for e in entries:
            bundle = ctx.bundles[e["slug"]]
            master = e["lineId"] == master_id(e["lineCode"])
            if master:
                out.line_codes.setdefault(("data-items", name), set()).add(e["lineCode"])
            item = resolve(bundle, e["pointer"])
            for sec, key in pointers(item.get("value") if isinstance(item, dict) else None):
                rec = bundle.get(sec, {}).get(key)
                if sec != "evidence" or rec is None:
                    continue
                rtype = record_type(rec)
                out.cites.setdefault(name, set()).add(rtype)
                out.cited_by.setdefault(rtype, set()).add(name)
                if master:
                    out.line_codes.setdefault(("records", rtype), set()).add(e["lineCode"])
    for bundle in ctx.bundles.values():
        concepts = bundle.get("concepts", {})
        for statement in bundle["classification"].values():
            for slot, value in (statement.get("proposition") or {}).items():
                for sec, key in pointers(value):
                    if sec == "concepts" and key in concepts:
                        out.slots.setdefault(concept_type(concepts[key]), set()).add(slot)
        for rec in bundle.get("evidence", {}).values():
            for sec, key in pointers(rec):
                if sec == "concepts" and key in concepts:
                    ctype = concept_type(concepts[key])
                    out.record_refs.setdefault(ctype, set()).add(record_type(rec))
    return out


def index_entries(ctx: Context, kind: str, name: str) -> list[dict]:
    """The pvs-index entries for a block: `dataItems`, `records` or `concepts`, by name."""
    section = "dataItems" if kind == "data-items" else kind
    return ctx.index.get(section, {}).get(name, [])


def _occurrences(ctx: Context, kind: str, name: str) -> list[tuple[str, dict]]:
    """`(slug, object)` for each place the bundles carry the block: the data item, the record or
    the concept."""
    return [
        (e["slug"], resolve(ctx.bundles[e["slug"]], e["pointer"]))
        for e in index_entries(ctx, kind, name)
    ]


# --- page parts -----------------------------------------------------------------------------


def _display(value: object) -> object:
    """The value with each `#/<section>/<key>` pointer shown as `→ <key>`."""
    if isinstance(value, str):
        m = re.match(r"^#/(?:variants|concepts|evidence)/([^/]+)", value)
        return f"→ {_unescape(m.group(1))}" if m else value
    if isinstance(value, dict):
        return {k: _display(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_display(v) for v in value]
    return value


def example_text(value: object) -> str:
    """One short example, JSON-encoded and cut to `EXAMPLE_MAX` characters, as a code span."""
    text = json.dumps(_display(value), ensure_ascii=False)
    if len(text) > EXAMPLE_MAX:
        text = text[: EXAMPLE_MAX - 1] + "…"
    return f"`` {text} ``" if "`" in text else f"`{text}`"


def _fields(obj: object, expand_value: bool) -> Iterator[tuple[str, object]]:
    if not isinstance(obj, dict):
        yield "(value)", obj
        return
    for key, value in obj.items():
        if expand_value and key == "value" and isinstance(value, dict):
            for sub, v in value.items():
                yield f"value.{sub}", v
        else:
            yield key, value


def _field_table(objects: list[object], expand_value: bool) -> list[str]:
    counts: dict[str, int] = {}
    examples: dict[str, object] = {}
    for obj in objects:
        for name, value in _fields(obj, expand_value):
            counts[name] = counts.get(name, 0) + 1
            examples.setdefault(name, value)
    out = ["| Field | Seen in | Example |", "|---|---|---|"]
    out += [
        f"| `{name}` | {n} of {len(objects)} | {md_cell(example_text(examples[name]))} |"
        for name, n in counts.items()
    ]
    return [*out, ""]


def _shape(ctx: Context, kind: str, name: str) -> list[str]:
    out = ["## Shape", ""]
    if ctx.published:
        found = _occurrences(ctx, kind, name)
        if not found:
            return [*out, "No practice variant carries it yet.", ""]
        if kind == "data-items":
            objects = [o.get("value") if isinstance(o, dict) else o for _, o in found]
            lead = (
                f"The fields of the `value` of each `{name}` data item in the practice bundles: "
                "how many carry the field, and one example."
            )
        else:
            objects = [o for _, o in found]
            lead = (
                f"The fields of each `{name}` {'record' if kind == 'records' else 'concept'} in "
                "the practice bundles: how many carry the field, and one example."
            )
        note = " Pointers into the bundle are shown as `→ <key>`. An absent field is one the "
        note += "curator did not report."
        return [*out, lead + note, "", *_field_table(objects, kind == "records")]
    out += NOT_PUBLISHED
    if kind != "data-items":
        return out
    rows: dict[str, RegistryPath] = {}
    for p in registry_paths(ctx):
        if p.kind == kind and p.name == name and p.field:
            rows.setdefault(p.field, p)
    if not rows:
        return [*out, "The registry names no fields of it.", ""]
    out += [
        f"The fields of the `value` that the registry's rules read, from its paths "
        f"`{name}.<field>`.",
        "",
        "| Field | Role | Example |",
        "|---|---|---|",
    ]
    for f, p in rows.items():
        example = "—" if not p.example or hides_example(p.example) else md_cell(p.example)
        out.append(f"| `{f}` | {p.role} | {example} |")
    return [*out, ""]


def _sorted_codes(ctx: Context, codes: Iterable[str]) -> list[str]:
    order = ctx.code_order
    return sorted(codes, key=lambda c: (order.get(c, len(order)), c))


def host_bullets(ctx: Context, codes: Iterable[str], max_cells: int | None = None) -> list[str]:
    """One bullet per page host, with the cells and minted rows beneath it in brackets."""
    linker = Linker(ctx.nodes, REL)
    groups: dict[str, list[str]] = {}
    for code in _sorted_codes(ctx, codes):
        rows = groups.setdefault(host_of(ctx, code), [])
        if code != host_of(ctx, code):
            rows.append(code)
    out = []
    for host in _sorted_codes(ctx, groups):
        rows = groups[host]
        text = f"- {code_link(ctx, linker, host, REL)}"
        if max_cells is not None and len(rows) > max_cells:
            text += f" ({len(rows)} cells)"
        elif rows:
            text += " (" + ", ".join(code_link(ctx, linker, c, REL) for c in rows) + ")"
        out.append(text)
    return out


def _block_links(kind: str, names: Iterable[str]) -> str:
    return ", ".join(f"[`{n}`](../{kind}/{n}.md)" for n in sorted(names))


def _used_by(ctx: Context, use: Usage, kind: str, name: str) -> list[str]:
    out = ["## Used by", ""]
    body: list[str] = []
    lines = use.line_codes.get((kind, name), set())
    readers = [p for p in registry_paths(ctx) if p.kind == kind and p.name == name]
    if kind == "records" and use.cited_by.get(name):
        body += ["Data items that point to it: " + _block_links("data-items", use.cited_by[name])]
        body.append("")
    if kind == "concepts" and use.slots.get(name):
        slots = ", ".join(f"`{s}`" for s in sorted(use.slots[name]))
        body += [f"Proposition slots that point to it: {slots}.", ""]
    if kind == "concepts" and use.record_refs.get(name):
        body += ["Records that point to it: " + _block_links("records", use.record_refs[name])]
        body.append("")
    if lines:
        what = "it" if kind == "data-items" else "those data items"
        body += [f"Lines of these codes carry {what} in the practice bundles:", ""]
        body += [*host_bullets(ctx, lines), ""]
    if readers:
        if kind == "concepts":
            slots = ", ".join(f"`{s}`" for s in sorted({p.field for p in readers}))
            lead = f"The registry's rules for these codes read the proposition's {slots}:"
        else:
            lead = "The registry's rules for these codes read it:"
        body += [lead, "", *host_bullets(ctx, {p.code for p in readers}, MAX_CELLS), ""]
    if kind == "data-items" and use.cites.get(name):
        body += ["It points to records of these types: " + _block_links("records", use.cites[name])]
        body.append("")
    slot = next((s for s, c in SLOT_CONCEPTS.items() if c == name), None)
    if not body and kind == "concepts" and slot:
        body = [f"It fills the proposition's `{slot}` slot.", ""]
    if not body:
        body = ["No registry path reads it directly.", ""]
        if ctx.published:
            body = [
                "No line, proposition or record in the practice bundles points to it, and "
                "no registry path reads it.",
                "",
            ]
    return [*out, *body]


def _in_practice(ctx: Context, kind: str, name: str) -> list[str]:
    out = ["## In practice", ""]
    if not ctx.published:
        return [*out, *NOT_PUBLISHED]
    entries = index_entries(ctx, kind, name)
    if not entries:
        return [*out, "No practice variant carries it yet.", ""]
    linker = Linker(ctx.nodes, REL)
    if kind == "data-items":
        out += [
            f"Every `{name}` data item in the practice bundles, one row per occurrence, linked to "
            "its line on the variant page.",
            "",
            "| Variant | Line |",
            "|---|---|",
        ]
        for e in entries:
            url = f"{REL}{PVS}/{e['slug']}.md#{e['lineAnchor']}"
            out.append(
                f"| [{md_cell(ctx.title(e['slug']))}]({url}) "
                f"| {code_link(ctx, linker, e['lineCode'], REL)} |"
            )
    else:
        noun = "record" if kind == "records" else "concept"
        out += [
            f"Every `{name}` {noun} in the practice bundles, linked to its block on the variant "
            "page.",
            "",
            "| Variant | Key |",
            "|---|---|",
        ]
        for e in entries:
            url = f"{REL}{PVS}/{e['slug']}.md#{record_anchor(e['key'])}"
            out.append(f"| [{md_cell(ctx.title(e['slug']))}]({url}) | `{e['key']}` |")
    return [*out, ""]


def what_it_is(ctx: Context, kind: str, name: str) -> str:
    """The sidecar's prose, else one generated sentence by kind."""
    sidecar = ctx.block_sidecars.get((kind, name))
    if sidecar and sidecar.strip():
        return sidecar.strip()
    if kind == "data-items":
        return f"A `DataItem` named `{name}`, carried in a leaf line's `hasEvidenceItems`."
    if kind == "concepts":
        if name == "MappableConcept":
            return "A concept in a bundle's `concepts` section that has no `conceptType`."
        return f"A concept of type `{name}` in a bundle's `concepts` section."
    if name == "Statement":
        return (
            "A record of type `Statement` in a bundle's `evidence` section. These records are "
            "other groups' classifications of a variant, cited as evidence."
        )
    if name[:1].islower():
        return f"A `DataItem` named `{name}`, kept as a record in a bundle's `evidence` section."
    return f"A record of type `{name}` in a bundle's `evidence` section."


def render_block(kind: str, name: str, ctx: Context, use: Usage | None = None) -> str:
    """The Markdown for `docs/explore/blocks/<kind>/<name>.md` (spec §4.2).

    `use` is `usage(ctx)`, passed in when many pages are rendered from one context.
    """
    if kind not in BLOCK_KINDS:
        raise ValueError(f"unknown building-block kind {kind!r}")
    use = use if use is not None else usage(ctx)
    out = [
        GENERATED_HEADER,
        "",
        f"# `{name}` — {NOUNS[kind]}",
        "",
        f"[Building blocks](../index.md) › {HEADINGS[kind]}",
        "",
        "## What it is",
        "",
        what_it_is(ctx, kind, name),
        "",
    ]
    out += _shape(ctx, kind, name)
    out += _used_by(ctx, use, kind, name)
    out += _in_practice(ctx, kind, name)
    return "\n".join(out).rstrip("\n") + "\n"


# --- the index ------------------------------------------------------------------------------

_MD_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
_SENTENCE_END = re.compile(r"(?<!\be\.g\.)(?<!\bi\.e\.)(?<=\.)\s+(?=[A-Z])")


def summary(ctx: Context, kind: str, name: str) -> str:
    """The first sentence of the block's sidecar, with links reduced to their text; `—` when
    there is no sidecar (the generated sentence only restates the name and kind)."""
    paragraphs = [p.strip() for p in ctx.block_sidecars.get((kind, name), "").split("\n\n")]
    text = next((p for p in paragraphs if p and not p.startswith("#")), "")
    if not text:
        return "—"
    text = _SENTENCE_END.split(" ".join(text.split()), maxsplit=1)[0]
    return _MD_LINK.sub(r"\1", text)


def render_blocks_index(ctx: Context, use: Usage | None = None) -> str:
    """The Markdown for `docs/explore/blocks/index.md`: one table per kind."""
    use = use if use is not None else usage(ctx)
    readers: dict[tuple[str, str], set[str]] = {}
    for p in registry_paths(ctx):
        readers.setdefault((p.kind, p.name), set()).add(p.code)
    out = [
        GENERATED_HEADER,
        "",
        "# Building blocks",
        "",
        "The structures a classification is built from. A data item sits on a leaf line; a record "
        "sits in a bundle's `evidence` section, and data items point to it; a concept sits in a "
        "bundle's `concepts` section, and the proposition and records point to it.",
        "",
        "*Codes* counts the code pages whose lines carry the block in the practice bundles or "
        "whose registry rules read it; a leaf and its cells count once"
        + ("; *Variants* counts the practice variants that carry it." if ctx.published else "."),
        "",
    ]
    for kind, names in block_names(ctx).items():
        out += [
            f"## {HEADINGS[kind]}",
            "",
            "| Name | What it is | Codes |" + (" Variants |" if ctx.published else ""),
            "|---|---|---|" + ("---|" if ctx.published else ""),
        ]
        for name in names:
            codes = use.line_codes.get((kind, name), set()) | readers.get((kind, name), set())
            hosts = {host_of(ctx, c) for c in codes}
            row = f"| [`{name}`]({kind}/{name}.md) | {md_cell(summary(ctx, kind, name))} "
            row += f"| {len(hosts)} |"
            if ctx.published:
                row += f" {len({slug for slug, _ in _occurrences(ctx, kind, name)})} |"
            out.append(row)
        out.append("")
    return "\n".join(out).rstrip("\n") + "\n"
