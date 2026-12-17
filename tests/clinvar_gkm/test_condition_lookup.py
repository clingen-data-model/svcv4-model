"""condition_lookup: candidate ClinVar trait ids for an MDE."""

from tests.clinvar_gkm.conftest import run_query

PAH = {"gene_symbol": "PAH", "mane_transcript": "NM_000277.3"}


def test_mondo_finds_trait(fixture_release):
    rows = run_query(
        "condition_lookup", {**PAH, "condition_query": "MONDO:0009861"}, fixture_release
    )
    hits = [r for r in rows if r["condition_id"] == "clinvar.trait:3795"]
    assert hits
    assert hits[0]["match_type"] == "mapping"
    assert hits[0]["scv_count_in_gene"] > 0
    assert "MONDO:0009861" in hits[0]["mondo_mappings"]


def test_name_search(fixture_release):
    rows = run_query(
        "condition_lookup", {**PAH, "condition_query": "phenylketonuria"}, fixture_release
    )
    assert "clinvar.trait:3795" in [r["condition_id"] for r in rows]
    counts = [r["scv_count_in_gene"] for r in rows]
    assert counts == sorted(counts, reverse=True)
