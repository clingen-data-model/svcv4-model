import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path

import pytest

from svcv4_model.explorer.bundles import bundle_parents, index_lines, load_bundles
from svcv4_model.explorer.links import Linker, record_anchor
from svcv4_model.explorer.pages.blocks import resolve
from svcv4_model.explorer.pages.variant_page import stub_children
from svcv4_model.explorer.render import Counter, window
from svcv4_model.explorer.render_compact import (
    FLAGS,
    PTR_RE,
    STUB_RE,
    Row,
    Seg,
    clean,
    compact_html,
    compact_rows,
    num,
    score_text,
    words,
)
from svcv4_model.explorer.site import WINDOW_RE
from svcv4_model.explorer.tree import load_nodes

ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "explorer"
SITE_REL = "../../../"


def _setup():
    nodes = load_nodes()
    line = next(x for x in index_lines(load_bundles(ROOT)) if x.code == "CLN_AFF_MONO_SPEC_EXCL")
    return Linker(nodes, SITE_REL), line.line


def test_record_anchor():
    assert record_anchor("svcv4.record:TINY.proband-1") == "r-svcv4.record-TINY.proband-1"


def test_window_links():
    linker, line = _setup()
    out = window(line, linker, "line", Counter())
    assert 'href="../../../explore/codes/CLN_AFF/#CLN_AFF_MONO_SPEC_EXCL"' in out
    assert 'href="#r-svcv4.record-TINY.proband-1"' in out
    assert "\n\n" not in out


def test_json_pane_round_trips():
    linker, line = _setup()
    out = window(line, linker, "line", Counter())
    pane = out.split('<code class="language-json">')[1].split("</code>")[0]
    assert json.loads(html.unescape(re.sub(r"<[^>]+>", "", pane))) == line


def test_counter_per_page_and_deterministic():
    linker, line = _setup()
    c = Counter()
    a, b = window(line, linker, "x", c), window(line, linker, "x", c)
    assert "__xw_1_1" in a and "__xw_2_1" in b and "__tabbed_" not in a
    c2 = Counter()
    assert window(line, linker, "x", c2) == a


def test_id_url():
    linker, _ = _setup()
    assert linker.id_url("svcv4:CLN_AFF:4.0") == "../../../explore/codes/CLN_AFF/"
    assert linker.id_url("other:CLN_AFF:4.0") is None
    assert linker.id_url("group-svcv4:CLN_AFF:1.0") is None  # out of scope for now (Q17)
    assert linker.id_url("garbage") is None


def test_code_md():
    linker, _ = _setup()
    assert (
        linker.code_md("CLN_AFF_MONO_SPEC_EXCL", "../../")
        == "[`CLN_AFF_MONO_SPEC_EXCL`](../../explore/codes/CLN_AFF.md#CLN_AFF_MONO_SPEC_EXCL)"
    )


def test_minted_code_links_to_host_row():
    nodes = load_nodes()
    bundles = load_bundles(ROOT)
    lines = index_lines(bundles)
    line = next(x for x in lines if x.code == "NUL_INF")
    linker = Linker(nodes, SITE_REL, bundle_parents(lines, line.slug))
    out = window(line.line, linker, "line", Counter())
    assert 'href="../../../explore/codes/NUL_INF/#NUL_INF_MINT"' in out


def test_hostile_pointer_is_wrapped_whole_or_not_at_all():
    linker, _ = _setup()
    obj = {"p": '#/evidence/a"onmouseover="x'}
    out = window(obj, linker, "x", Counter())
    pane = out.split('<code class="language-json">')[1].split("</code>")[0]
    assert pane.count("<a ") == 1 and pane.count("</a>") == 1
    assert 'onmouseover="x' not in out.replace("&quot;", "").split("<a ")[1].split(">")[0]
    assert json.loads(html.unescape(re.sub(r"<[^>]+>", "", pane))) == obj


