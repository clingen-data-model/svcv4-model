"""One variant bundle page, `examples/practice-variant-set/<slug>.md` (spec §6.2, §6.3).

The page shows the bundle as it is: the Statement, each evidence line under its code-path anchor,
then the variants, concepts and evidence records, each with the lines that point to it. Prose comes
from the bundle's `notes.md`; every notes section appears once, with its own heading id.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterator
from dataclasses import dataclass

from svcv4_model.explorer.build import GENERATED_HEADER, Context
from svcv4_model.explorer.bundles import LineRef, NoteSection, bundle_parents, notes_sections
from svcv4_model.explorer.links import Linker, record_anchor
from svcv4_model.explorer.pages.code_facts import REL, code_link, md_cell
from svcv4_model.explorer.render import Counter, window

SITE_REL = "../../../"  # served at examples/practice-variant-set/<slug>/, up to the site root
SECTIONS = (("variants", "Variants"), ("concepts", "Concepts"), ("evidence", "Evidence records"))
_PTR_RE = re.compile(r"^#/(variants|concepts|evidence)/([^/]+)(?:/.*)?$", re.S)


def note_id(code: str) -> str:
    """The `notes.md` heading id of the note for a code's line, e.g. `l-HOD`."""
    return f"l-{code}"


def score_text(score: float | None) -> str:
    """`+1.0`, `-2.5`, `0.0`, or `—` when the line has no score."""
    return "—" if score is None else f"{score:+.1f}".replace("+0.0", "0.0").replace("-0.0", "0.0")


class Notes:
    """The bundle's `notes.md` sections, each handed out once; `rest()` gives those not placed."""

    def __init__(self, sections: list[NoteSection]) -> None:
        self._sections = sections
        self._taken: set[int] = set()

    def intro(self) -> NoteSection | None:
        """The text under the `#` title heading."""
        if self._sections and self._sections[0].level == 1 and 0 not in self._taken:
            self._taken.add(0)
            return self._sections[0]
        return None

    def take(self, wanted: Callable[[str], bool]) -> list[NoteSection]:
        """The sections not yet placed whose id passes `wanted`, in document order."""
        out = []
        for i, sec in enumerate(self._sections):
            if i not in self._taken and sec.id is not None and wanted(sec.id):
                self._taken.add(i)
                out.append(sec)
        return out

    def take_id(self, nid: str) -> NoteSection | None:
        found = self.take(lambda x: x == nid)
        return found[0] if found else None

    def rest(self) -> list[NoteSection]:
        """The sections not placed elsewhere, in document order; marks them placed."""
        out = [s for i, s in enumerate(self._sections) if i not in self._taken]
        self._taken.update(range(len(self._sections)))
        return out


def notes_of(ctx: Context, slug: str) -> Notes:
    """The bundle's `notes.md` sections; none when there is no notes file."""
    path = ctx.bundles_root / slug / "notes.md" if ctx.bundles_root else None
    return Notes(notes_sections(path) if path and path.is_file() else [])


def _placed(sec: NoteSection | None) -> list[str]:
    """A note placed under a block: an anchor with the note's own id, then its body."""
    if sec is None:
        return []
    out = [f'<span id="{sec.id}"></span>', ""] if sec.id else []
    return [*out, sec.body, ""] if sec.body else out


def _heading(sec: NoteSection, level: int) -> list[str]:
    anchor = f" {{#{sec.id}}}" if sec.id else ""
    return [f"{'#' * level} {sec.heading}{anchor}", "", *([sec.body, ""] if sec.body else [])]


def _unescape(key: str) -> str:
    return key.replace("~1", "/").replace("~0", "~")


