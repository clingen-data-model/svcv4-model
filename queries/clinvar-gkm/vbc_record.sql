-- vbc_record.sql — svcv4-clinvar-gkm:vbc_record:1.0
--
-- Finds:     the VBC's own ClinVar record: every submission (SCV) on it, and its aggregate.
-- Serves:    the VBC's identity on every evidence line; CLN_CCS (SM 4), where the VBC is reported
--            as P/LP elsewhere; and the circularity check (SM 19), since the other queries flag
--            summaries that name the VBC as written here.
-- Reads:     vbc_clinvar_id; when it is NULL, vbc_hgvs, matched against the c. HGVS in the gene
--            working set (gene_symbol, mane_transcript). A new VBC that ClinVar does not have
--            returns no rows.
-- Curator:   nothing to decide here; the rows are the record as ClinVar holds it.
--
-- Columns: variation_id, scv_id, classification, reviewStatus, condition_id, condition_name,
-- summary, codes_met, vcv_classification, vcv_review_status, vcv_conflicting.

SELECT * FROM provenance('svcv4-clinvar-gkm:vbc_record:1.0');

SELECT *
FROM clinvar_records(
    CASE WHEN getvariable('vbc_clinvar_id') IS NOT NULL THEN [getvariable('vbc_clinvar_id')]
         ELSE coalesce(
             (SELECT list(DISTINCT variation_id) FROM gv
              WHERE list_has_any([hgvs_c, transcript_version || ':' || hgvs_c],
                                 getvariable('vbc_hgvs'))),
             []::VARCHAR[]) END);
