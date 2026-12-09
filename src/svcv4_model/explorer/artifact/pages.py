"""Write the practice-variant artifact pages from the repo.

One page per variant, `<slug>.html`, and a register, `index.html`. A variant page follows the
hand-built artifact's layout: the `notes.md` sections in order, as headings and prose, with the
bundle's JSON windows placed in them:

- `s-the-bundle`: a skeleton window of the bundle's sections, after the prose;
- `l-SVCV4`: the Statement, before the prose; `l-<CODE>`: the line for that code, after it.
  The Statement and each of its lines (HOD, PFD) show their child lines as placeholders; each
  family line below them (POP, CLN, NUL, ...) is shown whole;
- `s-the-variants-section`, `s-the-concepts-section`, `s-the-evidence-section`: one window per
  record under a heading with its key; in the evidence section each record's prose sits
  between its heading and its window (`prose.split_record_prose`).

A window with no section to go in gets a heading of its own (class ``auto``), which
`recover.notes` leaves out, so the round trip still gives `notes.md` back unchanged.

Each window has a Compact pane, the doc site's two-tier view (`render_compact`), and a JSON
pane, the doc site's JSON text with the artifact's placeholders. Record pointers link to the
record's heading on the page; method codes link to their code page on the live doc site.
"""

from __future__ import annotations

import html
import json
import re
from collections.abc import Iterator
from dataclasses import dataclass, field
from decimal import Decimal
from pathlib import Path

from svcv4_model.explorer.artifact import prose, template
from svcv4_model.explorer.build import Context
from svcv4_model.explorer.bundles import NoteSection, bundle_parents, load_bundles, notes_sections
from svcv4_model.explorer.links import Linker, record_anchor
from svcv4_model.explorer.pages.variant_page import stub_children
from svcv4_model.explorer.render import _json_str
from svcv4_model.explorer.render_compact import compact_html
from svcv4_model.explorer.tree import load_nodes

#: The live doc site; code links on the pages are absolute links into it.
SITE_URL = "http://dataexchange.clinicalgenome.org/svcv4-model/"
#: The Practice Variant Set spreadsheet.
SHEET_URL = (
    "https://docs.google.com/spreadsheets/d/1cxgrH3EZKFLBkUvCRbYdm7evP_vSXApB9_UWgeDT6SI/edit"
)
RECORD_SECTIONS = ("variants", "concepts", "evidence")
#: A ``ga4gh:`` digest id is shown cut to this many characters, with the full id as a tooltip.
CUT_AT = 19


# ── JSON pane ──────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class Placeholder:
    """A window's stand-in for an object shown in another window: ``/* POP line, below */``."""

    label: str
    href: str


def json_text(o: object, linker: Linker, depth: int = 0) -> str:
    """`render._json_text` (the doc site's JSON tab), with each key in a ``jk`` span and each
    placeholder as a ``jc`` link to the window that shows the object."""
    pad, inner = "  " * depth, "  " * (depth + 1)
    if isinstance(o, Placeholder):
        return f'<a class="jc" href="{html.escape(o.href)}">/* {html.escape(o.label)} */</a>'
    if isinstance(o, dict) and o:
        rows = [
            f'{inner}<span class="jk">{_esc(json.dumps(k, ensure_ascii=False))}</span>: '
            f"{json_text(v, linker, depth + 1)}"
            for k, v in o.items()
        ]
        return "{\n" + ",\n".join(rows) + f"\n{pad}}}"
    if isinstance(o, list) and o:
        rows = [f"{inner}{json_text(v, linker, depth + 1)}" for v in o]
        return "[\n" + ",\n".join(rows) + f"\n{pad}]"
    if isinstance(o, str):
        return _json_str(o, linker)
    return _esc(json.dumps(o, ensure_ascii=False))


def _esc(text: str) -> str:
    return html.escape(text, quote=False)


_EXTERNAL = re.compile(r'<a href="(https?://[^"]*)"')


