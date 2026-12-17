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
-- A compound ("A/B") takes its less certain side; parts that are not pathogenicity terms (risk
-- alleles, say) are ignored; a compound that spans sides is other.
--   cv_class('Pathogenic/Likely pathogenic') -> 'LP'
--   cv_class('Pathogenic/Likely risk allele') -> 'P'
--   cv_class('Conflicting classifications of pathogenicity') -> 'other'
CREATE OR REPLACE TEMP MACRO cv_class_term(term) AS (
    CASE
        WHEN term IN ('pathogenic', 'pathogenic, low penetrance') THEN 'P'
        WHEN term IN ('likely pathogenic', 'likely pathogenic, low penetrance') THEN 'LP'
        WHEN term = 'uncertain significance' OR term LIKE 'vus%' THEN 'VUS'
        WHEN term = 'likely benign' THEN 'LB'
        WHEN term = 'benign' THEN 'B'
    END
);
CREATE OR REPLACE TEMP MACRO cv_class_terms(name) AS (
    list_filter([cv_class_term(trim(p)) FOR p IN string_split(lower(trim(name)), '/')],
                lambda c: c IS NOT NULL)
);
CREATE OR REPLACE TEMP MACRO cv_class(name) AS (
    CASE
        WHEN name IS NULL OR len(cv_class_terms(name)) = 0 THEN 'other'
        WHEN list_bool_and([c IN ('P', 'LP') FOR c IN cv_class_terms(name)])
            THEN CASE WHEN list_contains(cv_class_terms(name), 'LP') THEN 'LP' ELSE 'P' END
        WHEN list_bool_and([c IN ('B', 'LB') FOR c IN cv_class_terms(name)])
            THEN CASE WHEN list_contains(cv_class_terms(name), 'LB') THEN 'LB' ELSE 'B' END
        WHEN list_bool_and([c = 'VUS' FOR c IN cv_class_terms(name)]) THEN 'VUS'
        ELSE 'other'
    END
);

