import re

from svcv4_model.explorer.tree import Nodes, load_nodes


def test_counts():
    n = load_nodes()
    assert len(n.all_codes()) == 96
    assert len([c for c in n.all_codes() if n.is_cell(c)]) == 42
    assert len(n.page_codes()) == 53
    assert "PFD_ROUTER" not in n.page_codes()


def test_cell_host_and_ancestry():
    n = load_nodes()
    assert n.is_cell("CLN_AFF_MONO_SPEC_THOR")
    assert n.page_host("CLN_AFF_MONO_SPEC_THOR") == "CLN_AFF"
    assert n.page_host("CLN_AFF") == "CLN_AFF"
    assert not n.is_cell("NUL_PRD_FXN")  # PFD combination cap: own page
    assert n.ancestors("MIS") == ["SVCV4", "PFD", "MIS"]  # PFD_ROUTER hidden
    assert n.parent("MIS") == "PFD"
    assert "MIS" in n.children("PFD")


def test_unknown_code_hosted_by_bundle_parent():
    n = load_nodes()
    # a page-minted code beneath a leaf/cell is a row on that leaf's page
    assert n.page_host("NUL_INF_PLP", bundle_parent="NUL_INF") == "NUL_INF"
    assert not n.in_registry("NUL_INF_PLP")


def test_display_kind():
    n = load_nodes()
    # these 5 are `combining` in the tree but have only cells beneath them
    for c in ["CLN_AFF", "CLN_UAF", "CLN_ALT", "CLN_DNV", "LOC_SEG"]:
        assert n.display_kind(c) == "leaf", c
    # these 3 are plain leaves: their bands are rules, not codes
    for c in ["POP_FRQ", "POP_HMZ", "LOC_PHE"]:
        assert n.node(c)["kind"] == "leaf", c
        assert n.children(c) == [], c
        assert n.display_kind(c) == "leaf", c
    assert n.display_kind("CLN") == "combining"
    assert n.display_kind("NUL_INF") == "leaf"


def _nodes(**fields) -> Nodes:
    node = {"code": "X", "label": "The label", "kind": "leaf", "children": []}
    node.update(fields)
    return Nodes({"tree": node})


def test_short_description_is_the_first_sentence():
    n = load_nodes()
    s = n.short_description("MIS_PRD_INIT_INSILICO")
    assert s.startswith("Missense in-silico predictor")
    assert not re.search(r"speciali", s, re.I)
    assert not s.endswith("…")
    # the later sentences do mention specialisation
    assert re.search(r"speciali", n.node("MIS_PRD_INIT_INSILICO")["description"], re.I)


def test_short_description_for_every_code():
    n = load_nodes()
    for c in n.all_codes():
        s = n.short_description(c)
        assert s and len(s) <= 160, c
        assert not re.search(r"speciali", s, re.I), c


def test_short_description_keeps_abbreviations_together():
    n = _nodes(description="Reads the score, e.g. REVEL, i.e. One tool. Then more.")
    assert n.short_description("X") == "Reads the score, e.g. REVEL, i.e. One tool."


def test_short_description_one_sentence_kept_whole():
    assert _nodes(description="Affected probands").short_description("X") == "Affected probands"


def test_short_description_falls_back_to_the_label():
    assert _nodes(description=None).short_description("X") == "The label"
    assert _nodes(description="  ").short_description("X") == "The label"


def test_short_description_is_capped():
    s = _nodes(description="word " * 60).short_description("X")
    assert len(s) == 160
    assert s.endswith("…")


def test_short_description_cap_cuts_at_a_word_boundary():
    text = "a" * 150 + " exonrelevance tail"  # the cap falls inside "exonrelevance"
    s = _nodes(description=text).short_description("X")
    assert s == "a" * 150 + "…"
    n = load_nodes()
    for c in n.all_codes():
        s = n.short_description(c)
        if s.endswith("…"):
            whole = n.node(c)["description"]
            kept = s[:-1]
            assert whole.startswith(kept), c
            assert whole[len(kept)] == " " or not whole[len(kept) - 1].isalnum(), c
