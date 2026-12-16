"""Tests for reference_score_cln_dnv (SM 4 Table 3, non-authoritative)."""

from __future__ import annotations

import pytest

from svcv4_model.case import MOI, Case, Mde, PhenoSpecificity, TriState, Vbc, VbcRegion
from svcv4_model.scoring import reference_score_cln_dnv

SPEC = PhenoSpecificity.SPECIFIC
CONS = PhenoSpecificity.CONSISTENT
INC = PhenoSpecificity.INCONSISTENT


def _dnv(
    case: Case,
    moi: MOI = MOI.AD,
    *,
    rate: float | None = None,
    region: VbcRegion | None = None,
    is_biallelic: bool | None = None,
) -> float | None:
    return reference_score_cln_dnv(
        case,
        moi=moi,
        is_biallelic=is_biallelic,
        vbc=Vbc(region=region),
        mde=Mde(de_novo_rate_percent=rate),
    ).sub_code_points.get("CLN_DNV")


def _unconf(pheno: PhenoSpecificity) -> Case:
    return Case(pheno_specificity_for_mde=pheno, confirmed_parental_relationship=TriState.FALSE)


def _conf(pheno: PhenoSpecificity) -> Case:
    return Case(pheno_specificity_for_mde=pheno, confirmed_parental_relationship=TriState.TRUE)


def test_specific_mono_confirmed() -> None:
    r = reference_score_cln_dnv(_conf(SPEC), moi=MOI.AD)
    assert r.parent_code == "CLN"
    assert r.sub_code_points["CLN_DNV"] == 7.0
    assert r.parent_total == 7.0


def test_consistent_confirmed() -> None:
    assert _dnv(_conf(CONS)) == 4.0


@pytest.mark.parametrize("rate", [None, 0.0, 50.0, 100.0])
def test_confirmed_ignores_de_novo_rate(rate: float | None) -> None:
    # SM 4 Table 3: the confirmed column is +7.0 / +4.0 in every rate bin.
    assert _dnv(_conf(SPEC), rate=rate) == 7.0
    assert _dnv(_conf(CONS), rate=rate) == 4.0


# SM 4 Table 3 (November 2026 review version), unconfirmed parentage, binned by the MDE's overall
# de novo rate. The table's underlined ">" is ">=". Gaps between printed bands (49-50%, 9-10%) are
# closed by treating each lower edge as inclusive and each band as running up to the next edge.
@pytest.mark.parametrize(
    ("rate", "expected"),
    [
        (100.0, 6.0),
        (50.0, 6.0),
        (49.5, 4.0),
        (49.0, 4.0),
        (10.0, 4.0),
        (9.5, 3.0),
        (9.0, 3.0),
        (5.0, 3.0),
        (4.99, 0.0),
        (1.0, 0.0),
        (0.0, 0.0),
        (None, 0.0),
    ],
)
def test_specific_unconfirmed_rate_bins(rate: float | None, expected: float) -> None:
    assert _dnv(_unconf(SPEC), rate=rate) == expected


@pytest.mark.parametrize(
    ("rate", "expected"),
    [
        (100.0, 3.0),
        (50.0, 3.0),
        (49.5, 2.0),
        (10.0, 2.0),
        (9.99, 0.0),
        (9.0, 0.0),
        (5.0, 0.0),
        (0.0, 0.0),
        (None, 0.0),
    ],
)
def test_consistent_unconfirmed_rate_bins(rate: float | None, expected: float) -> None:
    assert _dnv(_unconf(CONS), rate=rate) == expected


def test_unconfirmed_rate_bin_is_in_provenance() -> None:
    r = reference_score_cln_dnv(_unconf(SPEC), moi=MOI.AD, mde=Mde(de_novo_rate_percent=60.0))
    assert any("de novo rate" in p for p in r.provenance)


def test_unconfirmed_without_mde_is_unknown_rate() -> None:
    # No MDE / no rate captured -> "unknown" bin -> 0.0 (recorded, not _ND).
    r = reference_score_cln_dnv(_unconf(SPEC), moi=MOI.AD)
    assert r.sub_code_points["CLN_DNV"] == 0.0


