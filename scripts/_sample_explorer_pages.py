"""Prototype: two sample explorer pages, for review before the real generator.

Writes ``docs/explore/codes/CLN_AFF.md`` (a code page) and
``docs/examples/practice-variant-set/v4-hnf4a.md`` (a variant bundle page) from
the recovered bundles and ``docs/_generated/explorer-tree.json``. Local embargo
branch only. Throwaway: the real generator (``export_explorer.py``) replaces it.
"""

from __future__ import annotations

import html
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PVS = ROOT / "examples" / "practice-variant-set"
DOCS = ROOT / "docs"
TREE = json.loads((DOCS / "_generated" / "explorer-tree.json").read_text())["tree"]

SAMPLE_CODE = "CLN_AFF"
SAMPLE_VARIANT = "v4-hnf4a"
BUILT_CODE_PAGES = {SAMPLE_CODE}

# --- registry tree -----------------------------------------------------------

NODES: dict[str, dict] = {}


def _index(node: dict, parent: str | None = None) -> None:
    NODES[node["code"]] = {**node, "parent": parent}
    for child in node.get("children", []):
        _index(child, node["code"])


_index(TREE)


def ancestors(code: str) -> list[str]:
    out = []
    while code:
        out.append(code)
        code = NODES[code]["parent"] if code in NODES else None
    return out[::-1]


def is_cell(code: str) -> bool:
    """A band, subtotal or cell beneath a leaf code (Q3): a row, not a page."""
    return code in NODES and NODES[code]["provisional"] and code.split("_")[0] in ("POP", "CLN", "LOC")


def page_code(code: str) -> str:
    """The code whose page holds this code: itself, or the leaf code above a cell."""
    while is_cell(code):
        code = NODES[code]["parent"]
    return code


# --- bundles and the line index ------------------------------------------------

BUNDLES = {p.parent.name: json.loads(p.read_text()) for p in sorted(PVS.glob("*/bundle.json"))}


def title_of(slug: str) -> str:
    first = (PVS / slug / "notes.md").read_text().splitlines()[0]
    return first.lstrip("# ").strip()


def statement_of(bundle: dict) -> dict:
    return next(iter(bundle["classification"].values()))


def status_of(line: dict) -> str:
    if "evidenceOutcome" in line:
        return line["evidenceOutcome"]["primaryCoding"]["code"]
    for ext in line.get("extensions", []):
        if ext["name"] == "svcv4Contributing" and ext["value"] is False:
            return "not contributing"
    return "scored"


def score_text(line: dict) -> str:
    s = line.get("scoreOfEvidenceProvided", line.get("score"))
    return "—" if s is None else f"{s:+.1f}".replace("+0.0", "0.0")


LINES: list[dict] = []  # one entry per evidence line, in every bundle


def _walk_lines(slug: str, line: dict, path: list[str], pointer: str, parent: dict | None) -> None:
    code = line["specifiedBy"]["name"]
    base = "line-" + ".".join(path + [code])
    taken = {e["anchor"] for e in LINES if e["slug"] == slug}
    anchor, n = base, 1
    while anchor in taken:
        n += 1
        anchor = f"{base}-{n}"
    items = line.get("hasEvidenceItems", line.get("hasEvidenceLines", []))
    entry = {
        "slug": slug, "code": code, "id": line["specifiedBy"]["id"], "anchor": anchor,
        "pointer": pointer, "parent": parent, "line": line, "status": status_of(line),
        "score": score_text(line),
        "children": sum(1 for i in items if isinstance(i, dict) and i.get("type") == "EvidenceLine"),
        "dataItems": [i for i in items if isinstance(i, dict) and i.get("type") == "DataItem"],
    }
    LINES.append(entry)
    key = "hasEvidenceLines" if "hasEvidenceLines" in line else "hasEvidenceItems"
    for i, item in enumerate(line.get(key, [])):
        if isinstance(item, dict) and item.get("type") == "EvidenceLine":
            _walk_lines(slug, item, path + [code], f"{pointer}/{key}/{i}", entry)


for _slug, _b in BUNDLES.items():
    _sid, _st = next(iter(_b["classification"].items()))
    _walk_lines(_slug, _st, [], f"#/classification/{_sid}", None)

BY_ID: dict[str, list[dict]] = defaultdict(list)
for _e in LINES:
    BY_ID[_e["code"]].append(_e)

