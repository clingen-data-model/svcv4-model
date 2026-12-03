import html
import json
import re
from pathlib import Path

from svcv4_model.explorer.bundles import bundle_parents, index_lines, load_bundles
from svcv4_model.explorer.links import Linker, record_anchor
from svcv4_model.explorer.render import Counter, window
from svcv4_model.explorer.tree import load_nodes

ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "explorer"
SITE_REL = "../../../"


def _setup():
    nodes = load_nodes()
    line = next(x for x in index_lines(load_bundles(ROOT)) if x.code == "CLN_AFF_MONO_SPEC_THOR")
    return Linker(nodes, SITE_REL), line.line


def test_record_anchor():
    assert record_anchor("svcv4.record:TINY.proband-1") == "r-svcv4.record-TINY.proband-1"


def test_window_links():
    linker, line = _setup()
    out = window(line, linker, "line", Counter())
    assert 'href="../../../explore/codes/CLN_AFF/#CLN_AFF_MONO_SPEC_THOR"' in out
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
    assert linker.id_url("vcep-cm-svcv4:MIS_PRD_INIT_INSILICO:1.0").endswith(
        "explore/codes/MIS_PRD_INIT_INSILICO/#vcep-cm-svcv4-1.0"
    )
    assert linker.id_url("svcv4:CLN_AFF:4.0") == "../../../explore/codes/CLN_AFF/"
    assert linker.id_url("other:CLN_AFF:4.0") is None
    assert linker.id_url("garbage") is None


def test_code_md():
    linker, _ = _setup()
    assert (
        linker.code_md("CLN_AFF_MONO_SPEC_THOR", "../../")
        == "[`CLN_AFF_MONO_SPEC_THOR`](../../explore/codes/CLN_AFF.md#CLN_AFF_MONO_SPEC_THOR)"
    )


def test_minted_code_links_to_host_row():
    nodes = load_nodes()
    bundles = load_bundles(ROOT)
    lines = index_lines(bundles)
    line = next(x for x in lines if x.code == "NUL_INF")
    linker = Linker(nodes, SITE_REL, bundle_parents(lines, line.slug))
    out = window(line.line, linker, "line", Counter())
    assert 'href="../../../explore/codes/NUL_INF/#NUL_INF_PLP"' in out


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
        extensions=["md_in_html", "attr_list", "pymdownx.tabbed"],
        extension_configs={"pymdownx.tabbed": {"alternate_style": True}},
    )
    for pre in re.findall(r"<pre>.*?</pre>", out, re.S):
        assert "<p>" not in pre and "&lt;a " not in pre
        text = html.unescape(re.sub(r"<[^>]+>", "", pre))
        assert json.loads(text) == line
    assert out.count("<pre>") == 2 and "__xw_2_2" in out