def pointers(obj: object) -> Iterator[tuple[str, str]]:
    """Every `(section, key)` a `#/variants|concepts|evidence/<key>` string in `obj` points to."""
    if isinstance(obj, str):
        if m := _PTR_RE.match(obj):
            yield m.group(1), _unescape(m.group(2))
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from pointers(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from pointers(v)


def _children_key(line: dict) -> str:
    return "hasEvidenceLines" if "hasEvidenceLines" in line else "hasEvidenceItems"


def stub_children(line: dict) -> dict:
    """The line with each child line replaced by a short note; its data items stay."""
    key = _children_key(line)
    if key not in line:
        return line
    kids = [
        f"… {i.get('specifiedBy', {}).get('name', '?')} line, below …"
        if i.get("type") == "EvidenceLine"
        else i
        for i in line[key]
    ]
    return {k: (kids if k == key else v) for k, v in line.items()}


@dataclass(frozen=True)
class Facts:
    """What the header and the catalog say about a bundle, from its Statement."""

    statement_id: str
    gene: str
    condition: str
    moi: str
    transcript: str
    variant: str
    classification: str
    score: float | None


def _named(bundle: dict, ref: object) -> tuple[str, str | None]:
    """A display name for a proposition value, and the record anchor it points to (if any)."""
    if isinstance(ref, str) and (m := _PTR_RE.match(ref)):
        key = _unescape(m.group(2))
        rec = bundle.get(m.group(1), {}).get(key, {})
        return str(rec.get("name") or key), record_anchor(key)
    if isinstance(ref, dict):
        return str(ref.get("name") or ref.get("id") or "—"), None
    return ("—", None) if ref is None else (str(ref), None)


def _cell(bundle: dict, ref: object) -> str:
    name, anchor = _named(bundle, ref)
    return f"[{md_cell(name)}](#{anchor})" if anchor else md_cell(name)


def _proposition(statement: dict) -> dict:
    return statement.get("proposition") or {}


def _first(prop: dict, *keys: str) -> object:
    """The value of the first key the proposition has (VA-Spec names first, older names after)."""
    return next((prop[k] for k in keys if k in prop), None)


def facts(ctx: Context, slug: str) -> Facts:
    bundle = ctx.bundles[slug]
    sid, st = next(iter(bundle["classification"].items()))
    prop = _proposition(st)

    def name(*keys: str) -> str:
        return _named(bundle, _first(prop, *keys))[0]

    return Facts(
        statement_id=sid,
        gene=name("geneContextQualifier"),
        condition=name("objectCondition", "object"),
        moi=name("modeOfInheritanceQualifier"),
        transcript=name("transcriptQualifier"),
        variant=name("subjectVariant", "subject"),
        classification=(st.get("classification") or {}).get("name", "—"),
        score=st.get("score"),
    )


def _header(ctx: Context, slug: str, notes: Notes) -> list[str]:
    bundle = ctx.bundles[slug]
    st = next(iter(bundle["classification"].values()))
    prop = _proposition(st)
    f = facts(ctx, slug)

    def cell(*keys: str) -> str:
        return _cell(bundle, _first(prop, *keys))

    intro = notes.intro()
    anchor = f" {{#{intro.id}}}" if intro and intro.id else ""
    out = [GENERATED_HEADER, "", f"# {ctx.title(slug)}{anchor}", ""]
    if intro and intro.body:
        out += [intro.body, ""]
    out += [
        "| Gene | Condition | MOI | Transcript | Variant | Classification | Score |",
        "|---|---|---|---|---|---|---|",
        f"| {cell('geneContextQualifier')} | {cell('objectCondition', 'object')} "
        f"| {cell('modeOfInheritanceQualifier')} | {cell('transcriptQualifier')} "
        f"| {cell('subjectVariant', 'subject')} | {md_cell(f.classification)} "
        f"| {score_text(f.score)} |",
        "",
        f"Statement `{f.statement_id}` · bundle format `{bundle.get('bundleFormat', '—')}` · "
        f"[Download `bundle.json`]({slug}.bundle.json)",
        "",
    ]
    return out


def _depths(lines: list[LineRef]) -> dict[str, int]:
    depth: dict[str, int] = {}
    for r in lines:
        depth[r.anchor] = depth[r.parent_anchor] + 1 if r.parent_anchor else 0
    return depth


def _status(r: LineRef) -> str:
    return "" if r.status == "scored" else f" · **{r.status}**"


def _glance(ctx: Context, linker: Linker, lines: list[LineRef]) -> list[str]:
    depth = _depths(lines)
    out = [
        "## At a glance",
        "",
        "Every line in this bundle, nested as in the bundle. The code links to its code page; "
        "the arrow goes to the line's block below.",
        "",
    ]
    for r in lines:
        out.append(
            f"{'    ' * depth[r.anchor]}- {code_link(ctx, linker, r.code)} {score_text(r.score)}"
            f"{_status(r)} [↓](#{r.anchor})"
        )
    return [*out, ""]


def _badge(ctx: Context, linker: Linker, r: LineRef, parent_code: str | None) -> str:
    parts = [code_link(ctx, linker, r.code), f"`{r.id}`", score_text(r.score)]
    if r.status != "scored":
        parts.append(f"**{r.status}**")
    if r.parent_anchor:
        parts.append(f"in [`{parent_code}`](#{r.parent_anchor})")
    parts.append(f"<small>pointer `{r.pointer}`</small>")
    return " · ".join(parts)


def _statement(
    ctx: Context, linker: Linker, counter: Counter, root: LineRef, notes: Notes
) -> list[str]:
    out = [f"## Statement {{#{root.anchor}}}", ""]
    out += _placed(notes.take_id(note_id(root.code)))
    out += [
        _badge(ctx, linker, root, None),
        "",
        window(stub_children(root.line), linker, root.code, counter),
        "",
    ]
    return out


def _family_label(ctx: Context, r: LineRef) -> str:
    if ctx.nodes.in_registry(r.code):
        return ctx.nodes.node(r.code).get("label") or ""
    return r.line.get("specifiedBy", {}).get("description") or ""


def _lines(
    ctx: Context,
    linker: Linker,
    counter: Counter,
    root: LineRef,
    lines: list[LineRef],
    notes: Notes,
) -> list[str]:
    """Every line but the root. A second-tier family (a child of `HOD` or `PFD`) gets a `###`
    heading above its line; every line keeps its `####` heading and anchor."""
    tops = {r.anchor for r in lines if r.parent_anchor == root.anchor}
    out = ["## Evidence lines", ""]
    for r in lines:
        if r.parent_anchor in tops:
            label = _family_label(ctx, r)
            out += [f"### `{r.code}`" + (f" — {label}" if label else ""), ""]
        out += [
            f"#### `{r.code}` {{#{r.anchor}}}",
            "",
            _badge(ctx, linker, r, r.parent_code),
            "",
        ]
        out += _placed(notes.take_id(note_id(r.code)))  # once: under the code's first line
        out += [window(stub_children(r.line), linker, r.code, counter), ""]
    return out


def _used_at(
    statement: dict, lines: list[LineRef], bundle: dict
) -> tuple[dict[tuple[str, str], list[LineRef]], dict[tuple[str, str], list[str]]]:
    """Per record: the lines whose data items (or the Statement) point to it, in line order;
    and the records that point to it, in bundle order."""
    by_line: dict[tuple[str, str], list[LineRef]] = {}
    for r in lines:
        if r.parent_anchor is None:
            source: object = {k: v for k, v in statement.items() if k != "hasEvidenceLines"}
        else:
            source = list(r.data_items)
        for target in pointers(source):
            refs = by_line.setdefault(target, [])
            if r not in refs:
                refs.append(r)
    by_record: dict[tuple[str, str], list[str]] = {}
    for sec, _ in SECTIONS:
        for key, rec in bundle.get(sec, {}).items():
            for target in pointers(rec):
                keys = by_record.setdefault(target, [])
                if target != (sec, key) and key not in keys:
                    keys.append(key)
    return by_line, by_record


def _kind_link(sec: str, rec: dict) -> str:
    if sec == "evidence":
        rtype = rec["name"] if rec.get("type") == "DataItem" else rec.get("type", "")
        return f"[`{rtype}`]({REL}explore/blocks/records/{rtype}.md)" if rtype else ""
    if sec == "concepts":
        ctype = rec.get("conceptType", "MappableConcept")
        return f"[`{ctype}`]({REL}explore/blocks/concepts/{ctype}.md)"
    return f"`{rec['type']}`" if rec.get("type") else ""


def _records(
    linker: Linker,
    counter: Counter,
    bundle: dict,
    statement: dict,
    lines: list[LineRef],
    section_notes: dict[str, NoteSection | None],
) -> list[str]:
    by_line, by_record = _used_at(statement, lines, bundle)
    out: list[str] = []
    for sec, heading in SECTIONS:
        records = bundle.get(sec, {})
        if not records:
            continue
        out += [f"## {heading}", ""]
        out += _placed(section_notes.get(sec))
        for key, rec in records.items():
            used = by_line.get((sec, key), [])
            cited = by_record.get((sec, key), [])
            kind = _kind_link(sec, rec)
            parts = [kind] if kind else []
            parts.append(
                "used at: " + (", ".join(f"[`{r.code}`](#{r.anchor})" for r in used) or "no line")
            )
            if cited:
                parts.append(
                    "referenced by: " + ", ".join(f"[`{k}`](#{record_anchor(k)})" for k in cited)
                )
            out += [
                f"### `{key}` {{#{record_anchor(key)}}}",
                "",
                " · ".join(parts),
                "",
                window(rec, linker, f"#/{sec}/{key}", counter),
                "",
            ]
    return out


def _other_notes(sections: list[NoteSection]) -> list[str]:
    """Notes sections placed nowhere else, under their own headings, one level below Notes."""
    if not sections:
        return []
    out = ["## Notes", ""]
    for sec in sections:
        out += _heading(sec, min(max(sec.level + 1, 3), 6))
    return out


def check_record_anchors(slug: str, bundle: dict) -> None:
    """Refuse a bundle in which two record keys give the same page anchor."""
    seen: dict[str, str] = {}
    for sec, _ in SECTIONS:
        for key in bundle.get(sec, {}):
            anchor = record_anchor(key)
            if anchor in seen:
                raise ValueError(
                    f"{slug}: record keys {seen[anchor]!r} and {key!r} give the same anchor "
                    f"{anchor!r}"
                )
            seen[anchor] = key


def render_variant_page(slug: str, ctx: Context) -> str:
    """The Markdown for `docs/examples/practice-variant-set/<slug>.md` (spec §6.2)."""
    bundle = ctx.bundles[slug]
    check_record_anchors(slug, bundle)
    statement = next(iter(bundle["classification"].values()))
    lines = [r for r in ctx.lines if r.slug == slug]
    linker = Linker(ctx.nodes, SITE_REL, bundle_parents(ctx.lines, slug), bundle=bundle)
    counter = Counter()
    notes = notes_of(ctx, slug)
    # claim the notes with a fixed place first, so none of them also lands under Notes
    section_notes = {
        sec: notes.take_id(f"s-the-{sec}-section") for sec, _ in SECTIONS if bundle.get(sec)
    }
    closing = notes.take(lambda x: x.startswith("s-changes"))
    closing += notes.take(lambda x: x == "s-open-questions")
    out = _header(ctx, slug, notes)
    out += _glance(ctx, linker, lines)
    out += _statement(ctx, linker, counter, lines[0], notes)
    out += _lines(ctx, linker, counter, lines[0], lines[1:], notes)
    out += _records(linker, counter, bundle, statement, lines, section_notes)
    out += _other_notes(notes.rest())
    for sec in closing:
        out += _heading(sec, 2)
    return "\n".join(out).rstrip("\n") + "\n"