DESCRIPTIONS: dict[str, str] = {}
for _e in LINES:
    DESCRIPTIONS.setdefault(_e["code"], _e["line"]["specifiedBy"].get("description", ""))

# --- links -----------------------------------------------------------------------


def variant_url(slug: str, from_dir: str) -> str:
    return f"{from_dir}examples/practice-variant-set/{slug}.md"


def code_link(code: str, rel: str) -> str:
    """Markdown link to where a code lives, or plain code if that page is not in the sample."""
    host = page_code(code)
    if host not in BUILT_CODE_PAGES:
        return f"`{code}`"
    frag = f"#{code}" if host != code else ""
    return f"[`{code}`]({rel}explore/codes/{host}.md{frag})"


def code_href(code: str, rel_url: str) -> str | None:
    host = page_code(code)
    if host not in BUILT_CODE_PAGES:
        return None
    frag = f"#{code}" if host != code else ""
    return f"{rel_url}explore/codes/{host}/{frag}"


# --- JSON and Compact rendering (HTML, so ids and pointers can be links) -----------

ID_RE = re.compile(r'"((?:svcv4|[a-z0-9-]+-svcv4):([A-Z0-9_]+):[0-9.]+)"')
PTR_RE = re.compile(r'"(#/(variants|concepts|evidence)/([^"/]+))(/[^"]*)?"')


def rid_anchor(key: str) -> str:
    return "r-" + re.sub(r"[^A-Za-z0-9._-]", "-", key)


def json_html(obj: object, rel_url: str) -> str:
    text = html.escape(json.dumps(obj, indent=2, ensure_ascii=False), quote=False)

    def id_sub(m: re.Match) -> str:
        href = code_href(m.group(2), rel_url)
        inner = f'"{m.group(1)}"'
        return f'<a href="{href}" title="method code page">{inner}</a>' if href else inner

    def ptr_sub(m: re.Match) -> str:
        return f'<a href="#{rid_anchor(m.group(3))}">"{m.group(1)}{m.group(4) or ""}"</a>'

    text = ID_RE.sub(id_sub, text)
    text = PTR_RE.sub(ptr_sub, text)
    return f'<div class="highlight"><pre><code class="language-json">{text}</code></pre></div>'


def _short(v: str) -> str:
    if v.startswith("ga4gh:") and len(v) > 22:
        return f'<span title="{html.escape(v)}">{html.escape(v[:v.rindex(".") + 11])}…</span>'
    return html.escape(v)


def _scalar(v: object, rel_url: str) -> str:
    if isinstance(v, str) and v.startswith("#/"):
        m = PTR_RE.match(f'"{v}"')
        if m:
            return f'<a href="#{rid_anchor(m.group(3))}">→ {_short(m.group(3))}</a>'
    if isinstance(v, str):
        m = ID_RE.fullmatch(f'"{v}"')
        if m and (href := code_href(m.group(2), rel_url)):
            return f'<a href="{href}">{html.escape(v)}</a>'
        return _short(v)
    return html.escape(json.dumps(v))


def compact_html(obj: object, rel_url: str, skip: set[str] = frozenset()) -> str:
    """`value (attribute), … – Type (type)`; nested objects indented."""

    def node(o: object) -> str:
        if isinstance(o, list):
            return "<ul>" + "".join(f"<li>{node(x)}</li>" for x in o) + "</ul>"
        if not isinstance(o, dict):
            return _scalar(o, rel_url)
        flat, nested = [], []
        for k, v in o.items():
            if k in ("type",) or k in skip:
                continue
            if isinstance(v, (dict, list)) and v and not (isinstance(v, list) and all(isinstance(x, str) for x in v)):
                nested.append((k, v))
            elif isinstance(v, list):
                flat.append(", ".join(_scalar(x, rel_url) for x in v) + f' <span class="k">({k})</span>')
            else:
                flat.append(f'{_scalar(v, rel_url)} <span class="k">({k})</span>')
        head = ", ".join(flat)
        if "type" in o:
            head += f' – <b>{html.escape(o["type"])}</b> <span class="k">(type)</span>'
        sub = "".join(f'<li><span class="k">{k}:</span>{node(v)}</li>' for k, v in nested)
        return head + (f"<ul>{sub}</ul>" if sub else "")

    return f'<div class="compact">{node(obj)}</div>'


_TABSET = [0]


