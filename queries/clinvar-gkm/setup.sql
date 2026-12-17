-- setup.sql — shared views, macros and the gene working set for the SVCv4 ClinVar-GKM queries.
--
-- Read this once per session, after the parameters are set (see params.example.sql) and before
-- any query file. It only reads; nothing is written outside the session.
--
-- Part 1: one view per release table, and small macros the queries share.
-- Part 2: the gene working set (gv, gv_scv, gv_vcv, gv_rcv, gv_eligible).

------------------------------------------------------------------------------------------------
-- Part 1. Release views
------------------------------------------------------------------------------------------------

-- Every table is read through release_dir, so the queries never assume where the data lives.
CREATE OR REPLACE TEMP VIEW cv_variation AS
    SELECT * FROM read_parquet(getvariable('release_dir') || '/variation.parquet');
CREATE OR REPLACE TEMP VIEW cv_pp AS
    SELECT * FROM read_parquet(getvariable('release_dir') || '/propositionPathogenicity.parquet');
CREATE OR REPLACE TEMP VIEW cv_scv AS
    SELECT * FROM read_parquet(getvariable('release_dir') || '/scv.parquet');
CREATE OR REPLACE TEMP VIEW cv_vcv AS
    SELECT * FROM read_parquet(getvariable('release_dir') || '/vcv.parquet');
CREATE OR REPLACE TEMP VIEW cv_rcv AS
    SELECT * FROM read_parquet(getvariable('release_dir') || '/rcv.parquet');
CREATE OR REPLACE TEMP VIEW cv_condition AS
    SELECT * FROM read_parquet(getvariable('release_dir') || '/condition.parquet');
CREATE OR REPLACE TEMP VIEW cv_condition_set AS
    SELECT * FROM read_parquet(getvariable('release_dir') || '/conditionSet.parquet');
CREATE OR REPLACE TEMP VIEW cv_submitter AS
    SELECT * FROM read_parquet(getvariable('release_dir') || '/submitter.parquet');
CREATE OR REPLACE TEMP VIEW cv_gene AS
    SELECT * FROM read_parquet(getvariable('release_dir') || '/gene.parquet');
CREATE OR REPLACE TEMP VIEW cv_allele AS
    SELECT * FROM read_parquet(getvariable('release_dir') || '/allele.parquet');
CREATE OR REPLACE TEMP VIEW cv_cn_change AS
    SELECT * FROM read_parquet(getvariable('release_dir') || '/copyNumberChange.parquet');
CREATE OR REPLACE TEMP VIEW cv_cn_count AS
    SELECT * FROM read_parquet(getvariable('release_dir') || '/copyNumberCount.parquet');
CREATE OR REPLACE TEMP VIEW cv_location AS
    SELECT * FROM read_parquet(getvariable('release_dir') || '/location.parquet');
CREATE OR REPLACE TEMP VIEW cv_sequence_reference AS
    SELECT * FROM read_parquet(getvariable('release_dir') || '/sequenceReference.parquet');

------------------------------------------------------------------------------------------------
-- Part 1. Macros
------------------------------------------------------------------------------------------------

-- cv_class: a ClinVar classification name as P, LP, VUS, LB, B or other.
-- A compound takes its less certain side.
--   cv_class('Pathogenic/Likely pathogenic') -> 'LP'
--   cv_class('Conflicting classifications of pathogenicity') -> 'other'
CREATE OR REPLACE TEMP MACRO cv_class(name) AS (
    CASE
        WHEN lower(trim(name)) LIKE 'pathogenic/likely pathogenic%' THEN 'LP'
        WHEN lower(trim(name)) LIKE 'benign/likely benign%' THEN 'LB'
        WHEN lower(trim(name)) IN ('pathogenic', 'pathogenic, low penetrance') THEN 'P'
        WHEN lower(trim(name)) IN ('likely pathogenic', 'likely pathogenic, low penetrance') THEN 'LP'
        WHEN lower(trim(name)) = 'uncertain significance' THEN 'VUS'
        WHEN lower(trim(name)) = 'likely benign' THEN 'LB'
        WHEN lower(trim(name)) = 'benign' THEN 'B'
        ELSE 'other'
    END
);

