"""The gene working set built by setup.sql part 2: gv, gv_scv, gv_vcv, gv_rcv, gv_eligible."""

from tests.clinvar_gkm.conftest import run_sql

PAH = {
    "gene_symbol": "PAH",
    "mane_transcript": "NM_000277.3",
    "condition_ids": ["clinvar.trait:3795"],
    "vbc_hgvs": ["c.865G>A", "p.Gly289Arg"],
}
RS1 = {
    "gene_symbol": "RS1",
    "mane_transcript": "NM_000330.4",
    "condition_ids": ["clinvar.trait:6163"],
}


def gv_row(variation_id, params, release_dir):
    rows = run_sql(f"SELECT * FROM gv WHERE variation_id = '{variation_id}'", params, release_dir)
    assert len(rows) == 1, rows
    return rows[0]


def eligible(variation_id, params, release_dir):
    return run_sql(
        f"SELECT * FROM gv_eligible WHERE variation_id = '{variation_id}'", params, release_dir
    )


def test_gv_parses_positions(fixture_release):
    row = gv_row("clinvar:102882", PAH, fixture_release)
    assert row["hgvs_c"] == "c.865G>C"
    assert row["hgvs_p"] == "p.Gly289Arg"
    assert (row["c_pos"], row["c_offset"], row["codon"]) == (865, 0, 289)
    assert (row["ref_aa"], row["alt_aa"]) == ("Gly", "Arg")
    assert "missense_variant" in row["consequence"]


def test_gv_parses_intronic_offset(fixture_release):
    row = gv_row("clinvar:599", PAH, fixture_release)
    assert row["hgvs_c"] == "c.842+1G>A"
    assert (row["c_pos"], row["c_offset"], row["codon"]) == (842, 1, None)


def test_gv_matches_transcript_without_version(fixture_release):
    row = gv_row("clinvar:102882", {**PAH, "mane_transcript": "NM_000277.2"}, fixture_release)
    assert row["c_pos"] == 865
    assert row["transcript_version"] == "NM_000277.3"


def test_gv_keeps_variants_without_hgvs(fixture_release):
    missing = run_sql(
        "SELECT id FROM cv_variation WHERE name LIKE '%(PAH):%' "
        "AND id NOT IN (SELECT variation_id FROM gv)",
        PAH,
        fixture_release,
    )
    assert missing == []
    no_hgvs = run_sql("SELECT * FROM gv WHERE hgvs_c IS NULL", PAH, fixture_release)
    assert no_hgvs and all(r["transcript"] is None for r in no_hgvs)


def test_gv_one_row_per_transcript(fixture_release):
    params = {**PAH, "extra_transcripts": ["NM_001354304.2"]}
    rows = run_sql(
        "SELECT * FROM gv WHERE variation_id = 'clinvar:102882'", params, fixture_release
    )
    assert sorted(r["transcript"] for r in rows) == ["NM_000277", "NM_001354304"]


def test_strict_admits_expert_panel_only(fixture_release):
    for vid in ["clinvar:102882", "clinvar:458082"]:
        rows = eligible(vid, PAH, fixture_release)
        assert {r["admitted_by"] for r in rows if r["scv_stars"] >= 3} == {"svcv4_star_3_4"}
        assert {r["admitted_by"] for r in rows if r["scv_stars"] < 3} <= {None}
    rows = eligible("clinvar:3711572", PAH, fixture_release)
    assert rows and all(r["admitted_by"] is None for r in rows)
    assert {r["reviewStatus"] for r in rows} == {"1 star"}


def test_fallback_admits_concordant_rcv(fixture_release):
    rows = eligible("clinvar:3711572", {**PAH, "star_rule": "fallback"}, fixture_release)
    assert {r["admitted_by"] for r in rows} == {"fallback_concordant"}


def test_mentions_vbc_flags_circularity(fixture_release):
    rows = eligible("clinvar:102882", PAH, fixture_release)
    by_scv = {r["scv_id"]: r for r in rows}
    assert by_scv["SCV000886623.2"]["mentions_vbc"] is True


