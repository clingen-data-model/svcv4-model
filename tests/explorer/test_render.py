import html
import json
import re
from pathlib import Path

from svcv4_model.explorer.bundles import index_lines, load_bundles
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
