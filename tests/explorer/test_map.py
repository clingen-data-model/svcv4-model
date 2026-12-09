import copy
import json
import re
from pathlib import Path

import pytest

from svcv4_model.explorer.build import GENERATED_HEADER, Context
from svcv4_model.explorer.bundles import load_bundles
from svcv4_model.explorer.pages.map_page import render_map, render_map_data
from svcv4_model.explorer.site import _deletable, files_for, pages_for
from svcv4_model.explorer.tree import load_nodes
from tests.explorer.test_code_page import _add_line, _with_minted_chains

ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "explorer"

_ITEM = re.compile(r"^(?P<indent> *)- \[`(?P<code>[A-Z0-9_]+)`\]\((?P<url>[^)]+)\)", re.M)


@pytest.fixture(scope="module")
def nodes():
    return load_nodes()


def _ctx(nodes, tmp_path, bundles=None) -> Context:
    if bundles is None:
        bundles = load_bundles(ROOT)
    return Context.create(nodes, bundles, docs_dir=tmp_path / "docs", bundles_root=ROOT)


@pytest.fixture(params=[True, False], ids=["published", "unpublished"])
def ctx(request, nodes, tmp_path):
    return _ctx(nodes, tmp_path, None if request.param else {})


def _items(page: str) -> list[tuple[int, str, str, str]]:
    """(depth, code, url, whole line) for each list item, in order."""
    out = []
    for m in _ITEM.finditer(page):
        indent = len(m["indent"])
        assert indent % 4 == 0, m.group(0)
        line = page[m.start() : page.index("\n", m.start())]
        out.append((indent // 4, m["code"], m["url"], line))
    return out


def _parent_of(items, code: str) -> str | None:
    i = next(i for i, it in enumerate(items) if it[1] == code)
    depth = items[i][0]
    return next((it[1] for it in reversed(items[:i]) if it[0] == depth - 1), None)


# --- the plan's three checks ----------------------------------------------------------------


def test_cln_aff_nested_under_cln(ctx):
    items = _items(render_map(ctx))
    urls = {code: url for _, code, url, _ in items}
    assert urls["CLN_AFF"] == "codes/CLN_AFF.md"
    assert urls["CLN"] == "codes/CLN.md"
    assert _parent_of(items, "CLN_AFF") == "CLN"


def test_no_router_node(ctx):  # PFD_ROUTER was folded into PFD
    page = render_map(ctx)
    assert "PFD_ROUTER" not in page
    assert "PFD_ROUTER" not in render_map_data(ctx)


def test_map_data_parses(ctx):
    data = json.loads(render_map_data(ctx))
    assert data["CLN_AFF"] == {
        "id": "svcv4:CLN_AFF:4.0",
        "label": data["CLN_AFF"]["label"],
        "kind": "leaf",
        "provisional": False,
        "lines": 1 if ctx.published else 0,
        "variants": 1 if ctx.published else 0,
    }
    assert data["CLN_AFF"]["label"]
    assert data["CLN_AFF_MONO_SPEC_THOR"]["kind"] == "cell"
    assert "CLN_AFF_MONO" not in data and "CLN_AFF_BIAL" not in data  # no subtotal layer (Q4)
    assert list(data) == sorted(data)


# --- further checks -------------------------------------------------------------------------


def test_page_shape(ctx):
    page = render_map(ctx)
    assert page.startswith(GENERATED_HEADER + "\n")
    assert '<input id="map-filter"' in page
    assert '<div id="explorer-map" markdown>' in page
    items = _items(page)
    assert items[0][:2] == (0, "SVCV4")
    codes = [code for _, code, _, _ in items]
    assert len(codes) == len(set(codes))
    assert set(codes) == set(json.loads(render_map_data(ctx)))
    for _, code, _, line in items:
        assert f'{{ data-code="{code}" }}' in line


def test_every_page_code_and_cell_is_listed(ctx):
    codes = {code for _, code, _, _ in _items(render_map(ctx))}
    nodes = ctx.nodes
    assert set(nodes.page_codes()) <= codes
    assert {c for c in nodes.all_codes() if nodes.is_cell(c)} <= codes


def test_cells_link_to_their_rows(ctx):
    items = _items(render_map(ctx))
    line = next(it for it in items if it[1] == "CLN_AFF_MONO_SPEC_THOR")
    assert line[2] == "codes/CLN_AFF.md#CLN_AFF_MONO_SPEC_THOR"
    assert _parent_of(items, "CLN_AFF_MONO_SPEC_THOR") == "CLN_AFF"
    assert _parent_of(items, "CLN_AFF_BIAL_THOR_HOM") == "CLN_AFF"
    assert _parent_of(items, "CLN_ALTV_ONE") == "CLN_ALT"  # no subtotal layer (Q4)
    assert _parent_of(items, "CLN_ALTG_ONE") == "CLN_ALT"
    assert '<span class="xm-badge">cell</span>' in line[3]


def test_badges(nodes, tmp_path):
    items = {code: line for _, code, _, line in _items(render_map(_ctx(nodes, tmp_path)))}
    assert '<span class="xm-badge">leaf</span>' in items["CLN_AFF"]
    assert '<span class="xm-badge">combining</span>' in items["CLN"]
    assert '<span class="xm-badge">1 line</span>' in items["CLN_AFF"]
    assert "line</span>" not in items["CLN_UAF"]  # no bundle lines: no count
    provisional = [c for c in nodes.page_codes() if nodes.node(c).get("provisional")]
    for code in provisional:
        assert '<span class="xm-badge">provisional</span>' in items[code]
    assert "provisional" not in items["CLN"]


def test_unpublished_has_no_line_counts(nodes, tmp_path):
    page = render_map(_ctx(nodes, tmp_path, {}))
    assert "line</span>" not in page and "lines</span>" not in page
    assert "NUL_INF_PLP" not in page


def test_minted_row_under_its_parent(nodes, tmp_path):
    items = _items(render_map(_ctx(nodes, tmp_path)))
    line = next(it for it in items if it[1] == "NUL_INF_PLP")
    assert _parent_of(items, "NUL_INF_PLP") == "NUL_INF"
    assert line[2] == "codes/NUL_INF.md#NUL_INF_PLP"
    assert '<span class="xm-badge">not in registry</span>' in line[3]


def test_minted_pages_and_chains(nodes, tmp_path):
    ctx = _ctx(nodes, tmp_path, _with_minted_chains(load_bundles(ROOT)))
    items = _items(render_map(ctx))
    urls = {code: url for _, code, url, _ in items}
    assert urls["NUL_PRD_INIT"] == "codes/NUL_PRD_INIT.md"
    assert _parent_of(items, "NUL_PRD_INIT") == "NUL_PRD"
    assert _parent_of(items, "NUL_PRD_INIT_SUB") == "NUL_PRD_INIT"
    assert _parent_of(items, "CLN_MINT_SUB") == "CLN_MINT"
    assert _parent_of(items, "CLN_MINT") == "CLN"
    data = json.loads(render_map_data(ctx))
    assert data["CLN_MINT"]["id"] == "svcv4:CLN_MINT:4.0"


def test_deterministic(nodes, tmp_path):
    a, b = _ctx(nodes, tmp_path), _ctx(nodes, tmp_path)
    assert render_map(a) == render_map(b)
    assert render_map_data(a) == render_map_data(b)


def test_site_lists_map(ctx):
    assert "explore/map.md" in pages_for(ctx)
    files = files_for(ctx)
    assert files["explore/map-data.json"] == render_map_data(ctx)
    assert _deletable("explore/map.md") and _deletable("explore/map-data.json")
    assert _deletable("explore/tour.md")  # tours are copied from explorer/tours/
    assert not _deletable("explore/pathways/nonsense.md")  # hand-written, tracked


def test_code_and_label_are_escaped(nodes, tmp_path):
    bundles = copy.deepcopy(load_bundles(ROOT))
    _add_line(bundles, "CLN", 'CLN_"Q"', "A <b>bold</b> & [odd] `label`", [])
    page = render_map(_ctx(nodes, tmp_path, bundles))
    line = next(x for x in page.splitlines() if "CLN_" in x and "Q" in x)
    assert 'data-code="CLN_&quot;Q&quot;"' in line
    assert (
        '<span class="xm-label">A &lt;b&gt;bold&lt;/b&gt; &amp; \\[odd\\] \\`label\\`</span>'
        in line
    )
    items = {code: x for _, code, _, x in _items(render_map(_ctx(nodes, tmp_path)))}
    assert '<span class="xm-label">Predictive &amp; Functional Data</span>' in items["PFD"]
