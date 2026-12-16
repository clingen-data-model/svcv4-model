"""Tests for the SM 4 Tables 1-3 transcript gate (November 2026 review version, non-authoritative).

Points are assigned only when the exon(s) containing the VBC are in **all** clinically relevant
transcripts, and are halved when the exon is in **most** of them. Any other presence means the
row does not apply: the code scores 0.0, with provenance.
"""

from __future__ import annotations

import pytest

from svcv4_model.case import (
    MOI,
    Case,
    CaseRelative,
    CaseTesting,
    PhenoSpecificity,
    TriState,
    Vbc,
    Zygosity,
)
from svcv4_model.mechanism import ExonRelevance
from svcv4_model.scoring import (
    reference_score_cln_aff_biallelic,
    reference_score_cln_aff_mono,
    reference_score_cln_dnv,
    reference_score_cln_proband,
)

SPEC = PhenoSpecificity.SPECIFIC
_THOROUGH = CaseTesting(
    covers_all_genes_relevant_to_mde=TriState.TRUE,
    non_genetic_etiology_excluded=TriState.TRUE,
)
_PARENTS = [
    CaseRelative(parent_of_proband=TriState.TRUE, vbc_exists=TriState.FALSE),
    CaseRelative(parent_of_proband=TriState.TRUE, vbc_exists=TriState.FALSE),
]


def _vbc(presence: ExonRelevance | None) -> Vbc:
    return Vbc(exon_in_relevant_transcripts=presence)


def _mono() -> Case:
    return Case(pheno_specificity_for_mde=SPEC, testing=_THOROUGH)


def _hom() -> Case:
    return Case(pheno_specificity_for_mde=SPEC, testing=_THOROUGH, vbc_zygosity=Zygosity.HOM)


def _dnv_case() -> Case:
    return Case(pheno_specificity_for_mde=SPEC, confirmed_parental_relationship=TriState.TRUE)


@pytest.mark.parametrize(
    ("presence", "factor"),
    [(None, 1.0), (ExonRelevance.ALL, 1.0), (ExonRelevance.MOST, 0.5), (ExonRelevance.FEW, 0.0)],
)
def test_gate_on_table_1(presence: ExonRelevance | None, factor: float) -> None:
    r = reference_score_cln_aff_mono(_mono(), moi=MOI.AD, vbc=_vbc(presence))
    assert r.sub_code_points["CLN_AFF"] == pytest.approx(1.0 * factor)
    assert r.parent_total == pytest.approx(1.0 * factor)


@pytest.mark.parametrize(
    ("presence", "factor"),
    [(None, 1.0), (ExonRelevance.ALL, 1.0), (ExonRelevance.MOST, 0.5), (ExonRelevance.FEW, 0.0)],
)
def test_gate_on_table_2(presence: ExonRelevance | None, factor: float) -> None:
    r = reference_score_cln_aff_biallelic(_hom(), moi=MOI.AR, vbc=_vbc(presence))
    assert r.sub_code_points["CLN_AFF"] == pytest.approx(1.0 * factor)


@pytest.mark.parametrize(
    ("presence", "factor"),
    [(None, 1.0), (ExonRelevance.ALL, 1.0), (ExonRelevance.MOST, 0.5), (ExonRelevance.FEW, 0.0)],
)
def test_gate_on_table_3(presence: ExonRelevance | None, factor: float) -> None:
    r = reference_score_cln_dnv(_dnv_case(), moi=MOI.AD, vbc=_vbc(presence))
    assert r.sub_code_points["CLN_DNV"] == pytest.approx(7.0 * factor)


def test_most_halves_the_smallest_cell() -> None:
    cons_limited = Case(pheno_specificity_for_mde=PhenoSpecificity.CONSISTENT)
    r = reference_score_cln_aff_mono(cons_limited, moi=MOI.AD, vbc=_vbc(ExonRelevance.MOST))
    assert r.sub_code_points["CLN_AFF"] == pytest.approx(0.125)


def test_gate_provenance() -> None:
    most = reference_score_cln_aff_mono(_mono(), moi=MOI.AD, vbc=_vbc(ExonRelevance.MOST))
    few = reference_score_cln_aff_mono(_mono(), moi=MOI.AD, vbc=_vbc(ExonRelevance.FEW))
    unknown = reference_score_cln_aff_mono(_mono(), moi=MOI.AD)
    assert any("x0.5" in p for p in most.provenance)
    assert any("does not apply" in p for p in few.provenance)
    assert any("not captured" in p for p in unknown.provenance)


def test_gate_flows_through_the_proband_combine() -> None:
    case = Case(
        pheno_specificity_for_mde=SPEC,
        testing=_THOROUGH,
        relatives=_PARENTS,
        confirmed_parental_relationship=TriState.TRUE,
    )
    r = reference_score_cln_proband(case, moi=MOI.AD, vbc=_vbc(ExonRelevance.MOST))
    assert r.sub_code_points["CLN_AFF"] == pytest.approx(0.5)
    assert r.sub_code_points["CLN_DNV"] == pytest.approx(3.5)


def test_gated_out_aff_blocks_dnv() -> None:
    # CLN_DNV needs a proband with positive CLN_AFF points; a gated-out row scores 0.0.
    case = Case(
        pheno_specificity_for_mde=SPEC,
        testing=_THOROUGH,
        relatives=_PARENTS,
        confirmed_parental_relationship=TriState.TRUE,
    )
    r = reference_score_cln_proband(case, moi=MOI.AD, vbc=_vbc(ExonRelevance.FEW))
    assert r.sub_code_points["CLN_AFF"] == 0.0
    assert "CLN_DNV" not in r.sub_code_points
