-- v4-hnf4a.sql — v4 HNF4A NM_175914.5:c.421del
-- Query: inf_in_range.sql. NUL_INF: PTCs in the same exon, exon 4, with NMD (SM 8, SM 19).
--
-- Exon 4 bounds: NCBI RefSeq NM_175914.5, exon feature 426..532 with the CDS at 107..1465, so c.320..c.426.
--
-- Run from queries/clinvar-gkm/, after setting release_dir:
--   duckdb -cmd "SET VARIABLE release_dir='<release>'" -cmd ".read examples/v4-hnf4a.sql" \
--          -cmd ".read setup.sql" -c ".read inf_in_range.sql"

SET VARIABLE gene_symbol = 'HNF4A';
SET VARIABLE mane_transcript = 'NM_175914.5';
SET VARIABLE vbc_hgvs = ['NM_175914.5:c.421del', 'c.421del'];
SET VARIABLE condition_ids = ['clinvar.trait:37052'];
SET VARIABLE c_start = 320;
SET VARIABLE c_end = 426;
SET VARIABLE consequence_filter = 'ptc';