-- class_side: P and LP are one side, B and LB the other, VUS its own.
CREATE OR REPLACE TEMP MACRO class_side(c) AS (
    CASE WHEN c IN ('P', 'LP') THEN 'P/LP' WHEN c IN ('B', 'LB') THEN 'B/LB' WHEN c = 'VUS' THEN 'VUS' END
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

-- acmg_codes_in: every ACMG 2015 code in a text, in the order they first appear, without repeats,
-- with any strength suffix kept (one part or several: PM3_very_strong, PM5_PTC_Strong).
CREATE OR REPLACE TEMP MACRO acmg_codes_in(text) AS (
    list_distinct_ordered(regexp_extract_all(text,
        '\b(?:PVS1|PS[1-4]|PM[1-6]|PP[1-5]|BA1|BS[1-4]|BP[1-7])(?:_[A-Za-z]+)*\b'))
);

-- acmg_applied_line: the part of an evidence summary that lists the codes applied, or NULL.
-- VCEP summaries give it as a "...criteria applied: ..." line, or close with an
-- "In summary, ... : <codes>" sentence. "PMID:" colons are not list markers.
--   acmg_applied_line('... PAH-specific ACMG/AMP criteria applied: PM2, PP3.') -> ' PM2, PP3.'
--   acmg_applied_line('In summary, ... for RS1 Version 1.0.0: PVS1 and PM2_supporting.')
--     -> ' PVS1 and PM2_supporting.'
CREATE OR REPLACE TEMP MACRO acmg_applied_line(text) AS (
    coalesce(
        nullif(regexp_extract(regexp_replace(text, '(?i)PMIDs?:', 'PMID', 'g'),
                              '(?i)criteria applied[^:\n]*:([^\n]*)', 1), ''),
        nullif(regexp_extract(regexp_replace(text, '(?i)PMIDs?:', 'PMID', 'g'),
                              '(?i)in summary[^:\n]*:([^\n]*)', 1), ''))
);

-- acmg_codes: the codes an evidence summary applies. When the summary has an applied list with
-- codes in it, only that list is read, since the narrative can also name codes that were not
-- applied; otherwise every code in the text.
--   acmg_codes('... criteria applied: PP4_Moderate, PS1, PM2.') -> ['PP4_Moderate', 'PS1', 'PM2']
--   acmg_codes('reported in >12 individuals (PS4) ... absent (PM2)') -> ['PS4', 'PM2']
CREATE OR REPLACE TEMP MACRO acmg_codes(text) AS (
    CASE WHEN len(acmg_codes_in(acmg_applied_line(text))) > 0
         THEN acmg_codes_in(acmg_applied_line(text))
         ELSE acmg_codes_in(text) END
);

-- acmg_codes_source: where acmg_codes found its codes.
--   'applied list', 'narrative', or NULL when there are none.
CREATE OR REPLACE TEMP MACRO acmg_codes_source(text) AS (
    CASE
        WHEN text IS NULL OR len(acmg_codes(text)) = 0 THEN NULL
        WHEN len(acmg_codes_in(acmg_applied_line(text))) > 0 THEN 'applied list'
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
-- It is also true when the summary applies PS1 or PM5, which rest on another variant at the
-- same codon.
CREATE OR REPLACE TEMP MACRO cites_same_residue(text) AS (
    regexp_matches(text,
        '(?i)(disrupts? this (amino acid )?residue|at the same (amino acid )?(residue|codon|position)'
        || '|same amino acid change|same codon)')
    OR list_has_any([acmg_base_code(c) FOR c IN acmg_codes(text)], ['PS1', 'PM5'])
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

------------------------------------------------------------------------------------------------
-- Part 2. The gene working set
--
-- Reads gene_symbol, mane_transcript, extra_transcripts (default none), condition_ids,
-- star_rule (default 'strict') and vbc_hgvs (default NULL).
------------------------------------------------------------------------------------------------

-- The transcripts to read positions on, without versions: MANE first, then any extras.
CREATE OR REPLACE TEMP MACRO accession(t) AS (split_part(t, '.', 1));
CREATE OR REPLACE TEMP MACRO requested_transcripts() AS (
    list_transform(
        list_concat([getvariable('mane_transcript')],
                    coalesce(getvariable('extra_transcripts'), []::VARCHAR[])),
        lambda t: accession(t))
);

-- c_position: the first position in a c. HGVS, as (c_pos, c_offset).
--   'c.865G>C' -> 865, 0     'c.842+1G>A' -> 842, 1     'c.-5C>T' -> -5, 0
--   'c.802-51_802-14del' -> 802, -51      'c.*12A>G' (3' UTR) -> NULL, NULL
CREATE OR REPLACE TEMP MACRO c_pos_of(hgvs_c) AS (
    TRY_CAST(regexp_extract(hgvs_c, '^c\.(-?\d+)', 1) AS INTEGER)
);
CREATE OR REPLACE TEMP MACRO c_offset_of(hgvs_c) AS (
    CASE WHEN c_pos_of(hgvs_c) IS NULL THEN NULL
         ELSE coalesce(TRY_CAST(regexp_extract(hgvs_c, '^c\.-?\d+([+-]\d+)', 1) AS INTEGER), 0)
    END
);

-- The variations in the gene: named "(GENE):" by ClinVar, or listing the gene in clinvarGeneList.
CREATE OR REPLACE TEMP TABLE gv_variation AS
SELECT v.*
FROM cv_variation v
WHERE v.name LIKE '%(' || getvariable('gene_symbol') || '):%'
   OR list_has_any(
        flatten([[x.gene FOR x IN e.value_object_array] FOR e IN v.extensions IF e.name = 'clinvarGeneList']),
        (SELECT list(id) FROM cv_gene WHERE name = getvariable('gene_symbol')));

-- Each variation's c. HGVS on the requested transcripts: one per transcript, preferring MANE
-- Select, then the latest transcript version.
CREATE OR REPLACE TEMP TABLE gv_hgvs AS
SELECT
    v.id AS variation_id,
    accession(split_part(x.nucleotideExpression.value, ':', 1)) AS transcript,
    split_part(x.nucleotideExpression.value, ':', 1) AS transcript_version,
    split_part(x.nucleotideExpression.value, ':', 2) AS hgvs_c,
    nullif(split_part(x.proteinExpression.value, ':', 2), '') AS hgvs_p,
    [m.name FOR m IN coalesce(x.molecularConsequence, [])] AS consequence
FROM gv_variation v, unnest(v.extensions) AS t(e), unnest(e.value_object_array) AS u(x)
WHERE e.name = 'clinvarHgvsList'
  AND x.nucleotideExpression.syntax = 'hgvs.c'
  AND list_contains(requested_transcripts(), accession(split_part(x.nucleotideExpression.value, ':', 1)))
QUALIFY row_number() OVER (
    PARTITION BY v.id, accession(split_part(x.nucleotideExpression.value, ':', 1))
    ORDER BY coalesce(x.maneSelect, false) DESC,
             TRY_CAST(split_part(split_part(x.nucleotideExpression.value, ':', 1), '.', 2) AS INTEGER) DESC
) = 1;

-- gv: one row per variation per requested transcript. A variation with no c. HGVS on any of them
-- (a large copy-number variant, say) keeps one row with the transcript columns empty.
CREATE OR REPLACE TEMP TABLE gv AS
WITH v AS (
    SELECT
        id AS variation_id,
        name,
        list_extract([e.value_string FOR e IN extensions IF e.name = 'clinvarVariationType'], 1) AS variation_type,
        flatten([[x.gene FOR x IN e.value_object_array] FOR e IN extensions IF e.name = 'clinvarGeneList']) AS genes
    FROM gv_variation
)
SELECT
    v.variation_id, v.name, v.variation_type,
    h.transcript, h.transcript_version, h.hgvs_c, h.hgvs_p,
    c_pos_of(h.hgvs_c) AS c_pos,
    c_offset_of(h.hgvs_c) AS c_offset,
    CASE WHEN c_pos_of(h.hgvs_c) > 0 AND c_offset_of(h.hgvs_c) = 0
         THEN (c_pos_of(h.hgvs_c) - 1) // 3 + 1 END AS codon,
    nullif(regexp_extract(h.hgvs_p, '^p\.\(?([A-Z][a-z]{2})\d+', 1), '') AS ref_aa,
    nullif(regexp_extract(h.hgvs_p, '^p\.\(?[A-Z][a-z]{2}\d+([A-Z][a-z]{2})\)?$', 1), '') AS alt_aa,
    h.consequence,
    v.genes
FROM v LEFT JOIN gv_hgvs h USING (variation_id);

-- The traits in every condition set the working set cites, following nested sets.
CREATE OR REPLACE TEMP TABLE gv_set_member AS
WITH RECURSIVE m(set_id, member_id, member_section) AS (
    SELECT cs.id, c.id, c.section
    FROM cv_condition_set cs, unnest(cs.concepts) AS t(c)
    WHERE cs.id IN (SELECT object FROM cv_pp
                    WHERE object_section = 'conditionSet'
                      AND subject IN (SELECT variation_id FROM gv))
    UNION
    SELECT m.set_id, c.id, c.section
    FROM m JOIN cv_condition_set cs ON cs.id = m.member_id, unnest(cs.concepts) AS t(c)
    WHERE m.member_section = 'conditionSet'
)
SELECT set_id, member_id AS trait_id FROM m WHERE member_section = 'condition';

-- condition_traits: the traits a proposition's condition stands for (itself, or a set's members).
CREATE OR REPLACE TEMP MACRO condition_traits(object, object_section) AS (
    CASE WHEN object_section = 'condition' THEN [object]
         ELSE (SELECT list(trait_id) FROM gv_set_member WHERE set_id = object) END
);

-- condition_label: a condition's name; a set lists its members' names.
CREATE OR REPLACE TEMP MACRO condition_label(object, object_section) AS (
    CASE WHEN object_section = 'condition'
         THEN (SELECT name FROM cv_condition WHERE id = object)
         ELSE (SELECT string_agg(c.name, '; ' ORDER BY c.name)
               FROM gv_set_member s JOIN cv_condition c ON c.id = s.trait_id
               WHERE s.set_id = object) END
);

CREATE OR REPLACE TEMP TABLE gv_pp AS
SELECT * FROM cv_pp WHERE subject IN (SELECT variation_id FROM gv);

-- gv_scv: one row per submission (SCV) on the working set.
CREATE OR REPLACE TEMP TABLE gv_scv AS
SELECT
    replace(s.id, 'clinvar.submission:', '') AS scv_id,
    p.subject AS variation_id,
    cv_class(s.classification.name) AS classification,
    s.classification.name AS clinvar_classification,
    coalesce(
        list_extract([e.value_string FOR e IN s.extensions IF e.name = 'clinvarScvReviewStatus'], 1),
        s.quality.name) AS review_status,
    cv_stars(review_status) AS scv_stars,
    p.object AS condition_id,
    condition_traits(p.object, p.object_section) AS condition_traits,
    condition_label(p.object, p.object_section) AS condition_name,
    p.modeOfInheritanceQualifier.name AS moi,
    (SELECT name FROM cv_submitter
     WHERE id = list_extract([c.contributor FOR c IN s.contributions IF c.activityType = 'submitted'], 1)) AS submitter,
    list_extract([c.date FOR c IN s.contributions IF c.activityType = 'evaluated'], 1) AS date,
    s.description AS summary,
    acmg_codes(s.description) AS codes_met,
    acmg_codes_source(s.description) AS codes_source
FROM gv_pp p JOIN cv_scv s ON s.proposition = p.id;

-- gv_vcv: each variation's top-level germline aggregate (the VCV...-G-PATH record).
CREATE OR REPLACE TEMP TABLE gv_vcv AS
SELECT
    p.subject AS variation_id,
    split_part(a.id, '-', 1) AS vcv_id,
    a.classification.name AS classification,
    list_extract([e.value_string FOR e IN a.extensions IF e.name = 'clinvarReviewStatus'], 1) AS review_status,
    cv_stars(review_status) AS stars,
    review_status LIKE '%conflicting%' OR a.classification.name ILIKE 'conflicting%' AS conflicting
FROM gv_pp p JOIN cv_vcv a ON a.proposition = p.id
WHERE p.id LIKE 'VCV%-G-PATH';

-- gv_rcv: each variation's germline aggregate per condition (the RCV...-G-PATH records).
CREATE OR REPLACE TEMP TABLE gv_rcv AS
SELECT
    p.subject AS variation_id,
    split_part(a.id, '-', 1) AS rcv_id,
    p.object AS condition_id,
    condition_traits(p.object, p.object_section) AS condition_traits,
    a.classification.name AS classification,
    list_extract([e.value_string FOR e IN a.extensions IF e.name = 'clinvarReviewStatus'], 1) AS review_status,
    cv_stars(review_status) AS stars,
    review_status LIKE '%conflicting%' OR a.classification.name ILIKE 'conflicting%' AS conflicting
FROM gv_pp p JOIN cv_rcv a ON a.proposition = p.id
WHERE p.id LIKE 'RCV%-G-PATH';

-- gv_eligible: every submission on the working set, with the SM 19 columns. Submissions for
-- other conditions stay in, so a mismatch is visible, but they are never admitted.
--   condition_match   the submission's condition is in condition_ids (a set: any member is).
--   admitted_by   'svcv4_star_3_4': the condition matches and the SCV has 3 or 4 stars.
--                 'fallback_concordant': star_rule is 'fallback', the SCV has 1 or 2 stars, no
--                 submission for the condition has 3 or 4, and the variant's aggregate for a
--                 condition in condition_ids is criteria-provided, not conflicting, and on the
--                 same side as the SCV (P/LP, VUS or B/LB).
--                 NULL: not admitted; shown for context.
--   classification   the SCV's own.
--   reviewStatus  the admitting record's stars, as the bundles write them ('3 stars'); under
--                 fallback, the aggregate's.
--   mentions_vbc, cites_same_residue   hints for the curator's circularity check.
--   predictiveEvidenceOnly   for an LP: no clinical or functional code among codes_met.
CREATE OR REPLACE TEMP TABLE gv_eligible AS
WITH matched AS (
    SELECT s.*, coalesce(list_has_any(s.condition_traits, getvariable('condition_ids')), false)
        AS condition_match
    FROM gv_scv s
),
expert AS (
    SELECT DISTINCT variation_id FROM matched WHERE condition_match AND scv_stars >= 3
),
fallback AS (
    SELECT variation_id, cv_class(arg_max(classification, stars)) AS rcv_class, max(stars) AS rcv_stars
    FROM gv_rcv
    WHERE list_has_any(condition_traits, getvariable('condition_ids'))
      AND stars >= 1 AND NOT conflicting
    GROUP BY variation_id
),
admitted AS (
    SELECT
        m.*,
        CASE WHEN NOT m.condition_match THEN NULL
             WHEN m.scv_stars >= 3 THEN 'svcv4_star_3_4'
             WHEN coalesce(getvariable('star_rule'), 'strict') = 'fallback'
              AND m.scv_stars BETWEEN 1 AND 2
              AND m.variation_id NOT IN (SELECT variation_id FROM expert)
              AND class_side(m.classification) = class_side(f.rcv_class)
                 THEN 'fallback_concordant'
        END AS admitted_by,
        f.rcv_stars
    FROM matched m LEFT JOIN fallback f USING (variation_id)
)
SELECT
    a.* EXCLUDE (rcv_stars),
    stars_text(CASE WHEN a.admitted_by = 'fallback_concordant' THEN a.rcv_stars ELSE a.scv_stars END)
        AS reviewStatus,
    mentions_any(a.summary, getvariable('vbc_hgvs')) AS mentions_vbc,
    cites_same_residue(a.summary) AS cites_same_residue,
    CASE WHEN a.classification <> 'LP' OR len(a.codes_met) = 0 THEN NULL
         ELSE NOT list_has_any([acmg_base_code(c) FOR c IN a.codes_met], clinical_or_functional_codes())
    END AS predictiveEvidenceOnly
FROM admitted a;

------------------------------------------------------------------------------------------------
-- Part 3. Record lookups by variation id, in any gene
------------------------------------------------------------------------------------------------

-- clinvar_records: every submission (SCV) on the listed variations, with the variation's
-- top-level aggregate. Used by vbc_record and case_variant_lookup, which look variants up by id
-- rather than through the gene working set.
--   SELECT * FROM clinvar_records(['clinvar:458082'])
CREATE OR REPLACE TEMP MACRO clinvar_records(ids) AS TABLE
WITH pp AS (
    SELECT * FROM cv_pp WHERE list_contains(ids, subject)
),
vcv AS (
    SELECT
        p.subject AS variation_id,
        a.classification.name AS vcv_classification,
        list_extract([e.value_string FOR e IN a.extensions IF e.name = 'clinvarReviewStatus'], 1)
            AS vcv_review_status,
        vcv_review_status LIKE '%conflicting%' OR a.classification.name ILIKE 'conflicting%'
            AS vcv_conflicting
    FROM pp p JOIN cv_vcv a ON a.proposition = p.id
    WHERE p.id LIKE 'VCV%-G-PATH'
)
SELECT
    p.subject AS variation_id,
    replace(s.id, 'clinvar.submission:', '') AS scv_id,
    cv_class(s.classification.name) AS classification,
    stars_text(cv_stars(coalesce(
        list_extract([e.value_string FOR e IN s.extensions IF e.name = 'clinvarScvReviewStatus'], 1),
        s.quality.name))) AS reviewStatus,
    p.object AS condition_id,
    CASE WHEN p.object_section = 'condition'
         THEN (SELECT name FROM cv_condition WHERE id = p.object)
         ELSE (SELECT string_agg(c.name, '; ' ORDER BY c.name)
               FROM cv_condition_set cs, unnest(cs.concepts) AS t(m)
               JOIN cv_condition c ON c.id = m.id
               WHERE cs.id = p.object) END AS condition_name,
    s.description AS summary,
    acmg_codes(s.description) AS codes_met,
    v.vcv_classification,
    v.vcv_review_status,
    v.vcv_conflicting
FROM pp p
JOIN cv_scv s ON s.proposition = p.id
LEFT JOIN vcv v ON v.variation_id = p.subject
ORDER BY variation_id, scv_id;

------------------------------------------------------------------------------------------------
-- Part 4. Informative-variant candidates
------------------------------------------------------------------------------------------------

-- is_vbc: is this row the VBC itself (by its ClinVar id, or by how the VBC is written)?
CREATE OR REPLACE TEMP MACRO is_vbc(variation_id, hgvs_c, transcript_version) AS (
    coalesce(variation_id = getvariable('vbc_clinvar_id'), false)
    OR coalesce(list_has_any([hgvs_c, transcript_version || ':' || hgvs_c],
                             getvariable('vbc_hgvs')), false)
);

-- inf_candidates: the submissions on variants with a position on the transcript given, minus the
-- VBC, with the eligibility columns (gv_eligible). The inf_* queries each add their own window.
-- Pass the transcript with or without its version; NULL means the MANE transcript.
-- mane_hgvs_c shows the same variant on MANE, for windows read on another transcript.
--   SELECT * FROM inf_candidates(NULL) WHERE codon = 289
CREATE OR REPLACE TEMP MACRO inf_candidates(transcript) AS TABLE
SELECT
    g.variation_id, g.name, g.variation_type, g.transcript_version,
    g.hgvs_c, g.hgvs_p AS aminoAcid, g.c_pos, g.c_offset, g.codon, g.ref_aa, g.alt_aa,
    g.consequence,
    e.scv_id, e.submitter, e.classification, e.reviewStatus, e.admitted_by,
    e.mentions_vbc, e.cites_same_residue, e.predictiveEvidenceOnly,
    e.codes_met, e.codes_source, e.condition_name, e.condition_match,
    (SELECT m.hgvs_c FROM gv m
     WHERE m.variation_id = g.variation_id
       AND m.transcript = accession(getvariable('mane_transcript'))) AS mane_hgvs_c
FROM gv g
JOIN gv_eligible e USING (variation_id)
WHERE g.transcript = accession(coalesce(transcript, getvariable('mane_transcript')))
  AND NOT is_vbc(g.variation_id, g.hgvs_c, g.transcript_version);

-- ext_length: how many codons a stop-lost variant adds before the new stop, from its p. HGVS.
-- An unknown new stop ('?') gives NULL.
--   ext_length('p.Ter481GlnextTer12') -> 12
--   ext_length('p.*481Glnext*?') -> NULL
CREATE OR REPLACE TEMP MACRO ext_length(hgvs_p) AS (
    TRY_CAST(regexp_extract(hgvs_p, 'ext(?:Ter|\*)(\d+)', 1) AS INTEGER)
);

-- consequence_matches: does a variant's list of SO consequences fit a filter?
--   'ptc' (stop_gained, frameshift_variant), 'inframe' (in-frame insertions, deletions, indels),
--   'missense', 'synonymous', or 'any' (also when the filter is NULL).
--   consequence_matches(['stop_gained'], 'ptc') -> true
CREATE OR REPLACE TEMP MACRO consequence_matches(consequence, filter) AS (
    CASE coalesce(filter, 'any')
        WHEN 'ptc' THEN list_has_any(consequence, ['stop_gained', 'frameshift_variant'])
        WHEN 'inframe' THEN list_has_any(consequence,
                                         ['inframe_insertion', 'inframe_deletion', 'inframe_indel'])
        WHEN 'missense' THEN list_contains(consequence, 'missense_variant')
        WHEN 'synonymous' THEN list_contains(consequence, 'synonymous_variant')
        ELSE true
    END
);
