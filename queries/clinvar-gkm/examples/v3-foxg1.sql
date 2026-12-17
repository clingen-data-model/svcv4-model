-- v3-foxg1.sql — v3 FOXG1 NM_005249.5:c.234_236del (p.Pro80del)
-- Query: inf_in_range.sql. CDS_INF: in-frame changes in the same GCC repeat tract (SM 10, SM 19).
--
-- Tract bounds: the GCC repeat starts at c.219 (ClinVar writes c.219GCC[n]); six reference copies end at c.236.
--
-- Run from queries/clinvar-gkm/, after setting release_dir:
--   duckdb -cmd "SET VARIABLE release_dir='<release>'" -cmd ".read examples/v3-foxg1.sql" \
--          -cmd ".read setup.sql" -c ".read inf_in_range.sql"

SET VARIABLE gene_symbol = 'FOXG1';
SET VARIABLE mane_transcript = 'NM_005249.5';
SET VARIABLE vbc_hgvs = ['NM_005249.5:c.234_236del', 'c.234_236del'];
SET VARIABLE condition_ids = ['clinvar.trait:6854'];
SET VARIABLE c_start = 219;
SET VARIABLE c_end = 236;
SET VARIABLE consequence_filter = 'inframe';
