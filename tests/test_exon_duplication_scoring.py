"""Tests for reference_score_exon_duplication (non-authoritative)."""

from __future__ import annotations

import pytest

from svcv4_model.case import GeneDiseaseValidity
from svcv4_model.exon_duplication import (
    ExonDuplicationAssessment,
    ExonDuplicationOutcome,
    ExonDuplicationPredictiveEvidence,
    ExpertAssignedCode,
    ExpertCode,
    Triplosensitivity,
)
from svcv4_model.informative import (
    InformativeVariant,
    InformativeVariantsEvidence,
    VariantClassification,
)
from svcv4_model.mechanism import ExonRelevance, GenccMechanism, MechanismExonRelevanceEvidence
from svcv4_model.pfd import PfdParentCode
from svcv4_model.scoring import reference_score_exon_duplication

MOD = GeneDiseaseValidity.MODERATE
B = VariantClassification.BENIGN
P = VariantClassification.PATHOGENIC


def _mer(mech: GenccMechanism, exon: ExonRelevance) -> MechanismExonRelevanceEvidence:
    return MechanismExonRelevanceEvidence(gencc_mechanism=mech, exon_relevance=exon)


def _inf(cls: VariantClassification, n: int) -> InformativeVariantsEvidence:
    return InformativeVariantsEvidence(
        variants=[InformativeVariant(id=f"v{i}", classification=cls) for i in range(n)]
    )


def _expert(*pairs: tuple[ExpertCode, float]) -> list[ExpertAssignedCode]:
    return [ExpertAssignedCode(code=c, points=p) for c, p in pairs]


def test_tandem_yellow_maximal() -> None:
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.TANDEM_NMD,
        parent_code=PfdParentCode.NUL,
        predictive=ExonDuplicationPredictiveEvidence(initial_points=6.0),
        mechanism_exon_relevance=_mer(GenccMechanism.ESTABLISHED, ExonRelevance.ALL),
        fxn_points=8.0,
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_code == "NUL"
    assert r.sub_code_points["PRD"] == 6.0
    assert r.sub_code_points["FXN"] == 8.0
    assert r.held_combined["PRD+FXN"] == 10.0  # 6+8 capped at +10


def test_upper_orange_held_9() -> None:
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.TANDEM_NO_NMD,
        predictive=ExonDuplicationPredictiveEvidence(initial_points=3.0),
        mechanism_exon_relevance=_mer(GenccMechanism.ESTABLISHED, ExonRelevance.ALL),
        fxn_points=8.0,
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_code == "CDS"
    assert r.sub_code_points["PRD"] == 3.0
    assert r.held_combined["PRD+FXN"] == 9.0  # 3+8 capped at +9


def test_gain_blue_fxn_is_na() -> None:
    # blue GAIN_NMD: FXN is NA -> fxn_points=8.0 is IGNORED; parent floors at -1 (PRD suppressed)
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.GAIN_NMD,
        fxn_points=8.0,  # must be ignored
        informative=_inf(B, 1),  # one benign -> INF -2.0
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_code == "NUL"
    assert "FXN" not in r.sub_code_points  # FXN NA, not consumed
    assert "PRD+FXN" not in r.held_combined  # no held combine on a gain path
    assert r.sub_code_points["INF"] == -2.0
    assert r.parent_total == -1.0  # cap(-2, [-1, 6]) -> -1.0 (proves parent_lo=-1)


def test_gain_blue_inf_ceiling_6() -> None:
    # blue: PRD +4 (Established x All) + a big positive INF -> parent clamps to +6
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.GAIN_NMD,
        predictive=ExonDuplicationPredictiveEvidence(initial_points=4.0),
        mechanism_exon_relevance=_mer(GenccMechanism.ESTABLISHED, ExonRelevance.ALL),
        informative=_inf(P, 6),  # +2 first P + 5x+1 = +7 -> capped to +6 by inf_hi=6
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.sub_code_points["PRD"] == 4.0
    assert r.sub_code_points["INF"] == 6.0  # +7 tally clamped by inf_hi=6
    assert r.parent_total == 6.0  # cap(4+6, [-1, 6]) -> 6.0


def test_violet_gain_no_nmd_floor() -> None:
    # violet GAIN_NO_NMD: CDS_, FXN-NA, parent floors at -1 (PRD suppressed, benign INF)
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.GAIN_NO_NMD,
        fxn_points=8.0,  # ignored (FXN NA)
        informative=_inf(B, 1),  # INF -2.0
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_code == "CDS"
    assert "FXN" not in r.sub_code_points
    assert r.parent_total == -1.0  # cap(-2, [-1, 6]) -> -1.0


# --- green: at least one breakpoint outside the CDS (October 2026 draft) ------------------- #


def test_outside_cds_is_expert_assigned_and_can_be_pathogenic() -> None:
    # SM 14 green path: no table; the analyst assigns codes and points. No 0.0 ceiling.
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS,
        expert_assigned=_expert((ExpertCode.SPL_PRD, 2.0), (ExpertCode.SPL_SPA, 3.0)),
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_code == "SPL"  # inferred: every code is in one family
    assert r.sub_code_points == {"SPL_PRD": 2.0, "SPL_SPA": 3.0}
    assert r.parent_total == 5.0
    assert any("expert" in p for p in r.provenance)


def test_outside_cds_uses_the_captured_parent_code_for_mixed_families() -> None:
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS,
        parent_code=PfdParentCode.CDS,
        expert_assigned=_expert((ExpertCode.CDS_PRD, 1.0), (ExpertCode.SPL_SPA, 1.0)),
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_code == "CDS"
    assert r.parent_total == 2.0


