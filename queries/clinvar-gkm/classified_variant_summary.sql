-- classified_variant_summary.sql — svcv4-clinvar-gkm:classified_variant_summary:1.0
--
-- Finds:     for each exon or region the curator lists, how many classified variants it holds,
--            in two sets of counts: every variant by its ClinVar aggregate (any review level, any
--            condition), and the variants that count under SM 19 for the MDE.
-- Serves:    PRD_MECH_EXON_REL and the shared exon-relevance steps (SM 18). The result is a
--            classifiedVariantSummaryRecord; its settings (gene, transcript, variant types, the
--            regions) are this query's parameters, and the provenance row records them.
-- Reads:     ranges (a list of {label, c_start, c_end}, inclusive c. positions), transcript
--            (default mane_transcript), consequence_filter (the variant types counted; as in
--            inf_in_range, default 'any'), include_intronic (default false), and the working-set
--            parameters.
-- Curator:   nothing to decide here; the counts feed the exon-relevance judgement.
--
-- Columns: label, c_start, c_end, variants_in_range, all_plp, all_plp_conflicting, all_vus,
-- all_blb, all_flagged_only, eligible_plp, eligible_blb, highest_review_status.
--   all_*        by the variant's aggregate (VCV): P/LP, conflicting with a P/LP submission, VUS,
--                B/LB, or only flagged submissions. Other aggregates are not counted.
--   eligible_*   distinct variants with a P/LP (or B/LB) submission admitted under star_rule.

SELECT * FROM provenance('svcv4-clinvar-gkm:classified_variant_summary:1.0');

WITH region AS (
    SELECT r.label, r.c_start, r.c_end, row_number() OVER () AS region_order
    FROM (SELECT unnest(getvariable('ranges')) AS r)
),
in_region AS (
    SELECT DISTINCT r.label, g.variation_id
    FROM region r
    JOIN gv g
      ON g.transcript = accession(coalesce(getvariable('transcript'), getvariable('mane_transcript')))
     AND g.c_pos BETWEEN r.c_start AND r.c_end
     AND (coalesce(getvariable('include_intronic'), false) OR g.c_offset = 0)
     AND consequence_matches(g.consequence, getvariable('consequence_filter'))
),
per_variant AS (
    SELECT
        i.label, i.variation_id,
        cv_class(v.classification) AS aggregate,
        coalesce(v.conflicting, false) AS conflicting,
        (SELECT bool_or(s.classification IN ('P', 'LP')) FROM gv_scv s
         WHERE s.variation_id = i.variation_id) AS has_plp_submission,
        (SELECT bool_and(s.review_status = 'flagged submission') FROM gv_scv s
         WHERE s.variation_id = i.variation_id) AS flagged_only,
        (SELECT max(s.scv_stars) FROM gv_scv s WHERE s.variation_id = i.variation_id) AS stars,
        (SELECT bool_or(e.admitted_by IS NOT NULL AND e.classification IN ('P', 'LP'))
         FROM gv_eligible e WHERE e.variation_id = i.variation_id) AS eligible_plp,
        (SELECT bool_or(e.admitted_by IS NOT NULL AND e.classification IN ('B', 'LB'))
         FROM gv_eligible e WHERE e.variation_id = i.variation_id) AS eligible_blb
    FROM in_region i
    LEFT JOIN gv_vcv v USING (variation_id)
)
SELECT
    r.label, r.c_start, r.c_end,
    count(p.variation_id) AS variants_in_range,
    count(*) FILTER (WHERE p.aggregate IN ('P', 'LP') AND NOT p.conflicting) AS all_plp,
    count(*) FILTER (WHERE p.conflicting AND p.has_plp_submission) AS all_plp_conflicting,
    count(*) FILTER (WHERE p.aggregate = 'VUS' AND NOT p.conflicting) AS all_vus,
    count(*) FILTER (WHERE p.aggregate IN ('B', 'LB') AND NOT p.conflicting) AS all_blb,
    count(*) FILTER (WHERE p.flagged_only) AS all_flagged_only,
    count(*) FILTER (WHERE p.eligible_plp) AS eligible_plp,
    count(*) FILTER (WHERE p.eligible_blb) AS eligible_blb,
    stars_text(max(p.stars)) AS highest_review_status
FROM region r
LEFT JOIN per_variant p USING (label)
GROUP BY r.label, r.c_start, r.c_end, r.region_order
ORDER BY r.region_order;