def test_window_survives_markdown():
    import markdown

    linker, line = _setup()
    c = Counter()
    page = "Before.\n\n" + window(line, linker, "a", c) + "\n\nBetween.\n\n"
    page += window(line, linker, "b", c) + "\n\nAfter.\n"
    out = markdown.markdown(
        page,
        extensions=["admonition", "md_in_html", "attr_list", "pymdownx.details", "pymdownx.tabbed"],
        extension_configs={"pymdownx.tabbed": {"alternate_style": True}},
    )
    for pre in re.findall(r"<pre>.*?</pre>", out, re.S):
        assert "<p>" not in pre and "&lt;a " not in pre
        text = html.unescape(re.sub(r"<[^>]+>", "", pre))
        assert json.loads(text) == line
    assert out.count("<pre>") == 2 and "__xw_2_2" in out
    # the Compact folds come through whole: native <details>, no Markdown inside them
    folds = window(line, linker, "a", Counter()).count('<details class="more">')
    assert folds > 0 and out.count('<details class="more">') == 2 * folds
    assert out.count("</details>") == 2 * folds and out.count("<summary>more: ") == 2 * folds
    for pane in re.findall(r'<div class="compact">.*?</div>', out, re.S):
        assert "<p>" not in pane and "&lt;" not in pane.replace("&lt;b&gt;", "")


# ─── Compact tab: two tiers (spec §6.3) ─────────────────────────────────────

PVS_ROOT = Path(__file__).resolve().parents[2] / "examples" / "practice-variant-set"
TOURS = Path(__file__).resolve().parents[2] / "explorer" / "tours"


def _bundle_setup(root: Path = ROOT):
    nodes = load_nodes()
    bundles = load_bundles(root)
    lines = index_lines(bundles)
    return nodes, bundles, lines


def _linker(nodes, lines, bundles, slug):
    return Linker(nodes, SITE_REL, bundle_parents(lines, slug), bundle=bundles[slug])


def _compact(out: str) -> str:
    return out.split('<div class="compact">')[1].split('<div class="tabbed-block">')[0]


def _tier1(pane: str) -> str:
    """The pane's visible text with every fold closed (summaries stay)."""
    fold = re.compile(r"<details[^>]*>(<summary>.*?</summary>)(?:(?!<details).)*?</details>", re.S)
    while "<details" in pane:  # innermost fold first; each keeps only its summary
        pane = fold.sub(r"\1", pane)
    return html.unescape(re.sub(r"<[^>]+>", "", pane))


