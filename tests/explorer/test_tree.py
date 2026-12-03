from svcv4_model.explorer.tree import load_nodes


def test_counts():
    n = load_nodes()
    assert len(n.all_codes()) == 107
    assert len([c for c in n.all_codes() if n.is_cell(c)]) == 53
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
    # these 8 are `combining` in the tree but have only cells beneath them
    for c in [
        "POP_FRQ",
        "POP_HMZ",
        "CLN_AFF",
        "CLN_UAF",
        "CLN_ALT",
        "CLN_DNV",
        "LOC_PHE",
        "LOC_SEG",
    ]:
        assert n.display_kind(c) == "leaf", c
    assert n.display_kind("CLN") == "combining"
    assert n.display_kind("NUL_INF") == "leaf"
