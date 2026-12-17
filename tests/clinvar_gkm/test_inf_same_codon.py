"""inf_same_codon: MIS_INF candidates at the VBC's codon."""

from tests.clinvar_gkm.conftest import run_query

PAH = {
    "gene_symbol": "PAH",
    "mane_transcript": "NM_000277.3",
    "condition_ids": ["clinvar.trait:3795"],
    "vbc_clinvar_id": "clinvar:458082",
    "vbc_hgvs": ["NM_000277.3:c.865G>A", "c.865G>A", "p.Gly289Arg"],
    "codon": 289,
    "vbc_alt_aa": "Arg",
}
F8 = {
    "gene_symbol": "F8",
    "mane_transcript": "NM_000132.4",
    "condition_ids": ["clinvar.trait:2126"],
    "vbc_hgvs": ["NM_000132.4:c.1420G>C", "c.1420G>C"],
    "codon": 474,
    "vbc_alt_aa": "Arg",
}


def by_variation(rows):
    out = {}
    for r in rows:
        out.setdefault(r["variation_id"], []).append(r)
    return out


def test_pah_codon_289(fixture_release):
    rows = by_variation(run_query("inf_same_codon", PAH, fixture_release))
    ep = [r for r in rows["clinvar:102882"] if r["admitted_by"] == "svcv4_star_3_4"]
    assert ep and ep[0]["aa"] == "same"
    assert ep[0]["suggested_leaf"] == "MIS_INF_PLP_SAME_AA"
    assert ep[0]["mentions_vbc"] is True
    assert "clinvar:458082" not in rows
    assert "clinvar:2013096" not in rows


def test_pah_codon_289_fallback(fixture_release):
    rows = by_variation(
        run_query("inf_same_codon", {**PAH, "star_rule": "fallback"}, fixture_release)
    )
    glu = rows["clinvar:3711572"][0]
    assert glu["admitted_by"] == "fallback_concordant"
    assert (glu["granthamDistance"], glu["vbcGranthamDistance"]) == (98, 125)
    assert glu["suggested_leaf"] == "MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE"


def test_f8_codon_474(full_release):
    rows = by_variation(run_query("inf_same_codon", F8, full_release))
    leaf = {vid: {r["suggested_leaf"] for r in rs} for vid, rs in rows.items()}
    assert leaf["clinvar:3358854"] == {"MIS_INF_PLP_SAME_AA"}
    assert leaf["clinvar:3775065"] == {"MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE"}
    assert leaf["clinvar:3775067"] == {"MIS_INF_OTHER"}
