"""Tests for the SM 4 Table 1 cancer-hotspot row (November 2026 review version, non-authoritative).

VBC reported >= 10 times in a cancer hotspot database: +2.0; 2-9 times: +1.0. The row is scored
once per VBC (not per proband) and joins the CLN_AFF cross-proband sum.
"""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from svcv4_model.case import MOI, Case, CaseTesting, PhenoSpecificity, TriState, Vbc
from svcv4_model.mechanism import ExonRelevance
from svcv4_model.scoring import (
    reference_aggregate_cln_cases,
    reference_score_cln_aff_hotspot,
    reference_score_cln_proband,
)


def _hot(count: int | None, **kw: object) -> float | None:
    vbc = Vbc(cancer_hotspot_report_count=count, **kw)
    return reference_score_cln_aff_hotspot(vbc, moi=MOI.AD).sub_code_points.get("CLN_AFF")


@pytest.mark.parametrize(
    ("count", "expected"),
    [(100, 2.0), (10, 2.0), (9, 1.0), (2, 1.0)],
)
def test_hotspot_bins(count: int, expected: float) -> None:
    assert _hot(count) == expected


@pytest.mark.parametrize("count", [None, 0, 1])
def test_below_two_reports_has_no_row(count: int | None) -> None:
    r = reference_score_cln_aff_hotspot(Vbc(cancer_hotspot_report_count=count), moi=MOI.AD)
    assert r.sub_code_points == {}
    assert r.parent_total is None


def test_no_vbc_is_nd() -> None:
    r = reference_score_cln_aff_hotspot(None, moi=MOI.AD)
    assert r.sub_code_points == {}


def test_hotspot_obeys_the_transcript_gate() -> None:
    assert _hot(12, exon_in_relevant_transcripts=ExonRelevance.MOST) == 1.0
    assert _hot(12, exon_in_relevant_transcripts=ExonRelevance.FEW) == 0.0


def test_hotspot_is_table_1_only() -> None:
    # Table 1 is the monoallelic table; an AR MDE has no hotspot row.
    r = reference_score_cln_aff_hotspot(Vbc(cancer_hotspot_report_count=12), moi=MOI.AR)
    assert r.sub_code_points == {}
    assert any("Table 1" in p for p in r.provenance)


def test_hotspot_provenance_flags_once_per_vbc() -> None:
    r = reference_score_cln_aff_hotspot(Vbc(cancer_hotspot_report_count=12), moi=MOI.AD)
    assert any("once per VBC" in p for p in r.provenance)


def test_hotspot_is_added_once_to_the_cross_proband_sum() -> None:
    thorough = CaseTesting(
        covers_all_genes_relevant_to_mde=TriState.TRUE,
        non_genetic_etiology_excluded=TriState.TRUE,
    )
    vbc = Vbc(cancer_hotspot_report_count=3)
    probands = [
        reference_score_cln_proband(
            Case(pheno_specificity_for_mde=PhenoSpecificity.SPECIFIC, testing=thorough),
            moi=MOI.AD,
            vbc=vbc,
        )
        for _ in range(2)
    ]
    # The per-proband combine does not add the hotspot row ...
    assert all(p.sub_code_points["CLN_AFF"] == 1.0 for p in probands)
    # ... the caller adds it once, as one more input to the cross-proband sum.
    total = reference_aggregate_cln_cases(
        [*probands, reference_score_cln_aff_hotspot(vbc, moi=MOI.AD)]
    )
    assert total.sub_code_points["CLN_AFF"] == 3.0


def test_hotspot_count_must_be_non_negative() -> None:
    with pytest.raises(ValidationError):
        Vbc(cancer_hotspot_report_count=-1)