def external_in_new_tab(fragment: str) -> str:
    """Links that leave the artifact open in a new tab."""
    return _EXTERNAL.sub(r'<a href="\1" target="_blank" rel="noopener"', fragment)


# ── windows ────────────────────────────────────────────────────────────────


def _sanitize(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]", "-", s)


def _escape(key: str) -> str:
    return key.replace("~", "~0").replace("/", "~1")


@dataclass
class Window:
    """One JSON window: the section it goes in, its id and label, and what each pane shows."""

    slot: str
    wid: str
    where: str
    json_obj: object
    compact_obj: object


def window_html(w: Window, linker: Linker) -> str:
    compact = compact_html(w.compact_obj, linker)
    head = '<div class="compact">'
    if not compact.startswith(head):
        raise ValueError(f"unexpected Compact markup for {w.wid}")
    compact = '<div class="pane compact">' + compact[len(head) :]
    where = html.escape(w.where)
    return (
        f'<section class="win" id="{w.wid}" data-view="compact">\n'
        f'<div class="bar"><code class="where">{where}</code>\n'
        f'<div class="seg" role="group" aria-label="View of {where}">\n'
        '<button type="button" data-v="compact" aria-pressed="true">Compact</button>'
        '<button type="button" data-v="json" aria-pressed="false">JSON</button>\n'
        "</div></div>\n"
        f"{external_in_new_tab(compact)}\n"
        f'<pre class="pane json" hidden><code>'
        f"{external_in_new_tab(json_text(w.json_obj, linker))}</code></pre>\n"
        "</section>"
    )


def _children_key(line: dict) -> str:
    return "hasEvidenceLines" if "hasEvidenceLines" in line else "hasEvidenceItems"


def _code(line: dict) -> str:
    return line["specifiedBy"]["name"]


def _with_placeholders(line: dict) -> dict:
    """The line with each child line replaced by a placeholder; its data items stay."""
    key = _children_key(line)
    if key not in line:
        return line
    kids = [
        Placeholder(f"{_code(i)} line, below", f"#l-{_code(i)}")
        if isinstance(i, dict) and i.get("type") == "EvidenceLine"
        else i
        for i in line[key]
    ]
    return {k: (kids if k == key else v) for k, v in line.items()}


def _record_label(sec: str, rec: dict) -> str:
    t = rec.get("type", "")
    if t == "DataItem" and rec.get("name"):
        return f"{t}: {rec['name']}"
    if rec.get("conceptType"):
        return f"{t}: {rec['conceptType']}"
    return t


@dataclass
class LineSlot:
    """A section that holds line windows: its id, the line's depth (0 for the Statement) and
    code."""

    id: str
    depth: int
    code: str


def line_windows(bundle: dict) -> tuple[list[Window], list[LineSlot]]:
    """The Statement, each of its lines with placeholders, and each line below them whole."""
    sid, statement = next(iter(bundle["classification"].items()))
    root_ptr = f"#/classification/{_escape(sid)}"
    root_code = _code(statement)
    wins = [
        Window(
            f"l-{root_code}",
            "w-" + _sanitize(root_ptr[2:]),
            root_ptr,
            _with_placeholders(statement),
            stub_children(statement),
        )
    ]
    slots = [LineSlot(f"l-{root_code}", 0, root_code)]
    key = _children_key(statement)
    for i, top in enumerate(statement.get(key, [])):
        if not (isinstance(top, dict) and top.get("type") == "EvidenceLine"):
            continue
        ptr = f"{root_ptr}/{key}/{i}"
        wins.append(
            Window(
                f"l-{_code(top)}",
                "w-" + _sanitize(ptr[2:]),
                ptr,
                _with_placeholders(top),
                stub_children(top),
            )
        )
        slots.append(LineSlot(f"l-{_code(top)}", 1, _code(top)))
        kkey = _children_key(top)
        for j, fam in enumerate(top.get(kkey, [])):
            if not (isinstance(fam, dict) and fam.get("type") == "EvidenceLine"):
                continue
            fptr = f"{ptr}/{kkey}/{j}"
            wins.append(Window(f"l-{_code(fam)}", "w-" + _sanitize(fptr[2:]), fptr, fam, fam))
            slots.append(LineSlot(f"l-{_code(fam)}", 2, _code(fam)))
    return wins, slots


