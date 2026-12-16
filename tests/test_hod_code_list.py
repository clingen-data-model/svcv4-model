"""The SVCV4, POP, LOC and PFD codes follow the SMs (SM 1, 3, 5; manuscript Tables 2 and 3)."""

from __future__ import annotations

import pytest

from svcv4_model import ASSESSMENT_TYPES, RULESETS, node_data_items
from svcv4_model.assessment import UNSCORED_OUTCOMES


def _node(code: str):
    return RULESETS[f"svcv4:{code}:4.0"]


def _range(code: str) -> tuple[float | None, float | None]:
    pattern = ASSESSMENT_TYPES[_node(code).method_type]
    return pattern.score_min, pattern.score_max


def _paths(code: str) -> dict[str, tuple[str, str | None]]:
    return {di.key: (di.role, di.path) for di in node_data_items(_node(code))}


def test_three_coded_outcomes_without_a_score():
    assert list(UNSCORED_OUTCOMES) == ["ND", "NA", "NE"]
    assert "not searched" in UNSCORED_OUTCOMES["NE"]


@pytest.mark.parametrize(
    ("code", "expected"),
    [
        ("POP", (-10.0, 0.0)),
        ("POP_FRQ", (-6.0, 0.0)),
        ("POP_HMZ", (-4.0, 0.0)),
        ("LOC", (-4.0, 4.0)),
        ("LOC_PHE", (0.0, 4.0)),
        ("LOC_SEG", (-4.0, 4.0)),
        ("PFD", (-8.0, 10.0)),
    ],
)
def test_ranges_follow_table_3(code: str, expected: tuple[float, float]):
    assert _range(code) == expected


def test_pop_frq_reads_the_allele_count_and_number():
    paths = _paths("POP_FRQ")
    assert paths["allele_count"] == ("input", "alleleFrequency.alleleCount")
    assert paths["allele_number"] == ("gate", "alleleFrequency.alleleNumber")


def test_pop_frq_bands_have_inclusive_lower_edges():
    params = _node("POP_FRQ").params
    assert params["fold_thresholds"] == [
        [0, 1.5, 0.0],
        [1.5, 5, -1.0],
        [5, 15, -3.0],
        [15, None, -6.0],
    ]
    assert params["lower_edge_inclusive"] is True


def test_pop_hmz_needs_near_complete_penetrance():
    paths = _paths("POP_HMZ")
    assert paths["penetrance_near_complete"] == (
        "gate",
        "homozygoteTally.ageMatchedPenetranceNearComplete",
    )
    assert paths["hmz_eligible"][0] == "gate"


def test_pop_hmz_weights():
    params = _node("POP_HMZ").params
    assert params["per_obs_weight"] == {
        "AD": -1.0,
        "SD": -0.5,
        "AR": -0.5,
        "XLD": -0.5,
        "XLR": -0.5,
    }
    assert params["count_from"] == 2


def test_svcv4_reads_pop_frq_for_the_high_frequency_stop():
    node = _node("SVCV4")
    assert _paths("SVCV4")["pop_frq_points"] == ("gate", "line:POP_FRQ.score")
    assert node.params["high_frequency_stop"] == {
        "min_fold": 15,
        "optional": True,
        "unless_plp_elsewhere": True,
    }


def test_svcv4_classification_bands():
    bands = _node("SVCV4").params["classification_bands"]
    assert [b[0] for b in bands] == ["B", "LB", "VUS-low", "VUS-mid", "VUS-high", "LP", "P"]
    assert bands[0] == ["B", None, -4.0, False, True]
    assert bands[2] == ["VUS-low", -1.0, 2.0, False, False]
    assert bands[-1] == ["P", 10.0, None, True, False]


def test_svcv4_gene_disease_validity_limits():
    assert _paths("SVCV4")["gene_disease_validity"] == (
        "gate",
        "evidence:geneDiseaseValidityRecord.classification",
    )
    limits = _node("SVCV4").params["gdv_max_classification"]
    assert limits["MODERATE"] == "LP" and limits["LIMITED"] == "VUS-high"
    assert limits["DEFINITIVE"] == limits["STRONG"] == "P"
    assert limits["DISPUTED"] is limits["REFUTED"] is limits["NOT_CLASSIFIED"] is None


def test_loc_phe_reads_non_segregation_and_the_other_routes():
    paths = _paths("LOC_PHE")
    assert paths["non_segregation"] == ("gate", "locusPhenotypeSpecificity.nonSegregationObserved")
    assert paths["semantic_similarity"] == ("input", "locusPhenotypeSpecificity.semanticSimilarity")
    assert paths["patient_sample_assay"] == (
        "input",
        "locusPhenotypeSpecificity.patientSampleAssay",
    )


def test_loc_phe_bands():
    params = _node("LOC_PHE").params
    assert params["specificity_table"] == [
        [82, None, 4.0],
        [68, 81, 3.0],
        [51, 67, 2.0],
        [33, 50, 1.0],
        [None, 33, 0.0],
    ]
    assert params["semantic_similarity_max"] == 2.0


def test_loc_seg_needs_more_than_one_locus():
    assert _paths("LOC_SEG")["multiple_loci"] == ("gate", "segregationObservation.multipleLoci")


@pytest.mark.parametrize(
    ("cell", "key", "path"),
    [
        ("LOC_SEG_AD_AFF_HET", "phenocopy_rate_low", "segregationObservation.phenocopyRateLow"),
        ("LOC_SEG_NONSEG_AFF", "phenocopy_rate_low", "segregationObservation.phenocopyRateLow"),
        (
            "LOC_SEG_AD_UNAFF_WT",
            "age_matched_penetrance",
            "segregationObservation.ageMatchedPenetrance",
        ),
        (
            "LOC_SEG_NONSEG_UNAFF",
            "age_matched_penetrance",
            "segregationObservation.ageMatchedPenetrance",
        ),
    ],
)
def test_loc_seg_cells_gate_on_phenocopy_or_penetrance(cell: str, key: str, path: str):
    assert _paths(cell)[key] == ("gate", path)


def test_every_loc_seg_cell_has_one_of_the_two_gates():
    cells = [r for r in RULESETS.values() if r.parent == "svcv4:LOC_SEG:4.0"]
    for cell in cells:
        keys = set(_paths(cell.code))
        assert len(keys & {"phenocopy_rate_low", "age_matched_penetrance"}) == 1, cell.code


def test_loc_seg_points():
    params = _node("LOC_SEG").params
    assert params["seg_point_tiers"]["LOC_SEG_AR_UNAFF_NONBIAL"] == 0.4
    assert params["seg_point_tiers"]["LOC_SEG_XL_*"] == 1.0
    assert params["nonseg_flip"] == -4.0
    assert params["nonseg_flip_moi"] == ["AD", "AR-homozygous", "XLD", "XLR"]
    assert params["cap_max"] == 4.0


def test_non_segregation_ends_the_count():
    for code in ("LOC_SEG_NONSEG_AFF", "LOC_SEG_NONSEG_UNAFF"):
        assert "ends co-segregation counting" in _node(code).description


def test_pfd_description_covers_take_higher_and_mitochondrial():
    text = _node("PFD").description
    assert "MIS and SPL are both assessed and the higher total applies" in text
    assert "In the mitochondrial genome splicing and NMD do not apply" in text
