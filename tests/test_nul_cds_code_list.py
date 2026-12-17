"""NUL and CDS codes: ranges, initial-points tables, path caps and routing (SM 8-16)."""

from __future__ import annotations

import pytest

from svcv4_model import ASSESSMENT_TYPES, RULESETS, resolve
from svcv4_model.assessment import (
    PFD_ROUTE_CONDITIONS,
    PFD_ROUTE_MAP,
    routed_families,
)
from svcv4_model.config import (
    CDS_PRD_INIT_V4,
    NUL_PRD_INIT_V4,
    InitialPointsConfig,
    PathRow,
)


def _pattern(code: str):
    return ASSESSMENT_TYPES[resolve(f"svcv4:{code}:4.0").method_type]


def _range(code: str) -> tuple[float | None, float | None]:
    p = _pattern(code)
    return p.score_min, p.score_max


def test_prd_ranges_follow_table_3() -> None:
    assert _range("NUL_PRD") == (0.0, 10.0)  # +10 only for a whole-gene deletion
    assert _range("CDS_PRD") == (-4.0, 6.0)  # -4 only for a whole-gene duplication
    assert "whole-gene deletion" in resolve("svcv4:NUL_PRD:4.0").description
    assert "whole-gene duplication" in resolve("svcv4:CDS_PRD:4.0").description


def test_nul_and_cds_have_their_own_initial_points_patterns() -> None:
    assert _range("NUL_PRD_INIT") == (0.0, 10.0)
    assert _range("CDS_PRD_INIT") == (-4.0, 6.0)
    nul, cds = _pattern("NUL_PRD_INIT"), _pattern("CDS_PRD_INIT")
    assert nul.method_type != cds.method_type
    # REG and NCG keep the shared pattern
    for code in ("REG_PRD_INIT", "NCG_PRD_INIT"):
        assert _pattern(code).method_type == "initial-points-by-path-assessment"
        assert _range(code) == (-1.0, 6.0)


def test_unused_spectrum_patterns_are_gone() -> None:
    for gone in (
        "protein-impact-spectrum-assessment",
        "alt-start-impact-spectrum-assessment",
        "alt-start-rescue-assessment",
        "molecular-mechanism-spectrum-assessment",
    ):
        assert gone not in ASSESSMENT_TYPES
    used = {r.method_type for r in RULESETS.values()}
    assert {m for m, p in ASSESSMENT_TYPES.items() if p.group == "initial"} <= used


def test_initial_points_patterns_read_the_table_inputs() -> None:
    nul = {di.key: di.path for di in _pattern("NUL_PRD_INIT").data_items}
    cds = {di.key: di.path for di in _pattern("CDS_PRD_INIT").data_items}
    assert nul["workflow_path"] == cds["workflow_path"]
    assert nul["non_stop_decay_predicted"] == "proteinConsequencePrediction.nonStopDecayPredicted"
    assert cds["protein_fraction_altered"] == "proteinConsequencePrediction.proteinFractionAltered"
    assert cds["repeat_polymorphic"] == "simpleSequenceRepeat.polymorphicInControls"
    assert cds["indel_prediction_score"] == "inSilicoPrediction.score"
    assert cds["indel_prediction_band"] == "inSilicoPrediction.band"
    assert cds["indel_predictor_calibration"] == "inSilicoPrediction.calibration"
    assert nul["ptc_distance_to_last_junction"] == (
        "proteinConsequencePrediction.ptcDistanceToLastJunction"
    )
    assert cds["triplosensitivity"] == "proteinConsequencePrediction.triplosensitivity"


def test_nul_path_tables_are_one_fixed_award_per_path() -> None:
    cfg = InitialPointsConfig.model_validate(resolve("svcv4:NUL_PRD_INIT:4.0").params)
    assert cfg == NUL_PRD_INIT_V4
    awards = {path: [r.points for r in rows] for path, rows in cfg.path_tables.items()}
    assert awards == {
        "nonsense.yellow": [6.0],
        "frameshift.yellow": [6.0],
        "frameshift.nsd": [4.0],
        "exon_deletion.whole_gene": [10.0],
        "noncoding_gene.whole_gene": [10.0],
        "exon_deletion.orange": [6.0],
        "exon_deletion.green": [6.0],
        "exon_duplication.yellow": [6.0],
        "exon_duplication.blue": [4.0],
        "start_lost.yellow": [6.0],
        "stop_lost.yellow": [4.0],
    }
    assert cfg.indel_predictor is None