def test_outside_cds_mixed_families_without_parent_is_flagged() -> None:
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS,
        expert_assigned=_expert((ExpertCode.CDS_PRD, 1.0), (ExpertCode.SPL_SPA, 1.0)),
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_code is None
    assert any("parent_code" in p for p in r.provenance)


def test_outside_cds_without_expert_codes_is_nd() -> None:
    a = ExonDuplicationAssessment(prediction_outcome=ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS)
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.sub_code_points == {}
    assert r.parent_total is None


def test_outside_cds_parent_held_in_the_generic_range() -> None:
    a = ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS,
        expert_assigned=_expert((ExpertCode.CDS_PRD, 6.0), (ExpertCode.CDS_FXN, 8.0)),
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_total == 10.0


# --- whole-gene duplication (October 2026 draft) ------------------------------------------ #


def _whole_gene(
    triplo: Triplosensitivity | None, initial: float | None = None, **kw: object
) -> ExonDuplicationAssessment:
    return ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.WHOLE_GENE,
        predictive=ExonDuplicationPredictiveEvidence(
            whole_gene=True, triplosensitivity=triplo, initial_points=initial
        ),
        **kw,
    )


def test_whole_gene_no_triplo_evidence_is_zero() -> None:
    r = reference_score_exon_duplication(
        _whole_gene(Triplosensitivity.NO_EVIDENCE, 3.0), gene_disease_validity=MOD
    )
    assert r.parent_code == "CDS"
    assert r.sub_code_points["PRD"] == 0.0  # analyst points ignored: SM 14 says 0.0
    assert r.parent_total == 0.0


@pytest.mark.parametrize("initial", [-1.0, -2.5, -4.0])
def test_whole_gene_not_triplosensitive_is_analyst_assigned(initial: float) -> None:
    r = reference_score_exon_duplication(
        _whole_gene(Triplosensitivity.NOT_TRIPLOSENSITIVE, initial), gene_disease_validity=MOD
    )
    assert r.parent_code == "CDS"
    assert r.sub_code_points["PRD"] == initial
    assert r.parent_total == initial


@pytest.mark.parametrize(("initial", "held"), [(-6.0, -4.0), (0.0, -1.0), (2.0, -1.0)])
def test_whole_gene_not_triplosensitive_is_held_in_range(initial: float, held: float) -> None:
    r = reference_score_exon_duplication(
        _whole_gene(Triplosensitivity.NOT_TRIPLOSENSITIVE, initial), gene_disease_validity=MOD
    )
    assert r.sub_code_points["PRD"] == held
    assert any("-1.0 to -4.0" in p for p in r.provenance)


def test_whole_gene_not_triplosensitive_needs_points() -> None:
    r = reference_score_exon_duplication(
        _whole_gene(Triplosensitivity.NOT_TRIPLOSENSITIVE), gene_disease_validity=MOD
    )
    assert "PRD" not in r.sub_code_points


def test_whole_gene_takes_fxn_and_inf() -> None:
    r = reference_score_exon_duplication(
        _whole_gene(
            Triplosensitivity.NOT_TRIPLOSENSITIVE, -2.0, fxn_points=-1.0, informative=_inf(B, 1)
        ),
        gene_disease_validity=MOD,
    )
    assert r.sub_code_points == {"PRD": -2.0, "FXN": -1.0, "INF": -2.0}
    assert r.parent_total == -5.0


def test_whole_gene_known_triplosensitive_is_expert() -> None:
    a = _whole_gene(
        Triplosensitivity.KNOWN_TRIPLOSENSITIVE,
        expert_assigned=_expert((ExpertCode.CDS_PRD, 4.0)),
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.sub_code_points == {"CDS_PRD": 4.0}
    assert r.parent_total == 4.0


def test_outcome_derived_when_not_captured() -> None:
    a = ExonDuplicationAssessment(
        predictive=ExonDuplicationPredictiveEvidence(
            initial_points=6.0,
            molecularly_tandem=True,
            nmd_predicted=True,
            both_breakpoints_inside_cds=True,
        ),
        mechanism_exon_relevance=_mer(GenccMechanism.ESTABLISHED, ExonRelevance.ALL),
    )
    r = reference_score_exon_duplication(a, gene_disease_validity=MOD)
    assert r.parent_code == "NUL"
    assert r.sub_code_points["PRD"] == 6.0


def test_all_outcomes_score_without_error() -> None:
    for outcome in ExonDuplicationOutcome:
        r = reference_score_exon_duplication(
            ExonDuplicationAssessment(prediction_outcome=outcome), gene_disease_validity=MOD
        )
        assert r.parent_code in {"NUL", "CDS", None}


def test_empty_is_all_nd() -> None:
    r = reference_score_exon_duplication(ExonDuplicationAssessment(), gene_disease_validity=MOD)
    assert r.sub_code_points == {}
    assert r.parent_total is None


def test_cds_prd_range_holds_the_whole_gene_floor() -> None:
    # SM 14 whole-gene duplication (not triplosensitive) reaches CDS_PRD -4.0.
    from svcv4_model.assessment import ASSESSMENT_TYPES, RULESETS

    pattern = ASSESSMENT_TYPES[RULESETS["svcv4:CDS_PRD:4.0"].method_type]
    assert pattern.score_min is not None
    assert pattern.score_min <= -4.0
