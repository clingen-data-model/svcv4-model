-- inf_in_range.sql — svcv4-clinvar-gkm:inf_in_range:1.0
--
-- Finds:     classified variants whose first position lies in a c. range on one transcript, other
--            than the VBC, optionally only those of one consequence. The curator chooses the range
--            for the path being worked; the README lists the range to pass for each path.
-- Serves:    NUL_INF (PTCs in the same exon, with NMD; SM 8, 9, 13), CDS_INF (PTCs between the VBC
--            and an alternative Met, or downstream of the VBC; in-frame changes in the same region
--            or repeat tract; SM 8–10, 15), SPL_INF B/LB in the same exon or intron (SM 12),
--            REG_INF and NCG_INF regions (SM 17), and the PRD_INIT reference points.
-- Reads:     c_start, c_end (inclusive, on the first c. position), consequence_filter ('ptc' =
--            stop_gained or frameshift_variant, 'inframe', 'missense', 'synonymous', 'any'),
--            include_intronic (default false: rows with an intronic offset are dropped),
--            transcript (default mane_transcript; list a non-MANE transcript in extra_transcripts
--            too), and the working-set parameters.
-- Curator:   NMD, exon numbering, the repeat length's direction, the mechanism, and whether a
--            variant's effect matches the path; circularity (mentions_vbc and cites_same_residue
--            are hints).
--
-- Columns: variation_id, scv_id, transcript_version (the version ClinVar uses), position (c. HGVS on it), mane_hgvs_c, aminoAcid,
-- consequence, c_pos, c_offset, classification, reviewStatus, admitted_by, mentions_vbc,
-- cites_same_residue, predictiveEvidenceOnly, codes_met, codes_source, condition_name,
-- condition_match, submitter.

SELECT * FROM provenance('svcv4-clinvar-gkm:inf_in_range:1.0');

SELECT
    variation_id, scv_id, transcript_version, hgvs_c AS position, mane_hgvs_c, aminoAcid, consequence, c_pos, c_offset,
    classification, reviewStatus, admitted_by, mentions_vbc, cites_same_residue,
    predictiveEvidenceOnly, codes_met, codes_source, condition_name, condition_match, submitter
FROM inf_candidates(getvariable('transcript'))
WHERE c_pos BETWEEN getvariable('c_start') AND getvariable('c_end')
  AND (coalesce(getvariable('include_intronic'), false) OR c_offset = 0)
  AND consequence_matches(consequence, getvariable('consequence_filter'))
ORDER BY c_pos, c_offset, admitted_by NULLS LAST, variation_id, scv_id;
