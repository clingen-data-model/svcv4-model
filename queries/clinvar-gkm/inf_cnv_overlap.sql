-- inf_cnv_overlap.sql — svcv4-clinvar-gkm:inf_cnv_overlap:1.0
--
-- Finds:     classified deletions, duplications and copy-number variants in the gene working set
--            whose GRCh38 location overlaps a range, other than the VBC, with the part that
--            overlaps and every gene each one touches.
-- Serves:    NUL_INF and CDS_INF for exon deletions and duplications (SM 13, SM 14), and the
--            whole-gene deletion of a non-coding RNA gene (SM 17), with SM 19 for who counts.
-- Reads:     grch38_chrom (a RefSeq accession, e.g. 'NC_000012.12'), grch38_start and
--            grch38_end (1-based, inclusive, as genome browsers show them), cnv_direction
--            ('loss' | 'gain' | 'any'), min_length (default 50 bp, so small indels, which
--            inf_in_range covers, stay out), and the working-set parameters.
-- Curator:   whether a duplication is in tandem, and NMD (SM 13, SM 14); whether the other genes a
--            variant touches matter (multi_gene).
--
-- A variant whose ends ClinVar gives only as ranges is placed at its widest known extent.
--
-- Columns: variation_id, scv_id, name, variation_type, direction, location_start, location_end (1-based),
-- length,
-- overlap_start, overlap_end, genes_overlapped, multi_gene, classification, reviewStatus,
-- admitted_by, mentions_vbc, codes_met, codes_source, condition_name, condition_match, submitter.

SELECT * FROM provenance('svcv4-clinvar-gkm:inf_cnv_overlap:1.0');

WITH member_location AS (
    -- VRS locations are interbase (0-based start); shift the start to 1-based.
    SELECT
        v.variation_id,
        sr.name AS chrom,
        coalesce(l.start, l.start_min, l.start_max) + 1 AS location_start,
        coalesce(l."end", l.end_max, l.end_min) AS location_end
    FROM (SELECT DISTINCT variation_id FROM gv) v
    JOIN cv_variation cv ON cv.id = v.variation_id, unnest(cv.members) AS t(m)
    JOIN (SELECT id, location FROM cv_allele
          UNION ALL SELECT id, location FROM cv_cn_change
          UNION ALL SELECT id, location FROM cv_cn_count) member ON member.id = m.id
    JOIN cv_location l ON l.id = member.location
    JOIN cv_sequence_reference sr ON sr.id = l.sequenceReference
),
cnv AS (
    SELECT DISTINCT ON (g.variation_id)
        g.variation_id, g.name, g.variation_type, g.genes,
        ml.location_start, ml.location_end,
        ml.location_end - ml.location_start + 1 AS length,
        CASE WHEN g.variation_type = 'Deletion' OR g.variation_type ILIKE '%loss%' THEN 'loss'
             WHEN g.variation_type = 'Duplication' OR g.variation_type ILIKE '%gain%' THEN 'gain'
        END AS direction
    FROM gv g JOIN member_location ml USING (variation_id)
    WHERE ml.chrom = getvariable('grch38_chrom')
      AND ml.location_start <= getvariable('grch38_end')
      AND ml.location_end >= getvariable('grch38_start')
)
SELECT
    c.variation_id, e.scv_id, c.name, c.variation_type, c.direction,
    c.location_start, c.location_end, c.length,
    greatest(c.location_start, getvariable('grch38_start')) AS overlap_start,
    least(c.location_end, getvariable('grch38_end')) AS overlap_end,
    c.genes AS genes_overlapped,
    len(c.genes) > 1 AS multi_gene,
    e.classification, e.reviewStatus, e.admitted_by, e.mentions_vbc, e.codes_met, e.codes_source,
    e.condition_name, e.condition_match, e.submitter
FROM cnv c
JOIN gv_eligible e USING (variation_id)
WHERE c.direction IS NOT NULL
  AND c.length >= coalesce(getvariable('min_length'), 50)
  AND coalesce(getvariable('cnv_direction'), 'any') IN ('any', c.direction)
  AND NOT is_vbc(c.variation_id, NULL, NULL)
ORDER BY c.location_start, e.admitted_by NULLS LAST, c.variation_id, e.scv_id;