def test_recessive_unconfirmed_scores_zero() -> None:
    # SM 4: no evidence for an unconfirmed de novo in recessive disease, whatever the rate.
    assert _dnv(_unconf(CONS), MOI.AR, rate=90.0) == 0.0
    assert _dnv(_unconf(SPEC), MOI.AR, rate=90.0) == 0.0
    # XLR female (routed biallelic) -> same rule; XLR male (routed mono) keeps the rate bins.
    assert _dnv(_unconf(CONS), MOI.XLR, rate=90.0, is_biallelic=True) == 0.0
    assert _dnv(_unconf(CONS), MOI.XLR, rate=90.0, is_biallelic=False) == 3.0


def test_recessive_confirmed_uses_consistent_row() -> None:
    assert _dnv(_conf(SPEC), MOI.AR) == 4.0


def test_mitochondrial_is_not_applicable() -> None:
    # SM 4: de novo evidence is not used for mitochondrial MDEs.
    for case in (_conf(SPEC), _unconf(SPEC)):
        r = reference_score_cln_dnv(case, moi=MOI.MT, mde=Mde(de_novo_rate_percent=90.0))
        assert r.sub_code_points == {}
        assert r.parent_total is None
        assert any("mitochondrial" in p for p in r.provenance)


@pytest.mark.parametrize("pheno", [SPEC, CONS])
def test_non_coding_row(pheno: PhenoSpecificity) -> None:
    # SM 4 Table 3 non-coding row: confirmed at most +1.0, unconfirmed 0.0 (rate not consulted).
    assert _dnv(_conf(pheno), region=VbcRegion.NON_CODING) == 1.0
    assert _dnv(_unconf(pheno), region=VbcRegion.NON_CODING, rate=90.0) == 0.0


def test_coding_region_keeps_the_full_rows() -> None:
    assert _dnv(_conf(SPEC), region=VbcRegion.CODING) == 7.0
    assert _dnv(_unconf(SPEC), region=VbcRegion.CODING, rate=90.0) == 6.0


def test_non_coding_inconsistent_is_zero() -> None:
    assert _dnv(_conf(INC), region=VbcRegion.NON_CODING) == 0.0


def test_inconsistent_is_recorded_zero() -> None:
    c = Case(pheno_specificity_for_mde=INC, confirmed_parental_relationship=TriState.TRUE)
    r = reference_score_cln_dnv(c, moi=MOI.AD)
    assert r.sub_code_points["CLN_DNV"] == 0.0
    assert r.parent_total == 0.0


def test_biallelic_disorder_folds_specific_to_consistent() -> None:
    # SPECIFIC row is mono-only; AR/XLR disorders use the CONSISTENT row
    conf = Case(pheno_specificity_for_mde=SPEC, confirmed_parental_relationship=TriState.TRUE)
    assert _dnv(conf, moi=MOI.AR) == 4.0
    assert _dnv(conf, moi=MOI.XLR) == 4.0
    # non-recessive / unknown MOIs are mono -> keep the SPECIFIC +7 row
    assert _dnv(conf, moi=MOI.AD) == 7.0
    assert _dnv(conf, moi=MOI.XLD) == 7.0
    assert _dnv(conf, moi=MOI.SD) == 7.0
    assert reference_score_cln_dnv(conf, moi=None).sub_code_points["CLN_DNV"] == 7.0


def test_unconfirmed_when_parental_none_or_unknown() -> None:
    none_case = Case(pheno_specificity_for_mde=SPEC)  # confirmed_parental_relationship None
    unk = Case(pheno_specificity_for_mde=SPEC, confirmed_parental_relationship=TriState.UNKNOWN)
    assert _dnv(none_case, rate=60.0) == 6.0
    assert _dnv(unk, rate=60.0) == 6.0


def test_provenance_flags_region_unknown() -> None:
    # Region not captured -> the coding rows apply and provenance says so.
    r = reference_score_cln_dnv(_conf(SPEC), moi=MOI.AD)
    assert any("region" in p for p in r.provenance)


def test_nd_when_pheno_specificity_none() -> None:
    r = reference_score_cln_dnv(Case(), moi=MOI.AD)
    assert r.sub_code_points == {}
    assert r.parent_total is None
