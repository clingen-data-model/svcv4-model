import duckdb

from tests.clinvar_gkm.conftest import manifest


def test_fixture_has_known_variants(fixture_release):
    ids = {
        row[0]
        for row in duckdb.sql(
            f"SELECT id FROM read_parquet('{fixture_release / 'variation.parquet'}')"
        ).fetchall()
    }
    for expected in ["clinvar:102882", "clinvar:458082", "clinvar:3068531", "clinvar:99021", "clinvar:596"]:
        assert expected in ids
    assert manifest(fixture_release)["release"] == "2026-12-08"