def skeleton_window(bundle: dict) -> Window:
    """The bundle's sections, each record a placeholder (JSON) or a pointer (Compact)."""
    sid = next(iter(bundle["classification"]))
    root_code = _code(bundle["classification"][sid])
    js: dict = {"bundleFormat": bundle["bundleFormat"]}
    cp: dict = {"bundleFormat": bundle["bundleFormat"]}
    for sec in RECORD_SECTIONS:
        js[sec] = {
            k: Placeholder(f"{_record_label(sec, r)}, below", f"#{record_anchor(k)}")
            for k, r in bundle[sec].items()
        }
        cp[sec] = {k: f"#/{sec}/{_escape(k)}" for k in bundle[sec]}
    js["classification"] = {sid: Placeholder("the Statement, below", f"#l-{root_code}")}
    cp["classification"] = {sid: f"… {root_code} line, below …"}
    return Window("s-the-bundle", "w-bundle", "the bundle", js, cp)


def record_window(sec: str, key: str, rec: dict) -> Window:
    ptr = f"#/{sec}/{_escape(key)}"
    return Window(f"s-the-{sec}-section", "w-" + _sanitize(ptr[2:]), ptr, rec, rec)


# ── page plan ──────────────────────────────────────────────────────────────


def cut(key: str) -> str:
    """A record key for a heading or the rail: a ``ga4gh:`` digest id cut short."""
    esc = html.escape(key)
    if key.startswith("ga4gh:") and len(key) > CUT_AT + 1:
        return f'<span class="cut" title="{esc}">{html.escape(key[:CUT_AT])}…</span>'
    return esc


@dataclass
class Heading:
    level: int
    id: str | None
    html: str
    title: str
    cls: str | None = None


@dataclass
class Plan:
    """A page as a list of headings, prose groups (by index) and windows."""

    items: list[object] = field(default_factory=list)
    groups: list[list[dict]] = field(default_factory=list)

    def prose(self, blocks: list[dict]) -> None:
        if blocks:
            self.items.append(len(self.groups))
            self.groups.append(blocks)


AUTO_TITLES = {
    "s-the-bundle": "The bundle",
    "s-the-variants-section": "The variants section",
    "s-the-concepts-section": "The concepts section",
    "s-the-evidence-section": "The evidence section",
}


def _slot_order(slots: list[LineSlot]) -> list[str]:
    """The canonical order of the sections, for placing a window's section that notes.md lacks."""
    return [
        "s-the-bundle",
        "s-the-tree-at-a-glance",
        *[s.id for s in slots],
        *[f"s-the-{sec}-section" for sec in RECORD_SECTIONS],
        "s-changes-from-the-older-fixture",
        "s-open-questions",
    ]


def _rank(sid: str | None, order: list[str]) -> int | None:
    if sid is None:
        return None
    if sid.startswith("s-changes"):
        sid = "s-changes-from-the-older-fixture"
    return order.index(sid) if sid in order else None


