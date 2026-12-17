-- v2-atm.sql — v2 ATM NM_000051.4:c.5005+1G>A
-- Query: inf_splice_site.sql. SPL_INF: variants at the same donor, exon 33 (SM 11, SM 19).
--
-- Exon 33 ends at c.5005: NCBI RefSeq NM_000051.4, exon feature 5060..5155 with the CDS at 151..9321.
--
-- Run from queries/clinvar-gkm/, after setting release_dir:
--   duckdb -cmd "SET VARIABLE release_dir='<release>'" -cmd ".read examples/v2-atm.sql" \
--          -cmd ".read setup.sql" -c ".read inf_splice_site.sql"

SET VARIABLE gene_symbol = 'ATM';
SET VARIABLE mane_transcript = 'NM_000051.4';
SET VARIABLE vbc_hgvs = ['NM_000051.4:c.5005+1G>A', 'c.5005+1G>A'];
SET VARIABLE condition_ids = ['clinvar.trait:76330'];
SET VARIABLE boundary_c_pos = 5005;
SET VARIABLE side = 'donor';