def window(obj: object, rel_url: str, label: str, compact_skip: set[str] = frozenset()) -> str:
    """A Compact | JSON switch, using Material's tabbed markup (pure CSS)."""
    _TABSET[0] += 1
    n = _TABSET[0]
    return (
        f'<div class="tabbed-set tabbed-alternate win" data-tabs="{n}:2">'
        f'<input checked id="__tabbed_{n}_1" name="__tabbed_{n}" type="radio">'
        f'<input id="__tabbed_{n}_2" name="__tabbed_{n}" type="radio">'
        f'<div class="tabbed-labels"><label for="__tabbed_{n}_1">Compact</label>'
        f'<label for="__tabbed_{n}_2">JSON</label><span class="where">{html.escape(label)}</span></div>'
        f'<div class="tabbed-content"><div class="tabbed-block">{compact_html(obj, rel_url, compact_skip)}</div>'
        f'<div class="tabbed-block">{json_html(obj, rel_url)}</div></div></div>'
    )


# --- the code page -------------------------------------------------------------------

REGISTRY_PATHS = {  # Q7 (decided): registry inputs as paths into the bundle
    "CLN_AFF": [
        ("affectedCaseObservation.phenotypeSpecificity", "input", "pheno_specificity_for_mde", "SPECIFIC / CONSISTENT / INCONSISTENT"),
        ("affectedCaseObservation.testingExtent", "input", "— (carried by the cell code today)", "THOROUGH / LIMITED"),
        ("affectedCaseObservation.zygosity", "input", "—", "GENO heterozygous / homozygous / …"),
        ("classification.proposition.modeOfInheritanceQualifier", "gate", "moi", "selects the monoallelic or biallelic cells"),
        ("POP_FRQ line · scoreOfEvidenceProvided", "gate", "pop_frq_points", "the line is NA unless POP_FRQ allows it"),
    ],
}

WHAT_IT_MEANS = {
    "CLN_AFF": (
        "CLN_AFF records affected probands who carry the variant being classified (VBC). Each "
        "proband is one `CaseObservation` in the bundle's `evidence` section. On the line, an "
        "`affectedCaseObservation` data item records how that case was judged against the MDE: "
        "how specific the phenotype is, how thoroughly other causes were tested, and the VBC's "
        "zygosity.\n\n"
        "The judged cases are grouped into **cells**, one per combination that the SVCv4 rules "
        "score differently: monoallelic or biallelic (picked by the Proposition's MOI), "
        "phenotype specificity, testing extent, and for biallelic cases the second allele. Each "
        "cell is an evidence line of its own, and CLN_AFF combines the cells. The points for "
        "each cell are the specification's rule, not part of this model; see *Rules as "
        "documented*.\n\n"
        "A case that was looked at but not counted stays on the line, with a `notCountedReason`, "
        "so a reader can see that it was considered."
    ),
}