def test_mentions_vbc_null_without_hgvs(fixture_release):
    params = {k: v for k, v in PAH.items() if k != "vbc_hgvs"}
    rows = run_sql("SELECT DISTINCT mentions_vbc FROM gv_eligible", params, fixture_release)
    assert rows == [{"mentions_vbc": None}]


def test_condition_set_member_matches(fixture_release):
    # The fixture has no PAH SCV whose condition is a set, so this uses a real one from the RS1
    # working set: SCV004568917.3 (a CDKL5 variant overlapping RS1) is filed against the set
    # clinvar.traitset:10061, whose members are clinvar.trait:17019 and clinvar.trait:2108.
    sql = "SELECT * FROM gv_eligible WHERE scv_id = 'SCV004568917.3'"
    params = {**RS1, "condition_ids": ["clinvar.trait:2108"]}
    assert [r["condition_match"] for r in run_sql(sql, params, fixture_release)] == [True]


def test_other_condition_shown_not_admitted(fixture_release):
    # SCVs for a condition outside condition_ids stay visible, but are never admitted.
    params = {**PAH, "condition_ids": ["clinvar.trait:1"], "star_rule": "fallback"}
    rows = eligible("clinvar:102882", params, fixture_release)
    assert rows
    assert {r["condition_match"] for r in rows} == {False}
    assert {r["admitted_by"] for r in rows} == {None}


def test_predictive_evidence_only(fixture_release):
    rows = [r for r in eligible("clinvar:99021", RS1, fixture_release) if r["scv_stars"] >= 3]
    assert rows
    # The VCEP summary applies PVS1 and PM2_supporting; it names PS4 only as not met.
    assert all(r["predictiveEvidenceOnly"] is True for r in rows), [r["codes_met"] for r in rows]


def test_fallback_does_not_overrule_expert_panel(fixture_release):
    # PAH c.969+6T>A (clinvar:102916): the ClinGen PAH expert panel says VUS. Lab P/LP submissions
    # must not be admitted under fallback, since a 3-4 star submission exists for the condition.
    rows = eligible("clinvar:102916", {**PAH, "star_rule": "fallback"}, fixture_release)
    lab_plp = [r for r in rows if r["classification"] in ("P", "LP")]
    assert lab_plp
    assert {r["admitted_by"] for r in lab_plp} == {None}


def test_fallback_keeps_submission_classification(fixture_release):
    rows = eligible("clinvar:3711572", {**PAH, "star_rule": "fallback"}, fixture_release)
    columns = run_sql("DESCRIBE gv_eligible", PAH, fixture_release)
    assert "classification_1" not in [c["column_name"] for c in columns]
    assert {r["classification"] for r in rows} == {"P"}


def test_fallback_needs_criteria_provided_submission(fixture_release):
    rows = run_sql(
        "SELECT * FROM gv_eligible WHERE admitted_by = 'fallback_concordant'",
        {**PAH, "star_rule": "fallback"},
        fixture_release,
    )
    assert rows and all(1 <= r["scv_stars"] <= 2 for r in rows)


def test_setup_survives_duplicate_gene_symbol(fixture_release, tmp_path):
    # Some symbols (e.g. BTBD8) have two rows in gene.parquet.
    import duckdb

    for f in fixture_release.iterdir():
        if f.name != "gene.parquet":
            (tmp_path / f.name).symlink_to(f)
    src, dst = fixture_release / "gene.parquet", tmp_path / "gene.parquet"
    duckdb.sql(
        f"COPY (SELECT * FROM '{src}' UNION ALL "
        f"SELECT * REPLACE ('ncbigene:999' AS id) FROM '{src}' WHERE name = 'PAH') TO '{dst}'"
    )
    assert gv_row("clinvar:102882", PAH, tmp_path)["c_pos"] == 865


def test_transcript_version_reported(fixture_release):
    from tests.clinvar_gkm.conftest import run_query

    params = {**PAH, "mane_transcript": "NM_000277.2", "codon": 289, "vbc_alt_aa": "Arg"}
    rows = run_query("inf_same_codon", params, fixture_release)
    assert rows and {r["transcript_version"] for r in rows} == {"NM_000277.3"}