def test_cds_path_tables_are_ordered_first_row_that_applies() -> None:
    cfg = InitialPointsConfig.model_validate(resolve("svcv4:CDS_PRD_INIT:4.0").params)
    assert cfg == CDS_PRD_INIT_V4
    pts = {path: [r.points for r in rows] for path, rows in cfg.path_tables.items()}
    assert pts["nonsense.orange"] == [-1.0, 6.0, 4.0, 2.0, 0.0]
    assert pts["frameshift.violet"] == [6.0, 4.0, 2.0, 0.0]
    assert pts["stop_lost.orange"] == [4.0, 3.0, 2.0, 0.0]
    assert pts["inframe_indel.repeat"] == [0.0, -1.0]
    assert pts["inframe_indel.non_repeat"] == [6.0, 4.0, 2.0, 1.0, 0.0, -1.0]
    assert pts["exon_duplication.upper_orange"] == [3.0, 2.0, 1.0, 0.0]
    assert pts["exon_duplication.violet"] == [2.0, 1.0, 0.0, 0.0]
    # rows sent to the authors (SM 13 violet and grey) keep the current values
    assert pts["exon_deletion.violet"] == [6.0, 4.0, 2.0, 0.0]
    assert pts["exon_deletion.grey"] == [-1.0]
    whole = cfg.path_tables["exon_duplication.whole_gene"]
    assert (whole[0].points_min, whole[0].points_max) == (-4.0, -1.0)
    assert whole[-1].expert
    lo, hi = cfg.span()
    assert (lo, hi) == (-4.0, 6.0)


def test_cds_indel_predictor() -> None:
    ip = CDS_PRD_INIT_V4.indel_predictor
    assert ip is not None
    assert len(ip.selectable_tools) == 9 and "MutPred-Indel" in ip.selectable_tools
    assert ip.calibrated_max == 2.0
    assert ip.uncalibrated_points == {"damaging": 1.0, "indeterminate_or_none": 0.0, "benign": -1.0}


def test_path_row_needs_exactly_one_kind_of_value() -> None:
    PathRow(when="x", points=1.0)
    PathRow(when="x", points_min=-4.0, points_max=-1.0)
    PathRow(when="x", expert=True)
    for bad in (
        {},
        {"points": 1.0, "expert": True},
        {"points_min": -1.0},
        {"points": 1.0, "points_min": 0.0, "points_max": 1.0},
        {"points_min": 1.0, "points_max": -1.0},
    ):
        with pytest.raises(ValueError):
            PathRow(when="x", **bad)


def test_prd_path_caps() -> None:
    nul = resolve("svcv4:NUL_PRD:4.0").params["path_caps"]
    cds = resolve("svcv4:CDS_PRD:4.0").params["path_caps"]
    for path in ("frameshift.nsd", "exon_duplication.blue", "stop_lost.yellow"):
        assert nul[path] == (0.0, 4.0)
    assert cds["inframe_indel.repeat"] == (-1.0, 0.0)
    assert cds["exon_duplication.upper_orange"] == (0.0, 3.0)
    assert cds["exon_duplication.violet"] == (0.0, 2.0)
    assert cds["frameshift.extension"] == (0.0, 4.0)
    assert cds["stop_lost.orange"] == (0.0, 4.0)
    # every capped path has a table
    assert set(nul) <= set(NUL_PRD_INIT_V4.path_tables)
    assert set(cds) <= set(CDS_PRD_INIT_V4.path_tables)


def test_conditional_routes() -> None:
    assert set(PFD_ROUTE_CONDITIONS) <= set(PFD_ROUTE_MAP)
    for entry, fams in PFD_ROUTE_CONDITIONS.items():
        assert set(fams) <= set(PFD_ROUTE_MAP[entry])
    assert routed_families("in-frame indel", {"spliceImpactPredicted": "unlikely"}) == ["CDS"]
    assert routed_families("in-frame indel", {"spliceImpactPredicted": "likely"}) == [
        "CDS",
        "SPL",
    ]
    assert routed_families("exon duplication", {"bothBreakpointsInCds": True}) == ["NUL", "CDS"]
    assert routed_families("exon duplication", {"bothBreakpointsInCds": False}) == [
        "NUL",
        "CDS",
        "SPL",
    ]
    assert routed_families("missense", {"spliceImpactPredicted": "unlikely"}) == ["MIS", "SPL"]


def test_pfd_description_states_the_selection_rules() -> None:
    d = resolve("svcv4:PFD:4.0").description
    assert "in-frame indel" in d
    assert "never summed" in d
    assert "breakpoint outside the CDS" in d
