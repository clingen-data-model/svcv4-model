"""The shared macros in setup.sql."""

import pytest

from tests.clinvar_gkm.conftest import run_sql


def scalar(sql: str, release_dir, params: dict | None = None):
    return next(iter(run_sql(f"SELECT {sql} AS v", params or {}, release_dir)[0].values()))


@pytest.mark.parametrize(
    "name,expected",
    [
        ("Pathogenic", "P"),
        ("pathogenic", "P"),
        ("Likely Pathogenic", "LP"),
        ("Pathogenic/Likely pathogenic", "LP"),
        ("Pathogenic, low penetrance", "P"),
        ("Uncertain Significance", "VUS"),
        ("Benign/Likely benign", "LB"),
        ("Benign", "B"),
        ("Pathogenic/Pathogenic, low penetrance", "P"),
        ("Likely pathogenic/Pathogenic, low penetrance", "LP"),
        ("Pathogenic/Likely risk allele", "P"),
        ("Uncertain significance/Uncertain risk allele", "VUS"),
        ("VUS-high", "VUS"),
        ("Conflicting classifications of pathogenicity", "other"),
        ("drug response", "other"),
    ],
)
def test_cv_class(fixture_release, name, expected):
    assert scalar(f"cv_class('{name}')", fixture_release) == expected


@pytest.mark.parametrize(
    "status,expected",
    [
        ("reviewed by expert panel", 3),
        ("expert panel", 3),
        ("criteria provided, single submitter", 1),
        ("practice guideline", 4),
        ("flagged submission", 0),
    ],
)
def test_cv_stars(fixture_release, status, expected):
    assert scalar(f"cv_stars('{status}')", fixture_release) == expected


def test_acmg_codes_prefers_applied_list(fixture_release):
    text = (
        "... the expert panel felt PP1 should not be applied ... "
        "PAH-specific ACMG/AMP criteria applied: PP4_Moderate, PS1, PM2, PM3, PP3."
    )
    params = {"t": text}
    assert scalar("acmg_codes(getvariable('t'))", fixture_release, params) == [
        "PP4_Moderate",
        "PS1",
        "PM2",
        "PM3",
        "PP3",
    ]
    assert scalar("acmg_codes_source(getvariable('t'))", fixture_release, params) == "applied list"


def test_acmg_codes_narrative(fixture_release):
    params = {"t": "reported in >12 individuals (PS4; PMID:1) ... absent (PM2) ... (PS4)"}
    assert scalar("acmg_codes(getvariable('t'))", fixture_release, params) == ["PS4", "PM2"]
    assert scalar("acmg_codes_source(getvariable('t'))", fixture_release, params) == "narrative"
    assert scalar("acmg_codes_source('no codes here')", fixture_release) is None


def test_acmg_codes_summary_sentence(fixture_release):
    # RS1 c.76G>T (SCV006080973): the narrative names PS4 only to say it was not met; the closing
    # "In summary ... :" sentence lists what was applied.
    text = (
        "absent from gnomAD (PM2_Supporting). ... meeting the PS4 requirement ... However, "
        "PS4_Supporting requires at least 2 unrelated probands, so this criterion was not met. "
        "In summary, this variant is classified as likely pathogenic ... for RS1 Version 1.0.0: "
        "PVS1 and PM2_supporting (date of approval 01/24/2025)."
    )
    params = {"t": text}
    assert scalar("acmg_codes(getvariable('t'))", fixture_release, params) == [
        "PVS1",
        "PM2_supporting",
    ]
    assert scalar("acmg_codes_source(getvariable('t'))", fixture_release, params) == "applied list"


@pytest.mark.parametrize(
    "text,expected",
    [
        (
            "criteria applied: PM3_very_strong, PP3, PM2_Supporting.",
            ["PM3_very_strong", "PP3", "PM2_Supporting"],
        ),
        (
            "criteria applied: PS4_Very_Strong, PM5_PTC_Strong.",
            ["PS4_Very_Strong", "PM5_PTC_Strong"],
        ),
        ("criteria applied: PVS1_protein_strong, PM2.", ["PVS1_protein_strong", "PM2"]),
    ],
)
def test_acmg_codes_multi_part_suffix(fixture_release, text, expected):
    assert scalar("acmg_codes(getvariable('t'))", fixture_release, {"t": text}) == expected


def test_acmg_codes_ignores_pmid_colon(fixture_release):
    # An "In summary" sentence that reaches a "PMID:" colon must not hide the codes.
    text = (
        "Found de novo in two probands (PS2; PMID: 123). Segregates (PP1). Specific phenotype "
        "(PP4). In summary, this variant meets criteria to be classified as pathogenic "
        "(PMID: 456)."
    )
    assert scalar("acmg_codes(getvariable('t'))", fixture_release, {"t": text}) == [
        "PS2",
        "PP1",
        "PP4",
    ]


def test_mentions_any(fixture_release):
    text = "'... (c.865G>A; p.Gly289Arg) ...'"
    assert scalar(f"mentions_any({text}, ['c.865G>A'])", fixture_release) is True
    assert scalar(f"mentions_any({text}, ['c.865G>T'])", fixture_release) is False
    assert scalar(f"mentions_any({text}, NULL::VARCHAR[])", fixture_release) is None


def test_cites_same_residue(fixture_release):
    dysf = (
        "This variant disrupts the p.Asp1837 amino acid residue in DYSF. Other variant(s) "
        "that disrupt this residue have been determined to be pathogenic"
    )
    params = {"t": dysf}
    assert scalar("cites_same_residue(getvariable('t'))", fixture_release, params) is True
    assert scalar("cites_same_residue('absent from gnomAD (PM2)')", fixture_release) is False
    assert scalar("cites_same_residue(NULL)", fixture_release) is None
    # A summary that applies PS1 or PM5 rests on another variant at the same codon.
    applied = "criteria applied: PP4_Moderate, PS3, PM2, PM5, PP3."
    assert scalar("cites_same_residue(getvariable('t'))", fixture_release, {"t": applied}) is True


@pytest.mark.parametrize(
    "aa1,aa2,expected",
    [
        ("Gly", "Arg", 125),
        ("Gly", "Glu", 98),
        ("Gly", "Trp", 184),
        ("His", "Arg", 29),
        ("Arg", "His", 29),
        ("Gly", "Gly", 0),
        ("Xaa", "Gly", None),
    ],
)
def test_grantham(fixture_release, aa1, aa2, expected):
    assert scalar(f"grantham('{aa1}', '{aa2}')", fixture_release) == expected


def test_provenance(fixture_release):
    rows = run_sql(
        "SELECT * FROM provenance('svcv4-clinvar-gkm:test:1.0')",
        {"gene_symbol": "PAH"},
        fixture_release,
    )
    assert rows[0]["query_id"] == "svcv4-clinvar-gkm:test:1.0"
    assert rows[0]["release"] == "2026-12-15"
    assert '"gene_symbol":"PAH"' in rows[0]["parameters"].replace(" ", "")