def _text(pane: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", pane))


def test_words():
    assert words("phenotypeSpecificity") == "phenotype specificity"
    assert words("nonGeneticCauseExcluded") == "non-genetic cause excluded"
    assert words("vbcZygosity") == "VBC zygosity"
    assert words("grpMaxFAF95") == "grp max FAF95"
    assert words("directionOfEvidenceProvided") == "direction"
    assert words("P/LP") == "P/LP" and words("likely pathogenic") == "likely pathogenic"


def test_num_and_score():
    assert num(4e-05) == "0.00004" and num(1.0) == "1.0" and num(152000) == "152000"
    assert score_text(1.25) == "+1.25" and score_text(-2.5) == "-2.5" and score_text(0.0) == "0.0"


def test_line_head_and_fold():
    linker, line = _setup()
    out = window(line, linker, "line", Counter())
    pane = _compact(out)
    tier1 = _tier1(pane)
    # one row: badge, code linked to its code page, score, direction, description
    assert '<span class="t">EvidenceLine</span>' in pane
    assert (
        '<a href="../../../explore/codes/CLN_AFF/#CLN_AFF_MONO_SPEC_EXCL" class="c b" '
        'title="svcv4:CLN_AFF_MONO_SPEC_EXCL:4.0">CLN_AFF_MONO_SPEC_EXCL</a>' in pane
    )
    assert "CLN_AFF_MONO_SPEC_EXCL · +1.0 · supports · Monoallelic" in tier1
    # the full method id and methodType are folded, not shown
    assert "svcv4:CLN_AFF_MONO_SPEC_EXCL:4.0" not in tier1 and "count_times_points" not in tier1
    assert "svcv4:CLN_AFF_MONO_SPEC_EXCL:4.0" in _text(pane)
    assert '<details class="more"><summary>more: method</summary>' in pane


def test_select_one_outcome_reads_selected():
    nodes, bundles, lines = _bundle_setup()
    pfd = next(r for r in lines if r.code == "PFD")
    linker = _linker(nodes, lines, bundles, "tiny")
    pane = _compact(window(stub_children(pfd.line), linker, "pfd", Counter()))
    tier1 = _tier1(pane)
    assert "PFD · +6.0 · supports · selected NUL · Predicted functional data" in tier1
    assert '<a href="../../../explore/codes/NUL/" class="c" title="code page">NUL</a>' in pane
    assert "outcome: " not in tier1 and "SVCv4" not in tier1
    assert "selected NUL (SVCv4)" in _text(pane)


def test_plain_word_keys_with_json_key_tooltips():
    linker, line = _setup()
    pane = _compact(window(line, linker, "line", Counter()))
    assert '<span class="k" title="phenotypeSpecificity">phenotype specificity: </span>' in pane
    assert "SPECIFIC" in _tier1(pane)  # an uppercase enumeration stays as it is


def test_type_badge_once_nested_types_folded():
    linker, line = _setup()
    pane = _compact(window(line, linker, "line", Counter()))
    assert pane.count('class="t"') == 1
    tier1 = _tier1(pane)
    assert "DataItem" not in tier1 and "Method" not in tier1
    assert "types: " in _text(pane) and "DataItem" in _text(pane)


def test_provenance_count_then_labels_in_fold():
    nodes, bundles, lines = _bundle_setup()
    linker = _linker(nodes, lines, bundles, "tiny")
    line = next(x for x in lines if x.code == "CLN_AFF_MONO_SPEC_EXCL")
    pane = _compact(window(line.line, linker, "line", Counter()))
    assert "source records: 1 record" in _tier1(pane)
    # in the fold: the short record key, linked to the record, the full key as tooltip
    assert (
        '<a href="#r-svcv4.record-TINY.proband-1" title="svcv4.record:TINY.proband-1">'
        "proband-1</a>" in pane
    )


def test_statement_head():
    nodes, bundles, lines = _bundle_setup()
    linker = _linker(nodes, lines, bundles, "tiny")
    root = next(x for x in lines if x.code == "SVCV4")
    pane = _compact(window(stub_children(root.line), linker, "SVCV4", Counter()))
    tier1 = _tier1(pane)
    assert "Statement Likely Pathogenic · 7.0 points · supports" in tier1
    assert "variant: NC_000001.11:g.1000A>G" in tier1
    assert "condition: test disease · Autosomal dominant inheritance" in tier1
    assert "gene: TESTG · NM_000001.1" in tier1
    assert "lines below: HOD, PFD" in tier1
    # concept codes and the predicate are folded
    assert "MONDO:0000001" not in tier1 and "isCausalFor" not in tier1
    assert "test disease MONDO:0000001" in _text(pane) and "isCausalFor" in _text(pane)


def test_concept_head_code_folded():
    nodes, bundles, lines = _bundle_setup()
    linker = _linker(nodes, lines, bundles, "tiny")
    concept = bundles["tiny"]["concepts"]["MONDO:0000001"]
    pane = _compact(window(concept, linker, "c", Counter()))
    assert _tier1(pane).startswith("MappableConcept Disease test disease")
    assert "MONDO:0000001" not in _tier1(pane)
    assert "test disease MONDO:0000001 (MONDO)" in _text(pane)


def test_flags_and_method_namespaces():
    linker, _ = _setup()
    obj = {
        "type": "DataItem",
        "name": "x",
        "value": {"seen": "TRUE", "absent": False, "unsure": "UNKNOWN", "kind": "SPECIFIC"},
        "specifiedBy": {"type": "Method", "id": "vcep-hl-svcv4:CLN_AFF:1.0", "name": "CLN_AFF"},
    }
    tier1 = _tier1(_compact(window(obj, linker, "x", Counter())))
    assert "seen: yes" in tier1 and "absent: no" in tier1 and "unsure: unknown" in tier1
    assert "kind: SPECIFIC" in tier1
    assert "method: vcep-hl-svcv4:CLN_AFF:1.0" in tier1  # another namespace: the full id, no link
    master = {"type": "Method", "id": "svcv4:CLN_AFF:4.0", "name": "CLN_AFF"}
    pane = _compact(window({"specifiedBy": master}, linker, "x", Counter()))
    assert "method: CLN_AFF" in _tier1(pane) and "svcv4:CLN_AFF:4.0" not in _tier1(pane)


def test_long_text_cut_full_text_folded():
    linker, _ = _setup()
    text = " ".join(["word"] * 80)  # 399 characters
    pane = _compact(window({"type": "Statement", "description": text}, linker, "x", Counter()))
    tier1 = _tier1(pane)
    assert text not in tier1 and "word word …" in tier1
    assert text in _text(pane)
    assert "<summary>more: description</summary>" in pane


def test_compact_has_no_blank_lines_or_raw_markup():
    linker, _ = _setup()
    obj = {"note": "a\n\nb", "p": '#/evidence/a"onmouseover="x', "t": "<b>x</b>"}
    pane = _compact(window(obj, linker, "x", Counter()))
    assert "\n\n" not in pane and "<b>x</b>" not in pane

    class Attrs(HTMLParser):
        names: set[str] = set()

        def handle_starttag(self, tag, attrs):
            self.names |= {name for name, _ in attrs}

    parser = Attrs()
    parser.feed(pane)
    assert parser.names <= {"class", "title", "href"}


# ─── coverage: every scalar leaf of a window is in tier 1 or tier 2 ─────────


def _leaves(o: object, path: str = ""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from _leaves(v, f"{path}/{k.replace('~', '~0').replace('/', '~1')}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from _leaves(v, f"{path}/{i}")
    else:
        yield path, o


def _segs(row: Row):
    yield from row.segs
    for r in row.kids + row.fold:
        yield from _segs(r)


def _shows(seg: Seg, path: str, value: object, linker: Linker) -> bool:
    """Whether `seg` shows the leaf: its text, or, for a pointer or URL, a link to it."""
    if isinstance(value, str):
        if m := PTR_RE.match(value):
            key = m[2].replace("~1", "/").replace("~0", "~")
            return seg.href == linker.record_url(key)
        if value.startswith(("http://", "https://")):
            return seg.href == value
        if m := STUB_RE.match(value):
            return seg.text == m["code"]
        if value in FLAGS:
            return FLAGS[value] in seg.text
        if "/extensions/" in path and path.endswith("/name"):  # a name that serves as a key
            return seg.title == value
        return clean(value) in seg.text
    if value is None:
        return "null" in seg.text
    if isinstance(value, bool):
        return ("yes" if value else "no") in seg.text
    return num(value) in seg.text


def _not_shown(obj: object, linker: Linker) -> list[tuple[str, object]]:
    """The leaves of `obj` that no segment of its Compact view shows; also checks that each
    segment that shows a leaf is written into the HTML."""
    shown: dict[str, list[Seg]] = {}
    for seg in _segs(compact_rows(obj, linker)):
        for leaf in seg.leaves:
            shown.setdefault(leaf, []).append(seg)
    pane = compact_html(obj, linker)
    missing = []
    for path, value in _leaves(obj):
        segs = [s for s in shown.get(path, []) if _shows(s, path, value, linker)]
        if not segs or not any(html.escape(s.text, quote=False) in pane for s in segs):
            missing.append((path, value))
    return missing


def _windows(bundles: dict, lines: list, slug: str):
    """Every window a variant page renders for `slug`, plus its Statement unstubbed."""
    for r in lines:
        if r.slug == slug:
            yield r.code, stub_children(r.line)
    yield "statement, whole", next(iter(bundles[slug]["classification"].values()))
    for sec in ("variants", "concepts", "evidence"):
        for key, rec in bundles[slug].get(sec, {}).items():
            yield f"#/{sec}/{key}", rec


def test_every_leaf_shown_fixture():
    nodes, bundles, lines = _bundle_setup()
    n = 0
    for slug in bundles:
        linker = _linker(nodes, lines, bundles, slug)
        for where, obj in _windows(bundles, lines, slug):
            assert _not_shown(obj, linker) == [], f"{slug} {where}"
            n += 1
    assert n > 10


def test_every_leaf_shown_practice_variants():
    """The same check over the 32 practice-variant bundles and the tours' windows."""
    if not PVS_ROOT.is_dir():
        pytest.skip("no practice-variant bundles")
    nodes, bundles, lines = _bundle_setup(PVS_ROOT)
    failures: list[str] = []
    n = 0
    for slug in bundles:
        linker = _linker(nodes, lines, bundles, slug)
        for where, obj in _windows(bundles, lines, slug):
            n += 1
            failures += [f"{slug} {where} {p} = {v!r}" for p, v in _not_shown(obj, linker)]
    for tour in sorted(TOURS.glob("*.md")):
        for line in tour.read_text().splitlines():
            if (m := WINDOW_RE.match(line)) and m["slug"] in bundles:
                value = resolve(bundles[m["slug"]], m["pointer"])
                value = stub_children(value) if isinstance(value, dict) else value
                linker = _linker(nodes, lines, bundles, m["slug"])
                n += 1
                failures += [f"{tour.name} {p} = {v!r}" for p, v in _not_shown(value, linker)]
    assert failures == [], f"{len(failures)} leaves not shown, e.g. {failures[:5]}"
    assert n > 1000
