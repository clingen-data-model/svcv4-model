-- v24-mecp2.sql — v24 MECP2 NM_001110792.2:c.907_1080del (p.Ile305_Ser362del)
-- Query: inf_in_range.sql. CDS_INF: in-frame changes within the deleted region (SM 10, SM 19).
--
-- Range: the VBC's own deletion, c.907..c.1080 on NM_001110792.2.
-- Condition: Rett syndrome, picked with condition_lookup for MONDO:0010726. The two in-frame
-- deletions the bundle lists were classified for another condition, so they show with
-- condition_match false and are not admitted.
--
-- Run from queries/clinvar-gkm/, after setting release_dir:
--   duckdb -cmd "SET VARIABLE release_dir='<release>'" -cmd ".read examples/v24-mecp2.sql" \
--          -cmd ".read setup.sql" -c ".read inf_in_range.sql"

SET VARIABLE gene_symbol = 'MECP2';
SET VARIABLE mane_transcript = 'NM_001110792.2';
SET VARIABLE vbc_hgvs = ['NM_001110792.2:c.907_1080del', 'c.907_1080del'];
SET VARIABLE condition_ids = ['clinvar.trait:3622'];
SET VARIABLE c_start = 907;
SET VARIABLE c_end = 1080;
SET VARIABLE consequence_filter = 'inframe';
