"""classified_variant_summary and gene_plp_list."""

from tests.clinvar_gkm.conftest import run_query, run_sql

PAH = {
    "gene_symbol": "PAH",
    "mane_transcript": "NM_000277.3",
    "condition_ids": ["clinvar.trait:3795"],
}


def test_summary_codon_289(fixture_release):
    params = {**PAH, "ranges": [{"label": "c289", "c_start": 865, "c_end": 867}]}
    rows = run_query("classified_variant_summary", params, fixture_release)
    assert [r["label"] for r in rows] == ["c289"]
    assert rows[0]["eligible_plp"] == 2
    assert rows[0]["all_plp"] >= 2


def test_summary_buckets_add_up(fixture_release):
    ranges = [
        {"label": "exon 7", "c_start": 707, "c_end": 842},
        {"label": "exon 8", "c_start": 843, "c_end": 912},
    ]
    rows = run_query("classified_variant_summary", {**PAH, "ranges": ranges}, fixture_release)
    assert [r["label"] for r in rows] == ["exon 7", "exon 8"]
    for row, rng in zip(rows, ranges, strict=True):
        total = run_sql(
            "SELECT count(DISTINCT variation_id) AS n FROM gv "
            f"WHERE transcript = 'NM_000277' AND c_offset = 0 "
            f"AND c_pos BETWEEN {rng['c_start']} AND {rng['c_end']}",
            PAH,
            fixture_release,
        )[0]["n"]
        buckets = ["all_plp", "all_plp_conflicting", "all_vus", "all_blb", "all_flagged_only"]
        assert sum(row[b] for b in buckets) <= total
        assert row["variants_in_range"] == total


def test_summary_consequence_filter(fixture_release):
    ranges = [{"label": "exon 7", "c_start": 707, "c_end": 842}]
    every = run_query("classified_variant_summary", {**PAH, "ranges": ranges}, fixture_release)
    ptc = run_query(
        "classified_variant_summary",
        {**PAH, "ranges": ranges, "consequence_filter": "ptc"},
        fixture_release,
    )
    assert ptc[0]["variants_in_range"] < every[0]["variants_in_range"]


def test_gene_plp_list_pah(fixture_release):
    rows = run_query("gene_plp_list", PAH, fixture_release)
    ids = [r["variation_id"] for r in rows]
    assert {"clinvar:102882", "clinvar:458082"} <= set(ids)
    assert len(ids) == len(set(ids))
    assert {r["classification"] for r in rows} <= {"P", "LP"}
    assert all(r["vrs_allele_id"] is None or r["vrs_allele_id"].startswith("ga4gh:") for r in rows)
