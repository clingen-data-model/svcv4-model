-- v22-f8.sql — v22 F8 NM_000132.4:c.1420G>C (p.Gly474Arg)
-- Query: inf_same_codon.sql. MIS_INF: other missense changes at codon 474 (SM 6, SM 19).
--
-- Run from queries/clinvar-gkm/, after setting release_dir:
--   duckdb -cmd "SET VARIABLE release_dir='<release>'" -cmd ".read examples/v22-f8.sql" \
--          -cmd ".read setup.sql" -c ".read inf_same_codon.sql"

SET VARIABLE gene_symbol = 'F8';
SET VARIABLE mane_transcript = 'NM_000132.4';
SET VARIABLE vbc_hgvs = ['NM_000132.4:c.1420G>C', 'c.1420G>C'];
SET VARIABLE condition_ids = ['clinvar.trait:2126'];
SET VARIABLE codon = 474;
SET VARIABLE vbc_alt_aa = 'Arg';
