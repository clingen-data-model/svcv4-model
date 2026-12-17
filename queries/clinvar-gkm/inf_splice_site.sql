-- inf_splice_site.sql — svcv4-clinvar-gkm:inf_splice_site:1.0
--
-- Finds:     classified variants at the same exon boundary as the VBC, at chosen intronic offsets
--            (by default the canonical ±1 and ±2), and optionally the exon's boundary base itself.
-- Serves:    SPL_INF (SM 6 splice paths, SM 11, SM 12). Same-exon or same-intron B/LB variants
--            further away go through inf_in_range.
-- Reads:     boundary_c_pos (the exon's last base for a donor, its first base for an acceptor),
--            side ('donor' | 'acceptor'), offsets (default [1, 2] for a donor, [-1, -2] for an
--            acceptor), include_boundary_base (default false), transcript (default
--            mane_transcript), and the working-set parameters.
-- Curator:   whether the variant disrupts the same splice event, and that its splice prediction
--            is no stronger than the VBC's; circularity (mentions_vbc, cites_same_residue).
--
-- Columns: variation_id, scv_id, exonAndMotif (e.g. 'c.5005+1'), transcript_version, position, mane_hgvs_c,
-- consequence, c_offset, classification, reviewStatus, admitted_by, mentions_vbc,
-- cites_same_residue, predictiveEvidenceOnly, codes_met, codes_source, condition_name,
-- condition_match, submitter.

SELECT * FROM provenance('svcv4-clinvar-gkm:inf_splice_site:1.0');

SELECT
    variation_id, scv_id,
    'c.' || c_pos || CASE WHEN c_offset > 0 THEN '+' || c_offset
                          WHEN c_offset < 0 THEN c_offset::VARCHAR ELSE '' END AS exonAndMotif,
    transcript_version, hgvs_c AS position, mane_hgvs_c, consequence, c_offset,
    classification, reviewStatus, admitted_by, mentions_vbc, cites_same_residue,
    predictiveEvidenceOnly, codes_met, codes_source, condition_name, condition_match, submitter
FROM inf_candidates(getvariable('transcript'))
WHERE c_pos = getvariable('boundary_c_pos')
  AND (list_contains(coalesce(getvariable('offsets'),
                              CASE getvariable('side') WHEN 'acceptor' THEN [-1, -2] ELSE [1, 2] END),
                     c_offset)
       OR (coalesce(getvariable('include_boundary_base'), false) AND c_offset = 0))
ORDER BY c_offset, admitted_by NULLS LAST, variation_id, scv_id;
