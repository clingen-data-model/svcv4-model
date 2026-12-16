"""Tests for the SVCv4 Single/Multi-Exon Duplication/Gain (NUL_/CDS_) workflow model."""

from __future__ import annotations

import pytest

from svcv4_model.exon_duplication import (
    ExonDuplicationAssessment,
    ExonDuplicationOutcome,
    ExonDuplicationPredictiveEvidence,
    ExpertAssignedCode,
    ExpertCode,
)
from svcv4_model.functional import FunctionalAssayEvidence, ProteinFunctionalAssay
from svcv4_model.informative import (
    InformativeVariant,
    InformativeVariantsEvidence,
    VariantClassification,
)
from svcv4_model.mechanism import ExonRelevance, MechanismExonRelevanceEvidence
from svcv4_model.pfd import PfdParentCode


def _maximal_assessment() -> ExonDuplicationAssessment:
    return ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.TANDEM_NMD,
        parent_code=PfdParentCode.NUL,
        predictive=ExonDuplicationPredictiveEvidence(
            basis="Molecularly-proven tandem duplication; PTC >50 bp upstream (NMD)",
            initial_points=6.0,
            molecularly_tandem=True,
            nmd_predicted=True,
            both_breakpoints_in_cds=True,
            orf_fraction_duplicated=0.4,
            duplicated_domain_critical=False,
            adjusted_points=6.0,
        ),
        mechanism_exon_relevance=MechanismExonRelevanceEvidence(
            exon_relevance=ExonRelevance.ALL,
        ),
        functional=FunctionalAssayEvidence(protein_assays=[ProteinFunctionalAssay()]),
        informative=InformativeVariantsEvidence(
            variants=[
                InformativeVariant(
                    id="clinvar:VCV000000131",
                    classification=VariantClassification.PATHOGENIC,
                )
            ]
        ),
        prd_points=6.0,
        fxn_points=2.0,
        inf_points=1.0,
        prd_fxn_combined=8.0,
        parent_total=9.0,
    )


def _breakpoint_outside_cds_assessment() -> ExonDuplicationAssessment:
    """The green (BREAKPOINT_OUTSIDE_CDS) path: no table, analyst-assigned codes and points."""
    return ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.BREAKPOINT_OUTSIDE_CDS,
        parent_code=PfdParentCode.CDS,
        predictive=ExonDuplicationPredictiveEvidence(
            basis="Not proven tandem; one breakpoint in the 5' UTR",
            molecularly_tandem=False,
            both_breakpoints_in_cds=False,
        ),
        expert_assigned=[
            ExpertAssignedCode(code=ExpertCode.CDS_PRD, points=1.0, rationale="in-frame gain"),
            ExpertAssignedCode(code=ExpertCode.CDS_INF, points=-1.0),
        ],
        parent_total=0.0,
    )


def _tandem_no_nmd_assessment() -> ExonDuplicationAssessment:
    """The upper-orange (TANDEM_NO_NMD) branch: CDS_ with populated functional + held combined."""
    return ExonDuplicationAssessment(
        prediction_outcome=ExonDuplicationOutcome.TANDEM_NO_NMD,
        parent_code=PfdParentCode.CDS,
        predictive=ExonDuplicationPredictiveEvidence(
            basis="Tandem, in-frame elongation; >50% of ORF duplicated",
            initial_points=3.0,
            molecularly_tandem=True,
            nmd_predicted=False,
            both_breakpoints_in_cds=True,
            orf_fraction_duplicated=0.6,
            adjusted_points=3.0,
        ),
        mechanism_exon_relevance=MechanismExonRelevanceEvidence(
            exon_relevance=ExonRelevance.MOST,
        ),
        functional=FunctionalAssayEvidence(protein_assays=[ProteinFunctionalAssay()]),
        informative=InformativeVariantsEvidence(
            variants=[
                InformativeVariant(
                    id="clinvar:VCV000000133",
                    classification=VariantClassification.LIKELY_PATHOGENIC,
                )
            ]
        ),
        prd_points=3.0,
        fxn_points=2.0,
        inf_points=1.0,
        prd_fxn_combined=5.0,
        parent_total=6.0,
    )


def test_assessment_round_trips_json() -> None:
    original = _maximal_assessment()
    rehydrated = ExonDuplicationAssessment.model_validate(original.model_dump(mode="json"))
    assert rehydrated == original


def test_tandem_no_nmd_assessment_round_trips_json() -> None:
    original = _tandem_no_nmd_assessment()
    rehydrated = ExonDuplicationAssessment.model_validate(original.model_dump(mode="json"))
    assert rehydrated == original
    assert rehydrated.parent_code is PfdParentCode.CDS
    assert rehydrated.functional is not None
    assert rehydrated.prd_fxn_combined == 5.0


def test_breakpoint_outside_cds_assessment_round_trips_json() -> None:
    original = _breakpoint_outside_cds_assessment()
    rehydrated = ExonDuplicationAssessment.model_validate(original.model_dump(mode="json"))
    assert rehydrated == original
    assert rehydrated.parent_code is PfdParentCode.CDS
    assert [c.code for c in rehydrated.expert_assigned] == [ExpertCode.CDS_PRD, ExpertCode.CDS_INF]


def test_terminal_exon_outcomes_are_gone() -> None:
    # SM 14: a breakpoint outside the CDS sends tandem and gain alike to the green path
    names = {o.value for o in ExonDuplicationOutcome}
    assert "BREAKPOINT_OUTSIDE_CDS" in names
    assert not {"TANDEM_TERMINAL_EXON", "GAIN_TERMINAL_EXON"} & names


def test_assessment_is_permissive_when_empty() -> None:
    empty = ExonDuplicationAssessment()
    assert empty.prediction_outcome is None
    assert empty.parent_code is None
    assert empty.predictive is None
    assert empty.mechanism_exon_relevance is None
    assert empty.functional is None
    assert empty.informative is None
    assert empty.parent_total is None


def test_assessment_forbids_extra() -> None:
    with pytest.raises(ValueError):
        ExonDuplicationAssessment(not_a_field=1)


def test_predictive_forbids_extra() -> None:
    with pytest.raises(ValueError):
        ExonDuplicationPredictiveEvidence(not_a_field=1)


def test_prediction_outcome_values_round_trip() -> None:
    for outcome in ExonDuplicationOutcome:
        assert ExonDuplicationAssessment(prediction_outcome=outcome).prediction_outcome is outcome


def test_parent_code_accepts_nul_and_cds() -> None:
    for code in (PfdParentCode.NUL, PfdParentCode.CDS):
        assert ExonDuplicationAssessment(parent_code=code).parent_code is code


def test_importable_from_package_root() -> None:
    import svcv4_model

    for name in (
        "ExonDuplicationAssessment",
        "ExonDuplicationOutcome",
        "ExonDuplicationPredictiveEvidence",
        "ExpertAssignedCode",
        "ExpertCode",
    ):
        assert name in svcv4_model.__all__
