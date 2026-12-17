-- inf_stop_lost.sql — svcv4-clinvar-gkm:inf_stop_lost:1.0
--
-- Finds:     classified stop-lost variants in the gene on the MANE transcript, other than the VBC,
--            with the length of the extension each one makes.
-- Serves:    NUL_INF and CDS_INF on the stop-lost paths (SM 16, with SM 19 for who counts).
-- Reads:     the working-set parameters only (gene_symbol, mane_transcript, condition_ids,
--            star_rule, vbc_clinvar_id, vbc_hgvs).
-- Curator:   whether an extension is equivalent to the VBC's, and the polyA signal; circularity
--            (mentions_vbc and cites_same_residue are hints).
--
-- Columns: variation_id, scv_id, transcript_version, position, aminoAcid, extension_length, consequence,
-- classification, reviewStatus, admitted_by, mentions_vbc, cites_same_residue,
-- predictiveEvidenceOnly, codes_met, codes_source, condition_name, condition_match, submitter.

SELECT * FROM provenance('svcv4-clinvar-gkm:inf_stop_lost:1.0');

SELECT
    variation_id, scv_id, transcript_version, hgvs_c AS position, aminoAcid, ext_length(aminoAcid) AS extension_length,
    consequence, classification, reviewStatus, admitted_by, mentions_vbc, cites_same_residue,
    predictiveEvidenceOnly, codes_met, codes_source, condition_name, condition_match, submitter
FROM inf_candidates(NULL)
WHERE list_contains(consequence, 'stop_lost')
ORDER BY c_pos, admitted_by NULLS LAST, variation_id, scv_id;
