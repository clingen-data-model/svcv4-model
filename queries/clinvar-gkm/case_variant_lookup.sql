-- case_variant_lookup.sql — svcv4-clinvar-gkm:case_variant_lookup:1.0
--
-- Finds:     the ClinVar record of each variant named in a case: a second allele in trans, or a
--            variant that may explain the case instead of the VBC. They can be in any gene.
-- Serves:    CLN_AFF biallelic case types (the second allele's classification), CLN_ALT SAME_ONE
--            and SAME_REC (the alternative variant's classification) (SM 4).
-- Reads:     case_variant_ids (ClinVar variation ids, e.g. ['clinvar:596']); vbc_hgvs, for the
--            circularity hints.
-- Curator:   phase, zygosity and the case details come from the case report, not from ClinVar;
--            the circularity value is the curator's (mentions_vbc and cites_same_residue are hints).
--
-- Columns: the vbc_record columns, plus mentions_vbc and cites_same_residue.

SELECT * FROM provenance('svcv4-clinvar-gkm:case_variant_lookup:1.0');

SELECT
    r.*,
    mentions_any(r.summary, getvariable('vbc_hgvs')) AS mentions_vbc,
    cites_same_residue(r.summary) AS cites_same_residue
FROM clinvar_records(coalesce(getvariable('case_variant_ids'), []::VARCHAR[])) r;
