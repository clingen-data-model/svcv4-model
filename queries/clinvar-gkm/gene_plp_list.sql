-- gene_plp_list.sql — svcv4-clinvar-gkm:gene_plp_list:1.0
--
-- Finds:     every variant in the gene with a P or LP submission for the MDE's conditions, one row
--            per variant, with its VRS allele id for looking up frequencies.
-- Serves:    POP_FRQ, when the DAFT is set from known pathogenic variants (the most common credible
--            one sets the bar; SM 3).
-- Reads:     the working-set parameters (gene_symbol, mane_transcript, condition_ids, star_rule).
-- Curator:   the frequencies come from gnomAD, joined on vrs_allele_id; which variants are
--            credible for the DAFT.
--
-- Columns: variation_id, name, transcript_version, hgvs_c, hgvs_p (MANE), classification (P when any submission
-- says P, else LP), reviewStatus (the highest), admitted_by (svcv4_star_3_4 before
-- fallback_concordant; NULL when none is admitted), vrs_allele_id.

SELECT * FROM provenance('svcv4-clinvar-gkm:gene_plp_list:1.0');

WITH plp AS (
    SELECT
        variation_id,
        CASE WHEN bool_or(classification = 'P') THEN 'P' ELSE 'LP' END AS classification,
        stars_text(max(scv_stars)) AS reviewStatus,
        CASE WHEN bool_or(admitted_by = 'svcv4_star_3_4') THEN 'svcv4_star_3_4'
             WHEN bool_or(admitted_by = 'fallback_concordant') THEN 'fallback_concordant'
        END AS admitted_by
    FROM gv_eligible
    WHERE condition_match AND classification IN ('P', 'LP')
    GROUP BY variation_id
)
SELECT
    p.variation_id,
    g.name,
    g.transcript_version,
    g.hgvs_c,
    g.hgvs_p,
    p.classification,
    p.reviewStatus,
    p.admitted_by,
    (SELECT m.id FROM cv_variation v, unnest(v.members) AS t(m)
     WHERE v.id = p.variation_id AND m.section = 'allele' LIMIT 1) AS vrs_allele_id
FROM plp p
LEFT JOIN gv g
  ON g.variation_id = p.variation_id
 AND (g.transcript = accession(getvariable('mane_transcript')) OR g.transcript IS NULL)
ORDER BY g.c_pos NULLS LAST, p.variation_id;
