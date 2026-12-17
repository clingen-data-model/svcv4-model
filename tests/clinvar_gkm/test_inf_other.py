"""inf_stop_lost, inf_cnv_overlap and the ext_length macro."""

import pytest

from tests.clinvar_gkm.conftest import query_columns, run_query, run_sql

PAH = {
    "gene_symbol": "PAH",
    "mane_transcript": "NM_000277.3",
    "condition_ids": ["clinvar.trait:3795"],
}


@pytest.mark.parametrize(
    "hgvs_p,expected",
    [("p.Ter481GlnextTer12", 12), ("p.*481Glnext*?", None), ("p.Ter453Trpext*21", 21)],
)
def test_ext_length(fixture_release, hgvs_p, expected):
    rows = run_sql(f"SELECT ext_length('{hgvs_p}') AS n", {}, fixture_release)
    assert rows[0]["n"] == expected


def test_stop_lost_columns(fixture_release):
    names = query_columns("inf_stop_lost", PAH, fixture_release)
    for name in [
        "variation_id",
        "scv_id",
        "position",
        "aminoAcid",
        "extension_length",
        "consequence",
        "classification",
        "reviewStatus",
        "admitted_by",
        "condition_match",
    ]:
        assert name in names
    rows = run_query("inf_stop_lost", PAH, fixture_release)
    assert all("stop_lost" in r["consequence"] for r in rows)


def test_pah_cnv_overlap(fixture_release):
    # PAH on GRCh38: NC_000012.12:102,836,889-102,958,441 (NCBI Gene 5053), 1-based inclusive.
    params = {
        **PAH,
        "grch38_chrom": "NC_000012.12",
        "grch38_start": 102836889,
        "grch38_end": 102958441,
        "cnv_direction": "loss",
    }
    rows = run_query("inf_cnv_overlap", params, fixture_release)
    assert any(r["variation_id"] == "clinvar:1327563" for r in rows)
    assert all("ncbigene:5053" in r["genes_overlapped"] for r in rows if r["genes_overlapped"])
    assert all(r["overlap_start"] <= r["overlap_end"] for r in rows)
    assert not any("gain" in r["variation_type"].lower() for r in rows)
    assert all(r["length"] >= 50 for r in rows)
    small = run_query("inf_cnv_overlap", {**params, "min_length": 1}, fixture_release)
    assert len(small) > len(rows)
