-- inf_same_codon.sql — svcv4-clinvar-gkm:inf_same_codon:1.0
--
-- Finds:     classified missense variants at the VBC's codon on the MANE transcript, other than
--            the VBC: the same amino-acid change made by a different nucleotide change, and
--            different amino-acid changes, with their Grantham distances.
-- Serves:    MIS_INF, all six leaves (SM 6, with SM 19 for who counts).
-- Reads:     codon, vbc_alt_aa (three letters, e.g. 'Arg'), and the working-set parameters
--            (gene_symbol, mane_transcript, condition_ids, star_rule, vbc_clinvar_id, vbc_hgvs).
-- Curator:   whether a candidate acts through splicing instead (it then belongs to SPL_INF);
--            circularity (mentions_vbc and cites_same_residue are hints); MIS_INF_MOTIF, which
--            needs the motif, is not found here.
--
-- suggested_leaf follows the rule page: a P/LP at a different amino acid needs a Grantham
-- distance no greater than the VBC's; a B/LB at a different amino acid needs one no smaller;
-- anything else is MIS_INF_OTHER. It is a suggestion; admitted_by says whether the variant counts.
--
-- Columns: variation_id, scv_id, transcript_version, hgvs_c, aminoAcid, aa ('same' | 'distinct'), granthamDistance,
-- vbcGranthamDistance, classification, reviewStatus, admitted_by, mentions_vbc,
-- cites_same_residue, predictiveEvidenceOnly, codes_met, codes_source, condition_name,
-- condition_match, submitter, suggested_leaf.

SELECT * FROM provenance('svcv4-clinvar-gkm:inf_same_codon:1.0');

WITH candidate AS (
    SELECT
        c.*,
        CASE WHEN c.alt_aa = getvariable('vbc_alt_aa') THEN 'same' ELSE 'distinct' END AS aa,
        grantham(c.ref_aa, c.alt_aa) AS granthamDistance,
        grantham(c.ref_aa, getvariable('vbc_alt_aa')) AS vbcGranthamDistance
    FROM inf_candidates(NULL) c
    WHERE c.codon = getvariable('codon')
      AND list_contains(c.consequence, 'missense_variant')
)
SELECT
    variation_id, scv_id, transcript_version, hgvs_c, aminoAcid, aa, granthamDistance, vbcGranthamDistance,
    classification, reviewStatus, admitted_by, mentions_vbc, cites_same_residue,
    predictiveEvidenceOnly, codes_met, codes_source, condition_name, condition_match, submitter,
    CASE
        WHEN classification IN ('P', 'LP') AND aa = 'same' THEN 'MIS_INF_PLP_SAME_AA'
        WHEN classification IN ('P', 'LP') AND granthamDistance <= vbcGranthamDistance
            THEN 'MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE'
        WHEN classification IN ('B', 'LB') AND aa = 'same' THEN 'MIS_INF_BLB_SAME_AA'
        WHEN classification IN ('B', 'LB') AND granthamDistance >= vbcGranthamDistance
            THEN 'MIS_INF_BLB_DISTINCT_AA_GRANTHAM_GE'
        ELSE 'MIS_INF_OTHER'
    END AS suggested_leaf
FROM candidate
ORDER BY admitted_by NULLS LAST, variation_id, scv_id;
