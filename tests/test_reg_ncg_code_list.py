"""REG and NCG codes, and the SM 17 / SM 22 routing on PFD."""

from __future__ import annotations

from svcv4_model import ASSESSMENT_TYPES, resolve
from svcv4_model.assessment import (
    PFD_ENTRY_GATES,
    PFD_GATE_VALUES,
    PFD_ROUTE_MAP,
    VARIANT_CONSEQUENCE_CORE_FIELDS,
    data_item_path,
    required_gates,
    routed_families,
)
from svcv4_model.config import (
    NCG_PRD_INIT_V4,
    PRD_MECH_EXON_REL_V4,
    REG_PRD_INIT_V4,
    InitialPointsConfig,
)


def _node(code: str):
    return resolve(f"svcv4:{code}:4.0")


def _range(code: str) -> tuple[float | None, float | None]:
    p = ASSESSMENT_TYPES[_node(code).method_type]
    return p.score_min, p.score_max


def test_manuscript_codes_are_standard() -> None:
    # manuscript Table 3 names REG, NCG and their _PRD, _FXN, _INF (the _INF codes are
    # set with the informative-variant configs)
    for fam in ("REG", "NCG"):
        for code in (fam, f"{fam}_PRD", f"{fam}_FXN"):
            assert not _node(code).provisional, code
        # held and initial-points nodes are the model's
        assert _node(f"{fam}_PRD_FXN").provisional
        assert _node(f"{fam}_PRD_INIT").provisional


def test_ranges() -> None:
    assert _range("REG") == (-8.0, 10.0)
    assert _range("NCG") == (-8.0, 10.0)
    assert _range("REG_PRD") == (-1.0, 6.0)  # manuscript Table 3
    assert _range("NCG_PRD") == (0.0, 2.0)


def test_initial_points_tables() -> None:
    reg = InitialPointsConfig.model_validate(_node("REG_PRD_INIT").params)
    ncg = InitialPointsConfig.model_validate(_node("NCG_PRD_INIT").params)
    assert reg == REG_PRD_INIT_V4 and ncg == NCG_PRD_INIT_V4
    assert [r.points for r in reg.path_tables["regulatory.violet"]] == [
        6.0,
        4.0,
        2.0,
        2.0,
        1.0,
        0.0,
    ]
    assert [r.expert for r in reg.path_tables["regulatory.green"]] == [True]
    assert [r.points for r in ncg.path_tables["noncoding_gene.orange"]] == [2.0, 0.0]
    # no negative row in either table, inside the shared envelope
    assert reg.span() == (0.0, 6.0) and ncg.span() == (0.0, 2.0)
    assert "0.0 to +6.0" in _node("REG_PRD_INIT").description
    assert "0.0 or +2.0" in _node("NCG_PRD_INIT").description


def test_initial_points_read_region_not_protein_path() -> None:
    reg, ncg = _node("REG_PRD_INIT"), _node("NCG_PRD_INIT")
    item = next(
        di for di in ASSESSMENT_TYPES[reg.method_type].data_items if di.key == "workflow_path"
    )
    assert data_item_path(reg, item) == "regulatoryImpactPrediction.criterion"
    assert data_item_path(ncg, item) == "criticalRegion.kind"


def test_mechanism_consistent_with_effect_band() -> None:
    assert PRD_MECH_EXON_REL_V4.mechanism_types() == ["LOF", "CONSISTENT_WITH_EFFECT"]
    weights = [
        PRD_MECH_EXON_REL_V4.mechanism_weight("CONSISTENT_WITH_EFFECT", c)
        for c in PRD_MECH_EXON_REL_V4.classifications("CONSISTENT_WITH_EFFECT")
    ]
    assert weights == [1.0, 0.5, 0.25, 0.0]
    assert "Uncertain or Inconsistent" in PRD_MECH_EXON_REL_V4.classifications(
        "CONSISTENT_WITH_EFFECT"
    )


def test_regulatory_and_noncoding_routes() -> None:
    assert PFD_ROUTE_MAP["regulatory"] == ["REG", "SPL"]
    assert PFD_ROUTE_MAP["non-coding gene"] == ["NCG", "NUL", "SPL"]
    assert routed_families("regulatory", {"spliceImpactPredicted": "unlikely"}) == ["REG"]
    assert routed_families("regulatory", {"spliceImpactPredicted": "likely"}) == ["REG", "SPL"]
    assert routed_families("non-coding gene", {"wholeGene": True}) == ["NUL"]
    part = {"wholeGene": False, "spliceImpactPredicted": "indeterminate"}
    assert routed_families("non-coding gene", part) == ["NCG"]
    part["spliceImpactPredicted"] = "likely"
    assert routed_families("non-coding gene", part) == ["NCG", "SPL"]


def test_regulatory_and_noncoding_gates() -> None:
    assert required_gates("regulatory", {"regionType": "promoter"}) == [
        "regionType",
        "spliceImpactPredicted",
        "includesCodingRegion",
    ]
    assert required_gates("regulatory", {"regionType": "distal CRE"})[-2:] == [
        "creTargetLinkEstablished",
        "gdvModerateOrAbove",
    ]
    assert required_gates("non-coding gene", {"wholeGene": True}) == [
        "wholeGene",
        "singleGeneOnly",
    ]
    assert "spliceImpactPredicted" in required_gates("non-coding gene", {"wholeGene": False})
    # SM 13 and 14: exon deletions and duplications read the gene type first
    assert next(iter(PFD_ENTRY_GATES["exon deletion"])) == "geneType"
    assert next(iter(PFD_ENTRY_GATES["exon duplication"])) == "geneType"


def test_three_valued_gates() -> None:
    assert PFD_GATE_VALUES["spliceImpactPredicted"] == ("likely", "indeterminate", "unlikely")
    assert PFD_GATE_VALUES["alternativeStart"] == ("none", "predicted", "functional")
    # the three-valued start-lost gate replaces rescuePredicted (SM 15, SM 13)
    assert "rescuePredicted" not in PFD_ENTRY_GATES["start lost"]
    assert "rescuePredicted" not in PFD_ENTRY_GATES["exon deletion"]
    # SM 6: a missense VBC at Met1 is a start-lost VBC
    assert "met1Affected" in PFD_ENTRY_GATES["missense"]


def test_mitochondrial_core_field() -> None:
    assert "mitochondrial" in VARIANT_CONSEQUENCE_CORE_FIELDS
    for entry in ("nonsense", "frameshift"):
        assert "nmdPredicted" not in required_gates(entry, {"mitochondrial": True})
        assert "nmdPredicted" in required_gates(entry, {"mitochondrial": False})
    assert "SM 22" in _node("PFD").description
