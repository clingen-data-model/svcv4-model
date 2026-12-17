-- v29-rs1.sql — v29 RS1 NM_000330.4:c.53-713_78+266del (exon 2 deleted)
-- Query: inf_in_range.sql. NUL_INF: PTCs in the deleted exon, exon 2 (SM 13, SM 19).
--
-- Exon 2 bounds: NCBI RefSeq NM_000330.4, exon feature 93..118 with the CDS at 41..715, so c.53..c.78.
--
-- Run from queries/clinvar-gkm/, after setting release_dir:
--   duckdb -cmd "SET VARIABLE release_dir='<release>'" -cmd ".read examples/v29-rs1.sql" \
--          -cmd ".read setup.sql" -c ".read inf_in_range.sql"

SET VARIABLE gene_symbol = 'RS1';
SET VARIABLE mane_transcript = 'NM_000330.4';
SET VARIABLE vbc_hgvs = ['c.53-713_78+266del'];
SET VARIABLE condition_ids = ['clinvar.trait:6163'];
SET VARIABLE c_start = 53;
SET VARIABLE c_end = 78;
SET VARIABLE consequence_filter = 'ptc';
