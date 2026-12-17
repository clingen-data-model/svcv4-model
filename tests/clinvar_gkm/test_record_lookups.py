"""vbc_record and case_variant_lookup."""

from tests.clinvar_gkm.conftest import run_query

PAH = {"gene_symbol": "PAH", "mane_transcript": "NM_000277.3"}


def test_vbc_record_pah(fixture_release):
    rows = run_query("vbc_record", {**PAH, "vbc_clinvar_id": "clinvar:458082"}, fixture_release)
    by_scv = {r["scv_id"]: r for r in rows}
    row = by_scv["SCV001448292.1"]
    assert row["reviewStatus"] == "3 stars"
    assert row["vcv_classification"] == "Pathogenic"
    assert row["vcv_conflicting"] is False


def test_vbc_record_by_hgvs(fixture_release):
    params = {**PAH, "vbc_hgvs": ["NM_000277.3:c.865G>A", "c.865G>A", "p.Gly289Arg"]}
    rows = run_query("vbc_record", params, fixture_release)
    assert {r["variation_id"] for r in rows} == {"clinvar:458082"}


def test_vbc_record_absent(fixture_release):
    rows = run_query("vbc_record", {**PAH, "vbc_clinvar_id": "clinvar:999999999"}, fixture_release)
    assert rows == []


def test_vbc_record_new_vbc_without_id_or_hgvs(fixture_release):
    assert run_query("vbc_record", PAH, fixture_release) == []


def test_case_lookup_pah(fixture_release):
    params = {"case_variant_ids": ["clinvar:596", "clinvar:554011"], "vbc_hgvs": ["c.865G>A"]}
    rows = run_query("case_variant_lookup", params, fixture_release)
    assert {r["variation_id"] for r in rows} == {"clinvar:596", "clinvar:554011"}
    assert all(r["mentions_vbc"] is not None for r in rows if r["summary"])
    assert "cites_same_residue" in rows[0]


def test_case_lookup_full(full_release):
    ids = ["clinvar:4709965", "clinvar:251436", "clinvar:48342", "clinvar:506273", "clinvar:89352"]
    rows = run_query("case_variant_lookup", {"case_variant_ids": ids}, full_release)
    assert {r["variation_id"] for r in rows} == set(ids)


def test_vbc_record_no_mane(full_release):
    rows = run_query("vbc_record", {"vbc_clinvar_id": "clinvar:177859"}, full_release)
    assert rows and {r["variation_id"] for r in rows} == {"clinvar:177859"}