-- cv_stars: ClinVar's review status as stars. Takes the aggregate wording (VCV and RCV) and the
-- SCV quality wording.
--   cv_stars('reviewed by expert panel') -> 3
--   cv_stars('criteria provided') -> 1
CREATE OR REPLACE TEMP MACRO cv_stars(review_status) AS (
    CASE lower(trim(review_status))
        WHEN 'practice guideline' THEN 4
        WHEN 'practice guidelines' THEN 4
        WHEN 'reviewed by expert panel' THEN 3
        WHEN 'expert panel' THEN 3
        WHEN 'criteria provided, multiple submitters, no conflicts' THEN 2
        WHEN 'criteria provided, single submitter' THEN 1
        WHEN 'criteria provided, conflicting classifications' THEN 1
        WHEN 'criteria provided' THEN 1
        ELSE 0
    END
);

-- stars_text: stars in the bundles' wording.
--   stars_text(1) -> '1 star'
--   stars_text(3) -> '3 stars'
CREATE OR REPLACE TEMP MACRO stars_text(stars) AS (
    CASE WHEN stars IS NULL THEN NULL WHEN stars = 1 THEN '1 star' ELSE stars || ' stars' END
);

-- list_distinct_ordered: drop repeats from a list, keeping first appearances in order.
--   list_distinct_ordered(['PS4', 'PM2', 'PS4']) -> ['PS4', 'PM2']
CREATE OR REPLACE TEMP MACRO list_distinct_ordered(l) AS (
    list_filter(l, lambda x, i: list_position(l, x) = i)
);

-- acmg_applied_line: the "...criteria applied: ..." part of an evidence summary, or NULL.
--   acmg_applied_line('... PAH-specific ACMG/AMP criteria applied: PM2, PP3.') -> ' PM2, PP3.'
CREATE OR REPLACE TEMP MACRO acmg_applied_line(text) AS (
    nullif(regexp_extract(text, '(?i)criteria applied[^:\n]*:([^\n]*)', 1), '')
);

-- acmg_codes: the ACMG 2015 codes in an evidence summary, in the order they first appear, without
-- repeats, with any strength suffix kept. When the summary has a "criteria applied:" list, only
-- that list is read, since the narrative can also name codes that were not applied.
--   acmg_codes('... criteria applied: PP4_Moderate, PS1, PM2.') -> ['PP4_Moderate', 'PS1', 'PM2']
--   acmg_codes('reported in >12 individuals (PS4) ... absent (PM2)') -> ['PS4', 'PM2']
CREATE OR REPLACE TEMP MACRO acmg_codes(text) AS (
    list_distinct_ordered(regexp_extract_all(
        coalesce(acmg_applied_line(text), text),
        '\b(?:PVS1|PS[1-4]|PM[1-6]|PP[1-5]|BA1|BS[1-4]|BP[1-7])(?:_[A-Za-z]+)?\b'))
);

-- acmg_codes_source: where acmg_codes found its codes.
--   'applied list' (a "criteria applied:" list), 'narrative', or NULL when there are none.
CREATE OR REPLACE TEMP MACRO acmg_codes_source(text) AS (
    CASE
        WHEN len(acmg_codes(text)) = 0 OR text IS NULL THEN NULL
        WHEN acmg_applied_line(text) IS NOT NULL THEN 'applied list'
        ELSE 'narrative'
    END
);

-- acmg_base_code: a code without its strength suffix.
--   acmg_base_code('PP4_Moderate') -> 'PP4'
CREATE OR REPLACE TEMP MACRO acmg_base_code(code) AS (split_part(code, '_', 1));

-- clinical_or_functional_codes: ACMG 2015 codes that rest on clinical or functional data. An LP
-- whose codes include none of these rests on predictive and population evidence alone (SM 19).
-- Open with Larry: which codes belong here.
CREATE OR REPLACE TEMP MACRO clinical_or_functional_codes() AS (
    ['PS2', 'PS3', 'PS4', 'PM3', 'PM6', 'PP1', 'PP4', 'BS2', 'BS3', 'BS4', 'BP2', 'BP5']
);