def code_page(code: str) -> str:
    node = NODES[code]
    rel = "../../"
    lines = BY_ID.get(code, [])
    variants = sorted({e["slug"] for e in lines})
    cells = [c for c in NODES if NODES[c]["parent"] and page_code(c) == code and c != code]
    out = [
        "---", "search:", "  boost: 2", "---", "",
        "<!-- SAMPLE generated by scripts/_sample_explorer_pages.py (local embargo branch) -->", "",
        f"# `{code}` — {node['label']}", "",
        f"**Method id:** `{node['id']}` &nbsp;·&nbsp; leaf code &nbsp;·&nbsp; pattern "
        f"`{node['methodType']}` &nbsp;·&nbsp; **{len(lines)} lines in {len(variants)} practice variants**",
        "",
        " › ".join(f"`{c}`" for c in ancestors(code)), "",
        "!!! example \"Sample page\"",
        "    A prototype of a generated code page (spec §3.2), built from the recovered practice-variant "
        "bundles. Other code pages are not built in this sample, so their codes are not links yet.", "",
        "## What it means", "", WHAT_IT_MEANS.get(code, DESCRIPTIONS.get(code, "")), "",
        "## Where it sits", "",
        f"- **Parent:** {code_link(node['parent'], rel)}",
        "- **Siblings:** " + ", ".join(code_link(c, rel) for c in NODES if NODES[c]["parent"] == node["parent"] and c != code),
        "", "## Line shape", "",
        f"A `{code}` line is an `EvidenceLine` whose `hasEvidenceItems` holds **cell lines**. Each cell "
        "line holds the `DataItem`s for the cases in that cell.", "",
        "```json",
        json.dumps({
            "type": "EvidenceLine",
            "specifiedBy": {"type": "Method", "id": node["id"], "name": code, "description": "…", "methodType": "…"},
            "directionOfEvidenceProvided": "supports | disputes | neutral",
            "scoreOfEvidenceProvided": "<number>",
            "hasEvidenceItems": [{
                "type": "EvidenceLine",
                "specifiedBy": {"id": "svcv4:CLN_AFF_MONO_SPEC_THOR:4.0", "name": "CLN_AFF_MONO_SPEC_THOR", "…": "…"},
                "scoreOfEvidenceProvided": "<number>",
                "hasEvidenceItems": [{"type": "DataItem", "name": "affectedCaseObservation",
                                      "value": {"case": "#/evidence/<CaseObservation id>", "…": "…"}}],
            }],
        }, indent=2),
        "```", "",
        "## Data items", "",
        "What the rule reads, as paths into the bundle (decided Q7: bundle names win). The registry's "
        "old key is shown for traceability.", "",
        "| Path | Role | Registry key (legacy) | Values |", "|---|---|---|---|",
    ]
    for path, role, legacy, ex in REGISTRY_PATHS.get(code, []):
        out.append(f"| `{path}` | {role} | `{legacy}` | {ex} |")
    fields: Counter = Counter()
    examples: dict[str, str] = {}
    sources: Counter = Counter()
    for e in BY_ID.get(code, []):
        for cell in [x for x in LINES if x["parent"] is e]:
            for di in cell["dataItems"]:
                for k, v in di["value"].items():
                    fields[(di["name"], k)] += 1
                    if k not in examples and not isinstance(v, (dict, list)):
                        examples[k] = str(v)
                for ptr in di["value"].get("sourceRecords", []):
                    rec_key = ptr.split("/")[2]
                    rec = BUNDLES[e["slug"]]["evidence"].get(rec_key, {})
                    sources[rec.get("type", "?")] += 1
    out += ["", "**Fields seen in practice** (every data item on a cell line beneath a `CLN_AFF` line):", "",
            "| Data item | Field | Items | Example |", "|---|---|---|---|"]
    for (name, k), c in sorted(fields.items(), key=lambda x: (x[0][0], -x[1])):
        ex = html.escape(examples.get(k, "")[:60]).replace("|", "\\|")
        out.append(f"| `{name}` | `{k}` | {c} | {ex} |")
    out += ["", "## Records it draws on", "",
            "The data items' `sourceRecords` point into the bundle's `evidence` section:", ""]
    for t, c in sources.most_common():
        out.append(f"- **`{t}`** — {c} references")
    out += ["", "## Cells", "",
            "Bands, subtotals and cells beneath `CLN_AFF` (decided Q3). They are the specification's rules "
            "beneath the leaf code, so they are rows here rather than pages. Each row has its own anchor, "
            "which is where a cell line's `specifiedBy.id` links to.", "",
            "| Cell | Under | Meaning | Lines in the PVS |", "|---|---|---|---|"]
    for c in cells:
        refs = BY_ID.get(c, [])
        meaning = DESCRIPTIONS.get(c) or f"*{NODES[c]['label']}* (registry label; description pending, Q8)"
        links = ", ".join(
            f"[{e['slug']}]({variant_url(e['slug'], rel)}{'#' + e['anchor'] if e['slug'] == SAMPLE_VARIANT else ''})"
            for e in refs
        ) or "—"
        out.append(f'| <span id="{c}"></span>`{c}`<br><small>`{NODES[c]["id"]}`</small> | `{NODES[c]["parent"]}` | {meaning} | {links} |')
    out += ["", "## Outcomes without a score", "",
            "A `CLN_AFF` line with no case to count is **ND** (no data); one ruled out by a gate, such as "
            "a POP_FRQ score that closes the clinical lines, is **NA**. Neither carries a score; each carries "
            "a coded `evidenceOutcome`.", ""]
    st = Counter(e["status"] for e in lines)
    out.append("In the practice variants: " + ", ".join(f"{k} {v}" for k, v in st.most_common()) + ".")
    out += ["", "## In practice", "",
            f"Every `{code}` line across the practice variants — one row per line. The link goes to the line "
            "itself on the variant's page (only HNF4A is built in this sample).", "",
            "| Variant | Line | Under | Status | Score | Cells |", "|---|---|---|---|---|---|"]
    for e in sorted(lines, key=lambda e: e["slug"]):
        frag = f"#{e['anchor']}" if e["slug"] == SAMPLE_VARIANT else ""
        under = e["parent"]["code"] if e["parent"] else "—"
        out.append(f"| [{title_of(e['slug'])}]({variant_url(e['slug'], rel)}) | [`{e['anchor']}`]({variant_url(e['slug'], rel)}{frag}) "
                   f"| `{under}` | {e['status']} | {e['score']} | {e['children']} |")
    hnf = next((e for e in lines if e["slug"] == SAMPLE_VARIANT), None)
    if hnf:
        out += ["", f"### Example: {title_of(SAMPLE_VARIANT)}", "", window(hnf["line"], rel + "../", f"{hnf['pointer']}"), ""]
    out += ["", "## Specification", "",
            f"- **Ruleset id:** `{node['id']}` (master specification `svcv4:4.0`)",
            f"- **Pattern:** `{node['methodType']}` in the registry; the bundles' `methodType` is "
            f"`{hnf['line']['specifiedBy']['methodType'] if hnf else '—'}` (open question Q16)",
            "- **Derived specifications overriding this code:** none registered", "",
            "## Rules as documented", "",
            "The scoring tables for these cells are in Reference › *Rules as documented* › CLN (decided Q9; "
            "not built in this sample). The rules belong to the specification (CSpec), not this model.", ""]
    return "\n".join(out)