def plan_page(ctx: Context, slug: str, sections: list[NoteSection], blocks: list[list[dict]]):
    bundle = ctx.bundles[slug]
    lwins, slots = line_windows(bundle)
    by_slot: dict[str, list[Window]] = {}
    for w in [skeleton_window(bundle), *lwins]:
        by_slot.setdefault(w.slot, []).append(w)
    depth = {s.id: s.depth for s in slots}
    code = {s.id: s.code for s in slots}
    order = _slot_order(slots)
    present = {s.id for s in sections if s.id}
    window_slots = [
        sid
        for sid in order
        if sid in by_slot or (sid.startswith("s-the-") and _records_of(bundle, sid))
    ]
    missing = [sid for sid in window_slots if sid not in present]
    plan = Plan()

    def auto(sid: str) -> None:
        if sid in depth:
            c = code[sid]
            if depth[sid] == 0:
                title = "The classification section: the Statement"
            else:
                desc = ctx.nodes.short_description(c) if ctx.nodes.in_registry(c) else ""
                title = f"{c}: {desc.rstrip('.')}" if desc else c
            level = 2 if depth[sid] < 2 else 3
        else:
            title, level = AUTO_TITLES[sid], 2
        plan.items.append(Heading(level, sid, html.escape(title), title, "auto"))
        emit_body(sid, [])

    def emit_body(sid: str | None, body: list[dict]) -> None:
        recs = _records_of(bundle, sid) if sid else None
        if sid == "s-the-bundle" or (sid in depth and depth[sid] > 0):
            plan.prose(body)
            plan.items += by_slot.get(sid, [])
        elif sid in depth:  # the Statement: its window, then the prose
            plan.items += by_slot.get(sid, [])
            plan.prose(body)
        elif recs is not None:
            sec, records = recs
            intro, per, trailing = prose.split_record_prose(
                body, len(records), per_record=sec == "evidence"
            )
            plan.prose(intro)
            for (key, rec), own in zip(records.items(), per, strict=True):
                plan.items.append(
                    Heading(3, record_anchor(key), cut(key), key, "rid"),
                )
                plan.prose(own)
                plan.items.append(record_window(sec, key, rec))
            plan.prose(trailing)
        else:
            plan.prose(body)

    done: set[str] = set()
    for sec, body in zip(sections, blocks, strict=True):
        r = _rank(sec.id, order)
        if r is not None:
            for sid in missing:
                if sid not in done and order.index(sid) < r:
                    auto(sid)
                    done.add(sid)
        plan.items.append(Heading(sec.level, sec.id, html.escape(sec.heading), sec.heading))
        emit_body(sec.id, body)
    for sid in missing:
        if sid not in done:
            auto(sid)
    return plan


def _records_of(bundle: dict, sid: str) -> tuple[str, dict] | None:
    m = re.fullmatch(r"s-the-(variants|concepts|evidence)-section", sid)
    if not m or not bundle.get(m.group(1)):
        return None
    return m.group(1), bundle[m.group(1)]


# ── variant page ───────────────────────────────────────────────────────────


def _heading_html(h: Heading) -> str:
    attrs = (f' id="{h.id}"' if h.id else "") + (f' class="{h.cls}"' if h.cls else "")
    return f"<h{h.level}{attrs}>{h.html}</h{h.level}>"


def _rail(headings: list[Heading]) -> str:
    items = []
    for h in headings:
        if h.level not in (2, 3) or not h.id:
            continue
        items.append(
            f'<li class="n{h.level}"><a href="#{h.id}" title="{html.escape(h.title)}">'
            f"{h.html}</a></li>"
        )
    return (
        '<nav class="rail" aria-label="Contents"><p class="label">Contents</p><ul>'
        + "".join(items)
        + "</ul></nav>"
    )


def _statement_key(bundle: dict) -> str:
    sid = next(iter(bundle["classification"]))
    return sid.split(":", 1)[1] if ":" in sid else sid


def render_variant(ctx: Context, slug: str) -> str:
    """The HTML of `<slug>.html`."""
    bundle = ctx.bundles[slug]
    path = ctx.bundles_root / slug / "notes.md" if ctx.bundles_root else None
    if path is None or not path.is_file():
        raise ValueError(f"{slug}: no notes.md")
    sections = notes_sections(path)
    if not sections or sections[0].level != 1:
        raise ValueError(f"{slug}: notes.md does not start with a # heading")
    title = sections[0].heading
    blocks, envelope = prose.parse_bodies([s.body for s in sections])
    plan = plan_page(ctx, slug, sections, blocks)
    rendered = prose.render_groups(plan.groups, envelope)
    linker = Linker(ctx.nodes, SITE_URL, bundle_parents(ctx.lines, slug), bundle=bundle)
    body: list[str] = []
    for item in plan.items:
        if isinstance(item, Heading):
            body.append(_heading_html(item))
        elif isinstance(item, Window):
            body.append(window_html(item, linker))
        else:
            body.append(external_in_new_tab(rendered[item]))
    placed = [i.wid for i in plan.items if isinstance(i, Window)]
    if len(placed) != len(set(placed)):
        raise ValueError(f"{slug}: a window is placed twice")
    t = html.escape(title)
    return (
        template.VARIANT_HEAD.replace("{title}", t)
        + template.VARIANT_CSS
        + '\n<div class="layout">\n'
        + _rail([i for i in plan.items if isinstance(i, Heading)])
        + "\n<main>\n"
        + template.VARIANT_HEADER.replace("{title}", t)
        + "\n".join(body)
        + "\n</main>\n</div>\n\n"
        + template.VARIANT_SCRIPT.replace("{key}", html.escape(_statement_key(bundle)))
    )


