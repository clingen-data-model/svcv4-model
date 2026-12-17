"""inf_in_range and inf_splice_site.

Exon bounds are c. coordinates from the NCBI RefSeq records for each transcript (exon features
converted against the CDS start); the examples/<slug>.sql files carry the same values.
"""

from tests.clinvar_gkm.conftest import run_query


def ids(rows):
    return {r["variation_id"] for r in rows}


def range_params(gene, mane, condition, c_start, c_end, consequence_filter, **extra):
    return {
        "gene_symbol": gene,
        "mane_transcript": mane,
        "condition_ids": [condition],
        "c_start": c_start,
        "c_end": c_end,
        "consequence_filter": consequence_filter,
        **extra,
    }


def test_hnf4a_exon4_ptc(fixture_release):
    # NM_175914.5 exon 4: c.320..c.426
    params = range_params("HNF4A", "NM_175914.5", "clinvar.trait:37052", 320, 426, "ptc")
    rows = run_query("inf_in_range", {**params, "vbc_hgvs": ["c.421del"]}, fixture_release)
    assert {"clinvar:3068531", "clinvar:1457657", "clinvar:450787"} <= ids(rows)
    assert all({"stop_gained", "frameshift_variant"} & set(r["consequence"]) for r in rows)


def test_rs1_exon2_ptc(fixture_release):
    # NM_000330.4 exon 2: c.53..c.78
    params = range_params("RS1", "NM_000330.4", "clinvar.trait:6163", 53, 78, "ptc")
    rows = run_query("inf_in_range", params, fixture_release)
    assert {"clinvar:4279570", "clinvar:99020", "clinvar:99021"} <= ids(rows)


def test_in_range_drops_intronic_by_default(fixture_release):
    params = range_params("PAH", "NM_000277.3", "clinvar.trait:3795", 700, 900, "any")
    rows = run_query("inf_in_range", params, fixture_release)
    assert rows and all(r["c_offset"] == 0 for r in rows)
    with_introns = run_query("inf_in_range", {**params, "include_intronic": True}, fixture_release)
    assert any(r["c_offset"] != 0 for r in with_introns)


def test_nf1_same_base(full_release):
    # NM_001042492.3 exon 26 ends at c.3496
    params = {
        "gene_symbol": "NF1",
        "mane_transcript": "NM_001042492.3",
        "condition_ids": ["clinvar.trait:5630"],
        "vbc_hgvs": ["c.3496G>C"],
        "boundary_c_pos": 3496,
        "side": "donor",
        "include_boundary_base": True,
    }
    strict = [r for r in run_query("inf_splice_site", params, full_release)]
    hits = [r for r in strict if r["variation_id"] in ("clinvar:651126", "clinvar:1042357")]
    assert ids(hits) == {"clinvar:651126", "clinvar:1042357"}
    assert {r["admitted_by"] for r in hits} == {None}
    assert {r["exonAndMotif"] for r in hits} == {"c.3496"}
    fallback = run_query("inf_splice_site", {**params, "star_rule": "fallback"}, full_release)
    admitted = {
        r["variation_id"]
        for r in fallback
        if r["admitted_by"] == "fallback_concordant"
        and r["variation_id"] in ("clinvar:651126", "clinvar:1042357")
    }
    assert admitted == {"clinvar:651126", "clinvar:1042357"}


def test_atm_donor_plus1(full_release):
    # NM_000051.4 exon 33 ends at c.5005; the VBC is c.5005+1G>A
    params = {
        "gene_symbol": "ATM",
        "mane_transcript": "NM_000051.4",
        "condition_ids": ["clinvar.trait:76330"],
        "vbc_hgvs": ["c.5005+1G>A"],
        "boundary_c_pos": 5005,
        "side": "donor",
    }
    rows = run_query("inf_splice_site", params, full_release)
    assert "clinvar:371636" in ids(rows)
    assert all(r["c_offset"] in (1, 2) for r in rows)


def test_pten_intron(full_release):
    # NM_000314.8 intron 7 lies between c.801 (exon 7 end) and c.802 (exon 8 start)
    params = range_params(
        "PTEN", "NM_000314.8", "clinvar.trait:10363", 801, 802, "any", include_intronic=True
    )
    rows = run_query("inf_in_range", {**params, "vbc_hgvs": ["c.802-3T>A"]}, full_release)
    assert "clinvar:220416" in ids(rows)


def test_aipl1_same_exon_synonymous(full_release):
    # NM_014336.5 exon 2: c.97..c.276
    params = range_params("AIPL1", "NM_014336.5", "clinvar.trait:61387", 97, 276, "synonymous")
    rows = run_query("inf_in_range", {**params, "vbc_hgvs": ["c.150C>T"]}, full_release)
    assert "clinvar:99789" in ids(rows)


def test_foxg1_repeat(full_release):
    # NM_005249.5 GCC tract c.219..c.236 (ClinVar writes c.219GCC[n])
    params = range_params("FOXG1", "NM_005249.5", "clinvar.trait:6854", 219, 236, "inframe")
    rows = run_query("inf_in_range", {**params, "vbc_hgvs": ["c.234_236del"]}, full_release)
    assert {"clinvar:487321", "clinvar:167090"} <= ids(rows)


def test_pkp2_alternative_transcript(full_release):
    # NM_004572.4 exon 6 (c.1379..c.1510) is the extra exon; on MANE NM_001005242.3 it is intron 5
    params = range_params(
        "PKP2",
        "NM_001005242.3",
        "clinvar.trait:6619",
        1379,
        1510,
        "ptc",
        extra_transcripts=["NM_004572.4"],
        transcript="NM_004572.4",
    )
    rows = run_query("inf_in_range", params, full_release)
    assert any("+" in (r["mane_hgvs_c"] or "") or "-" in (r["mane_hgvs_c"] or "") for r in rows)


def test_runx1_downstream(full_release):
    # NM_001754.5: from the VBC (c.1412) to the native stop (CDS ends at c.1443)
    params = range_params("RUNX1", "NM_001754.5", "clinvar.trait:53344", 1412, 1443, "ptc")
    rows = run_query("inf_in_range", {**params, "vbc_hgvs": ["c.1412_1413dup"]}, full_release)
    hits = [r for r in rows if r["variation_id"] == "clinvar:2028205"]
    assert hits
    # Its VCEP summary applies PVS1_Strong, PM5_Supporting and PM2_Supporting only.
    assert {r["predictiveEvidenceOnly"] for r in hits if r["classification"] == "LP"} == {True}