# --- the variant page ---------------------------------------------------------------------


def notes_sections(slug: str) -> dict[str, str]:
    text = (PVS / slug / "notes.md").read_text()
    out: dict[str, str] = {}
    for m in re.finditer(r"^#{1,3} (.*?)(?: \{#([^}]+)\})?\n(.*?)(?=^#{1,3} |\Z)", text, re.S | re.M):
        out[m.group(2) or "_intro"] = m.group(3).strip()
    return out


FAMILY_NOTE_IDS = {"SVCV4": "l-SVCV4", "HOD": "l-HOD", "POP": "l-POP", "CLN": "l-CLN", "LOC": "l-LOC",
                   "PFD": "l-PFD", "NUL": "l-NUL", "MIS": "l-MIS", "SPL": "l-SPL", "CDS": "l-CDS"}


def variant_page(slug: str) -> str:
    b = BUNDLES[slug]
    sid, st = next(iter(b["classification"].items()))
    rel = "../../"
    notes = notes_sections(slug)
    mine = [e for e in LINES if e["slug"] == slug]
    prop = st["proposition"]

    def concept_name(ref: object) -> str:
        if isinstance(ref, str) and ref.startswith("#/"):
            _, sec, key = ref.split("/", 2)
            return b[sec][key].get("name", key)
        return ref.get("name", "") if isinstance(ref, dict) else str(ref)

    out = [
        "<!-- SAMPLE generated by scripts/_sample_explorer_pages.py (local embargo branch) -->", "",
        f"# {title_of(slug)}", "",
        "!!! example \"Sample page\"",
        "    A prototype of a generated variant bundle page (spec §6). Every `specifiedBy.id` links to its "
        "code page or cell row; only `CLN_AFF` is built in this sample.", "",
        "| PVS id | Variant | Condition (MDE) | MOI | Gene | Bundle format |", "|---|---|---|---|---|---|",
        f"| `{sid.split(':', 1)[1]}` | {concept_name(prop['subject'])} | {concept_name(prop['object'])} "
        f"| {concept_name(prop.get('modeOfInheritanceQualifier'))} | {concept_name(prop.get('geneContextQualifier'))} "
        f"| `{b['bundleFormat']}` |", "",
        f"**Classification:** {st['classification']['name']} at {st['score']:+.1f} points &nbsp;·&nbsp; "
        f"[Download `bundle.json`]({slug}.bundle.json)", "",
        "## At a glance", "",
        "Every evidence line in this bundle. The code links to its code page or cell row (where built); "
        "the arrow jumps to the line below.", "",
    ]
    depth = {id(e["line"]): 0 for e in mine}
    for e in mine:
        if e["parent"]:
            depth[id(e["line"])] = depth[id(e["parent"]["line"])] + 1
        d = depth[id(e["line"])]
        cl = code_link(e["code"], rel)
        status = "" if e["status"] == "scored" else f" · **{e['status']}**"
        out.append(f"{'    ' * d}- {cl} {e['score']}{status} [↓](#{e['anchor']})")
    out += ["", "## The Statement", "", notes.get("l-SVCV4", ""), "",
            f'<span id="{mine[0]["anchor"]}"></span>',
            window({k: v for k, v in st.items() if k != "hasEvidenceLines"} | {"hasEvidenceLines": ["… HOD and PFD lines, below …"]},
                   rel + "../", mine[0]["pointer"]), ""]
    out += ["## Evidence lines", ""]
    for e in mine[1:]:
        d = depth[id(e["line"])]
        if d > 3 and not e["dataItems"] and e["code"] not in FAMILY_NOTE_IDS:
            pass
        line = {k: v for k, v in e["line"].items() if k != "hasEvidenceItems"}
        kids = e["line"].get("hasEvidenceItems", [])
        line["hasEvidenceItems"] = [
            i if i.get("type") == "DataItem" else f"… {i['specifiedBy']['name']} line, below …" for i in kids
        ]
        level = "###" if d <= 2 else "####"
        cl = code_link(e["code"], rel)
        out += [f"{level} {e['code']} {{#{e['anchor']}}}", "",
                f"{cl} &nbsp;·&nbsp; `{e['id']}` &nbsp;·&nbsp; {e['score']} &nbsp;·&nbsp; {e['status']}"
                f" &nbsp;·&nbsp; <small>pointer `{e['pointer'].split('/', 2)[2]}`</small>", ""]
        if e["code"] in FAMILY_NOTE_IDS and notes.get(FAMILY_NOTE_IDS[e["code"]]):
            out += [notes[FAMILY_NOTE_IDS[e["code"]]], ""]
        out += [window(line, rel + "../", e["code"]), ""]
    for sec, heading in (("variants", "Variants"), ("concepts", "Concepts"), ("evidence", "Evidence records")):
        out += [f"## {heading}", ""]
        note = notes.get(f"s-the-{sec}-section")
        if note:
            out += [note, ""]
        for key, rec in b[sec].items():
            used = sorted({e["anchor"] for e in mine if f"#/{sec}/{key}" in json.dumps(e["line"])})
            if f"#/{sec}/{key}" in json.dumps(st.get("proposition", {})) or f"#/{sec}/{key}" in json.dumps(st.get("hasEvidence", [])):
                used.insert(0, mine[0]["anchor"])
            out += [f"### `{key}` {{#{rid_anchor(key)}}}", "",
                    f"{rec.get('type', '')} &nbsp;·&nbsp; used at: "
                    + (", ".join(f"[{a.removeprefix('line-')}](#{a})" for a in used) or "another record"), "",
                    window(rec, rel + "../", f"#/{sec}/{key}"), ""]
    for nid, heading in (("s-changes-from-the-older-fixture", "Changes from the older fixture"), ("s-open-questions", "Open questions")):
        if notes.get(nid):
            out += [f"## {heading}", "", notes[nid], ""]
    return "\n".join(out)


