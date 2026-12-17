-- condition_lookup.sql — svcv4-clinvar-gkm:condition_lookup:1.0
--
-- Finds:     ClinVar trait ids that may stand for the MDE's condition, so the curator can set
--            condition_ids for the other queries.
-- Serves:    no code directly; every informative-variant query reads condition_ids (SM 19 asks for
--            the same MDE, or an allelic MDE with the same mechanism).
-- Reads:     condition_query (a MONDO id such as 'MONDO:0009861', or name text such as
--            'phenylketonuria'), gene_symbol (to count how often the gene's submissions use each
--            trait), and the working-set parameters setup.sql reads.
-- Curator:   picks the traits that fit the MDE and copies them into condition_ids. This query
--            does not set it.
--
-- Why trait ids, not MONDO ids (Larry, 2026-12-16): ClinVar-GKM links its traits to MONDO only
-- as relatedMatch, so following MONDO automatically could pull in a broader or narrower disease.
-- The curator makes that call once, here, and the other queries take the ids as given.
--
-- Columns: condition_id, condition_name, mondo_mappings, match_type ('mapping' when the MONDO id
-- is among the trait's mappings, 'name' when the text is in its name or aliases),
-- scv_count_in_gene. Sorted by scv_count_in_gene, most used first.

SELECT * FROM provenance('svcv4-clinvar-gkm:condition_lookup:1.0');

WITH trait AS (
    SELECT
        c.id AS condition_id,
        c.name AS condition_name,
        c.aliases,
        [ 'MONDO:' || m.coding.code
          FOR m IN coalesce(c.mappings, [])
          IF m.coding.system LIKE '%mondo%' ] AS mondo_mappings
    FROM cv_condition c
),
matched AS (
    SELECT
        t.*,
        CASE
            WHEN list_contains(t.mondo_mappings, upper(getvariable('condition_query'))) THEN 'mapping'
            WHEN t.condition_name ILIKE '%' || getvariable('condition_query') || '%'
              OR list_bool_or([a ILIKE '%' || getvariable('condition_query') || '%'
                               FOR a IN coalesce(t.aliases, [])]) THEN 'name'
        END AS match_type
    FROM trait t
)
SELECT
    m.condition_id,
    m.condition_name,
    m.mondo_mappings,
    m.match_type,
    (SELECT count(*) FROM gv_scv s WHERE list_contains(s.condition_traits, m.condition_id))
        AS scv_count_in_gene
FROM matched m
WHERE m.match_type IS NOT NULL
ORDER BY scv_count_in_gene DESC, m.condition_name;