-- mentions_any: does the text contain any of the terms (case-sensitive)? NULL terms give NULL.
--   mentions_any('... (c.865G>A; p.Gly289Arg) ...', ['c.865G>A']) -> true
--   mentions_any('... (c.865G>A; p.Gly289Arg) ...', ['c.865G>T']) -> false
CREATE OR REPLACE TEMP MACRO mentions_any(text, terms) AS (
    CASE WHEN terms IS NULL THEN NULL
         ELSE list_bool_or([contains(text, t) FOR t IN terms]) END
);

-- cites_same_residue: does the summary rest on other variants at the same residue or codon?
-- When the VBC is at that residue, this is possible circularity even though the VBC is not named.
-- It matches phrasings such as:
--   "Other variant(s) that disrupt this residue have been determined to be pathogenic"
--   "a different missense change at the same codon"   "at the same amino acid position"
--   "the same amino acid change as a previously established pathogenic variant"
CREATE OR REPLACE TEMP MACRO cites_same_residue(text) AS (
    regexp_matches(text,
        '(?i)(disrupts? this (amino acid )?residue|at the same (amino acid )?(residue|codon|position)'
        || '|same amino acid change|same codon)')
);

-- grantham: the Grantham (1974) distance between two amino acids, by three-letter code.
-- Equal amino acids give 0; an unknown code gives NULL.
--   grantham('Gly', 'Arg') -> 125
--   grantham('His', 'Arg') -> 29
CREATE OR REPLACE TEMP TABLE cv_grantham AS
WITH upper_triangle(aa1, aa2, d) AS (VALUES
    ('Ser','Arg',110),('Ser','Leu',145),('Ser','Pro',74),('Ser','Thr',58),('Ser','Ala',99),
    ('Ser','Val',124),('Ser','Gly',56),('Ser','Ile',142),('Ser','Phe',155),('Ser','Tyr',144),
    ('Ser','Cys',112),('Ser','His',89),('Ser','Gln',68),('Ser','Asn',46),('Ser','Lys',121),
    ('Ser','Asp',65),('Ser','Glu',80),('Ser','Met',135),('Ser','Trp',177),
    ('Arg','Leu',102),('Arg','Pro',103),('Arg','Thr',71),('Arg','Ala',112),('Arg','Val',96),
    ('Arg','Gly',125),('Arg','Ile',97),('Arg','Phe',97),('Arg','Tyr',77),('Arg','Cys',180),
    ('Arg','His',29),('Arg','Gln',43),('Arg','Asn',86),('Arg','Lys',26),('Arg','Asp',96),
    ('Arg','Glu',54),('Arg','Met',91),('Arg','Trp',101),
    ('Leu','Pro',98),('Leu','Thr',92),('Leu','Ala',96),('Leu','Val',32),('Leu','Gly',138),
    ('Leu','Ile',5),('Leu','Phe',22),('Leu','Tyr',36),('Leu','Cys',198),('Leu','His',99),
    ('Leu','Gln',113),('Leu','Asn',153),('Leu','Lys',107),('Leu','Asp',172),('Leu','Glu',138),
    ('Leu','Met',15),('Leu','Trp',61),
    ('Pro','Thr',38),('Pro','Ala',27),('Pro','Val',68),('Pro','Gly',42),('Pro','Ile',95),
    ('Pro','Phe',114),('Pro','Tyr',110),('Pro','Cys',169),('Pro','His',77),('Pro','Gln',76),
    ('Pro','Asn',91),('Pro','Lys',103),('Pro','Asp',108),('Pro','Glu',93),('Pro','Met',87),
    ('Pro','Trp',147),
    ('Thr','Ala',58),('Thr','Val',69),('Thr','Gly',59),('Thr','Ile',89),('Thr','Phe',103),
    ('Thr','Tyr',92),('Thr','Cys',149),('Thr','His',47),('Thr','Gln',42),('Thr','Asn',65),
    ('Thr','Lys',78),('Thr','Asp',85),('Thr','Glu',65),('Thr','Met',81),('Thr','Trp',128),
    ('Ala','Val',64),('Ala','Gly',60),('Ala','Ile',94),('Ala','Phe',113),('Ala','Tyr',112),
    ('Ala','Cys',195),('Ala','His',86),('Ala','Gln',91),('Ala','Asn',111),('Ala','Lys',106),
    ('Ala','Asp',126),('Ala','Glu',107),('Ala','Met',84),('Ala','Trp',148),
    ('Val','Gly',109),('Val','Ile',29),('Val','Phe',50),('Val','Tyr',55),('Val','Cys',192),
    ('Val','His',84),('Val','Gln',96),('Val','Asn',133),('Val','Lys',97),('Val','Asp',152),
    ('Val','Glu',121),('Val','Met',21),('Val','Trp',88),
    ('Gly','Ile',135),('Gly','Phe',153),('Gly','Tyr',147),('Gly','Cys',159),('Gly','His',98),
    ('Gly','Gln',87),('Gly','Asn',80),('Gly','Lys',127),('Gly','Asp',94),('Gly','Glu',98),
    ('Gly','Met',127),('Gly','Trp',184),
    ('Ile','Phe',21),('Ile','Tyr',33),('Ile','Cys',198),('Ile','His',94),('Ile','Gln',109),
    ('Ile','Asn',149),('Ile','Lys',102),('Ile','Asp',168),('Ile','Glu',134),('Ile','Met',10),
    ('Ile','Trp',61),
    ('Phe','Tyr',22),('Phe','Cys',205),('Phe','His',100),('Phe','Gln',116),('Phe','Asn',158),
    ('Phe','Lys',102),('Phe','Asp',177),('Phe','Glu',140),('Phe','Met',28),('Phe','Trp',40),
    ('Tyr','Cys',194),('Tyr','His',83),('Tyr','Gln',99),('Tyr','Asn',143),('Tyr','Lys',85),
    ('Tyr','Asp',160),('Tyr','Glu',122),('Tyr','Met',36),('Tyr','Trp',37),
    ('Cys','His',174),('Cys','Gln',154),('Cys','Asn',139),('Cys','Lys',202),('Cys','Asp',154),
    ('Cys','Glu',170),('Cys','Met',196),('Cys','Trp',215),
    ('His','Gln',24),('His','Asn',68),('His','Lys',32),('His','Asp',81),('His','Glu',40),
    ('His','Met',87),('His','Trp',115),
    ('Gln','Asn',46),('Gln','Lys',53),('Gln','Asp',61),('Gln','Glu',29),('Gln','Met',101),
    ('Gln','Trp',130),
    ('Asn','Lys',94),('Asn','Asp',23),('Asn','Glu',42),('Asn','Met',142),('Asn','Trp',174),
    ('Lys','Asp',101),('Lys','Glu',56),('Lys','Met',95),('Lys','Trp',110),
    ('Asp','Glu',45),('Asp','Met',160),('Asp','Trp',181),
    ('Glu','Met',126),('Glu','Trp',152),
    ('Met','Trp',67)
)
SELECT aa1, aa2, d FROM upper_triangle
UNION ALL SELECT aa2, aa1, d FROM upper_triangle
UNION ALL SELECT DISTINCT aa1, aa1, 0 FROM upper_triangle
UNION ALL SELECT 'Trp', 'Trp', 0;

CREATE OR REPLACE TEMP MACRO grantham(a, b) AS (
    (SELECT d FROM cv_grantham WHERE aa1 = a AND aa2 = b)
);

-- provenance: one row naming the query, the release and every parameter set in the session.
-- Each query prints it before its rows, so a saved result says how it was made.
CREATE OR REPLACE TEMP MACRO provenance(query_id) AS TABLE
SELECT
    query_id AS query_id,
    (SELECT release::VARCHAR FROM read_json(getvariable('release_dir') || '/manifest.json')) AS release,
    (SELECT json_group_object(name, value::VARCHAR) FROM duckdb_variables()) AS parameters;