CSS = """
.win { margin: .6em 0 1.2em; }
.win .tabbed-labels .where { margin-left: auto; align-self: center; font-size: .7rem; opacity: .6; font-family: var(--md-code-font-family); }
.compact { font-size: .75rem; line-height: 1.5; padding: .5em .8em; background: var(--md-code-bg-color); border-radius: .2rem; }
.compact ul { margin: .1em 0 .1em 1.1em; padding: 0; list-style: none; }
.compact li { margin: 0; }
.compact .k { opacity: .55; }
"""


def main() -> None:
    codes_dir = DOCS / "explore" / "codes"
    codes_dir.mkdir(parents=True, exist_ok=True)
    (codes_dir / f"{SAMPLE_CODE}.md").write_text(code_page(SAMPLE_CODE))
    ex = DOCS / "examples" / "practice-variant-set"
    (ex / f"{SAMPLE_VARIANT}.md").write_text(variant_page(SAMPLE_VARIANT))
    (ex / f"{SAMPLE_VARIANT}.bundle.json").write_text((PVS / SAMPLE_VARIANT / "bundle.json").read_text())
    (DOCS / "assets" / "stylesheets" / "explorer-sample.css").write_text(CSS.lstrip())
    print("wrote", codes_dir / f"{SAMPLE_CODE}.md", ex / f"{SAMPLE_VARIANT}.md")


if __name__ == "__main__":
    main()