# ── index ──────────────────────────────────────────────────────────────────

_MOI = {"autosomal dominant": "AD", "autosomal recessive": "AR", "x-linked": "XL"}


@dataclass(frozen=True)
class Entry:
    """One register row. Gene, variant, MDE and MOI are as the PVS tab gives them (`source.md`);
    the result and breakdown come from the bundle; the source line, PVS id and the count of
    open questions from `notes.md`."""

    slug: str
    tab: str
    tab_url: str
    pvs_id: str
    gene: str
    variant: str
    mde: str
    mondo: str
    moi: str
    cls_name: str
    cls_code: str
    score: float
    hod: float | None
    pfd: float | None
    family: str | None
    source: str
    open_questions: int


def _source_field(text: str, name: str) -> str:
    m = re.search(rf"^- (?:\*\*)?{name}:(?:\*\*)?\s*[*`]*([^\s*`]+)", text, re.M)
    if not m:
        raise ValueError(f"source.md: no {name}")
    return m.group(1)


def source_facts(text: str) -> dict[str, str]:
    """The tab link and the register columns from a `source.md` transcription."""
    tab = re.search(r"^- Source tab: \[[^\]]*\]\((https://[^)]+)\)", text, re.M)
    dis = re.search(r"^## Disease Data\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not tab or not dis:
        raise ValueError("source.md: no Source tab link or Disease Data section")
    bullets = re.findall(r"^- (.*)$", dis.group(1), re.M)
    mondo = next((m.group(0) for b in bullets if (m := re.search(r"MONDO:\d+", b))), "")
    moi = next((b[4:].strip() for b in bullets if b.startswith("MOI:")), "")
    key = moi.lower().removesuffix(" inheritance")
    return {
        "tab_url": tab.group(1),
        "gene": _source_field(text, "Gene"),
        "variant": _source_field(text, "Variant"),
        "mde": bullets[0].strip() if bullets else "",
        "mondo": mondo,
        "moi": _MOI.get(key, moi),
    }


def _header_row(sections: list[NoteSection]) -> dict[str, str]:
    """The `notes.md` title table (Variant | MDE | Source | PVS id) as a dict."""
    rows = [r for r in sections[0].body.splitlines() if r.startswith("|")]
    if len(rows) < 3:
        raise ValueError("notes.md: no title table")

    def cells(row: str) -> list[str]:
        return [c.strip().replace("\\", "") for c in row.strip().strip("|").split(" | ")]

    return dict(zip(cells(rows[0]), cells(rows[2]), strict=True))


def _count_open(sections: list[NoteSection]) -> int:
    sec = next((s for s in sections if s.id == "s-open-questions"), None)
    return len(re.findall(r"^- ", sec.body, re.M)) if sec else 0


def entry(ctx: Context, slug: str) -> Entry:
    root = ctx.bundles_root
    assert root is not None
    src = source_facts((root / slug / "source.md").read_text())
    sections = notes_sections(root / slug / "notes.md")
    head = _header_row(sections)
    st = next(iter(ctx.bundles[slug]["classification"].values()))
    tops = {_code(t): t for t in st.get("hasEvidenceLines", [])}
    pfd = tops.get("PFD", {})
    return Entry(
        slug=slug,
        tab=slug.split("-", 1)[0],
        tab_url=src["tab_url"],
        pvs_id=head.get("PVS id", ""),
        gene=src["gene"],
        variant=src["variant"],
        mde=src["mde"],
        mondo=src["mondo"],
        moi=src["moi"],
        cls_name=st["classification"]["name"],
        cls_code=st["classification"]["primaryCoding"]["code"],
        score=st["score"],
        hod=tops.get("HOD", {}).get("scoreOfEvidenceProvided"),
        pfd=pfd.get("scoreOfEvidenceProvided"),
        family=(pfd.get("evidenceOutcome") or {}).get("primaryCoding", {}).get("code"),
        source=head.get("Source", ""),
        open_questions=_count_open(sections),
    )


def signed(x: float | None) -> str:
    """`+0.5`, `-10.0`, `+0.0`, `+10.25`: the score as the bundle writes it, with its sign."""
    if x is None:
        return "—"
    s = json.dumps(0.0 if x == 0 else x)
    s = format(Decimal(s), "f") if "e" in s.lower() else s
    return s if s.startswith("-") else "+" + s


def _order(slug: str) -> tuple[int, int, str]:
    m = re.match(r"v(\d+)-", slug)
    return (0, int(m.group(1)), slug) if m else (1, 0, slug)


def _row(e: Entry) -> str:
    q = html.escape(f"{e.pvs_id} {e.gene} {e.variant} {e.mde} {e.mondo} {e.moi}".lower())
    via = f" via {e.family}" if e.family else ""
    n = e.open_questions
    oq = f"{n} open question" + ("" if n == 1 else "s")
    return (
        f'<tr data-built="1" data-q="{q}">'
        f'<td class="tab"><a href="{html.escape(e.tab_url)}" target="_blank" rel="noopener" '
        f'title="Open this entry\'s PVS tab (Google Sheets)">{html.escape(e.tab)}</a></td>'
        f'<td class="gene">{html.escape(e.gene)}</td>'
        f'<td class="var">{html.escape(e.variant)}</td>'
        f'<td>{html.escape(e.mde)} <span class="code">{html.escape(e.mondo)}</span></td>'
        f'<td class="moi">{html.escape(e.moi)}</td>'
        f'<td class="status"><a class="open" href="{e.slug}.html">'
        f'<span class="cls {e.cls_code.replace("_", "-")}">{html.escape(e.cls_name)}</span>'
        f'<span class="pts">{signed(e.score)}</span></a></td>'
        f'<td class="detail">HOD {signed(e.hod)} · PFD {signed(e.pfd)}{via}<br>'
        f'<span class="src">{html.escape(e.source)} · {oq}</span></td></tr>'
    )


def render_index(ctx: Context) -> str:
    """The HTML of `index.html`: the register of every practice variant."""
    slugs = sorted(ctx.bundles, key=_order)
    rows = "\n".join(_row(entry(ctx, s)) for s in slugs)
    n = str(len(slugs))
    return (
        template.INDEX_HEAD
        + template.INDEX_CSS
        + "\n<main>\n"
        + template.INDEX_INTRO.replace("{sheet}", SHEET_URL)
        + "\n"
        + template.INDEX_BAR.replace("{built}", n).replace("{total}", n)
        + "\n"
        + template.INDEX_TABLE_HEAD
        + rows
        + "\n"
        + template.INDEX_TABLE_FOOT
        + "\n"
        + template.INDEX_SCRIPT
    )


# ── entry points ───────────────────────────────────────────────────────────


def context(pvs_root: Path, docs_dir: Path) -> Context:
    """The explorer context over the bundles under `pvs_root`."""
    return Context.create(load_nodes(), load_bundles(pvs_root), docs_dir, bundles_root=pvs_root)


def pages(ctx: Context, index: bool = True) -> Iterator[tuple[str, str]]:
    """`(file name, HTML)` for every page: each variant, then `index.html`."""
    for slug in sorted(ctx.bundles):
        yield f"{slug}.html", render_variant(ctx, slug)
    if index:
        yield "index.html", render_index(ctx)
