-- v13-aipl1.sql — v13 AIPL1 NM_014336.5:c.150C>T (p.Asp50=)
-- Query: inf_in_range.sql. SPL_INF: synonymous variants in the same exon, exon 2 (SM 12, SM 19).
--
-- Exon 2 bounds: NCBI RefSeq NM_014336.5, exon feature 114..293 with the CDS at 18..1172, so c.97..c.276.
--
-- Run from queries/clinvar-gkm/, after setting release_dir:
--   duckdb -cmd "SET VARIABLE release_dir='<release>'" -cmd ".read examples/v13-aipl1.sql" \
--          -cmd ".read setup.sql" -c ".read inf_in_range.sql"

SET VARIABLE gene_symbol = 'AIPL1';
SET VARIABLE mane_transcript = 'NM_014336.5';
SET VARIABLE vbc_hgvs = ['NM_014336.5:c.150C>T', 'c.150C>T'];
SET VARIABLE condition_ids = ['clinvar.trait:61387'];
SET VARIABLE c_start = 97;
SET VARIABLE c_end = 276;
SET VARIABLE consequence_filter = 'synonymous';
