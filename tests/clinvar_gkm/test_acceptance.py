"""Acceptance: the informative variants the practice bundles list, found by the queries.

Each listed variant must appear in the output of the named query, run with the parameters in
examples/<slug>.sql. The five the bundles mark as not counted must appear with the flag that
explains why (F8 x1, MECP2 x2, RUNX1 x2); the rest are the 18 the bundles count.
"""

import pytest

from tests.clinvar_gkm.conftest import run_example


def rows_for(rows, variation_id):
    return [r for r in rows if r["variation_id"] == f"clinvar:{variation_id}"]


CASES = [
    ("v7-pah", "inf_same_codon", [102882]),
    ("v22-f8", "inf_same_codon", [3358854, 3775065, 3775067]),
    ("v19-tp53", "inf_same_codon", [376615]),
    ("v16-dysf", "inf_same_codon", [2885593]),
    ("v4-hnf4a", "inf_in_range", [3068531, 1457657, 450787]),
    ("v29-rs1", "inf_in_range", [4279570, 99020, 99021]),
    ("v3-foxg1", "inf_in_range", [487321, 167090]),
    ("v13-aipl1", "inf_in_range", [99789]),
    ("v28-pten", "inf_in_range", [220416]),
    ("v9-runx1", "inf_in_range", [2028205, 1349747]),
    ("v24-mecp2", "inf_in_range", [1076937, 1006548]),
    ("v2-atm", "inf_splice_site", [371636]),
    ("v6-nf1", "inf_splice_site", [651126, 1042357]),
]


@pytest.mark.parametrize("slug,query,expected", CASES, ids=[c[0] for c in CASES])
def test_bundle_variants_found(full_release, slug, query, expected):
    rows = run_example(slug, query, full_release)
    found = {r["variation_id"] for r in rows}
    assert {f"clinvar:{v}" for v in expected} <= found


def test_counted_total():
    assert sum(len(c[2]) for c in CASES) == 23


def test_pah_summary_names_the_vbc(full_release):
    rows = rows_for(run_example("v7-pah", "inf_same_codon", full_release), 102882)
    assert any(r["scv_id"] == "SCV000886623.2" and r["mentions_vbc"] for r in rows)


def test_f8_trp_is_other(full_release):
    rows = rows_for(run_example("v22-f8", "inf_same_codon", full_release), 3775067)
    assert {r["suggested_leaf"] for r in rows} == {"MIS_INF_OTHER"}


def test_dysf_same_residue_circularity(full_release):
    rows = rows_for(run_example("v16-dysf", "inf_same_codon", full_release), 2885593)
    assert rows
    assert {r["admitted_by"] for r in rows} == {None}
    assert {r["cites_same_residue"] for r in rows} == {True}
    assert {r["mentions_vbc"] for r in rows} == {False}
    assert {r["suggested_leaf"] for r in rows} == {"MIS_INF_OTHER"}


def test_runx1_predictive_only(full_release):
    rows = run_example("v9-runx1", "inf_in_range", full_release)
    for vid in (2028205, 1349747):
        lp = [r for r in rows_for(rows, vid) if r["admitted_by"] and r["classification"] == "LP"]
        assert lp and {r["predictiveEvidenceOnly"] for r in lp} == {True}


@pytest.mark.parametrize("star_rule", ["strict", "fallback"])
def test_mecp2_other_condition(full_release, star_rule):
    rows = run_example("v24-mecp2", "inf_in_range", full_release, star_rule=star_rule)
    for vid in (1076937, 1006548):
        hits = rows_for(rows, vid)
        assert hits and {r["admitted_by"] for r in hits} == {None}
        assert {r["condition_match"] for r in hits} == {False}


def test_nf1_admitted_only_under_fallback(full_release):
    strict = run_example("v6-nf1", "inf_splice_site", full_release)
    fallback = run_example("v6-nf1", "inf_splice_site", full_release, star_rule="fallback")
    for vid in (651126, 1042357):
        assert {r["admitted_by"] for r in rows_for(strict, vid)} == {None}
        assert "fallback_concordant" in {r["admitted_by"] for r in rows_for(fallback, vid)}
