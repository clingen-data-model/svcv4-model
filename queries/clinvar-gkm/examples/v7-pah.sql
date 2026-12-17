-- v7-pah.sql — v7 PAH NM_000277.3:c.865G>A (p.Gly289Arg)
-- Query: inf_same_codon.sql. MIS_INF: other missense changes at codon 289 (SM 6, SM 19).
--
-- Run from queries/clinvar-gkm/, after setting release_dir:
--   duckdb -cmd "SET VARIABLE release_dir='<release>'" -cmd ".read examples/v7-pah.sql" \
--          -cmd ".read setup.sql" -c ".read inf_same_codon.sql"

SET VARIABLE gene_symbol = 'PAH';
SET VARIABLE mane_transcript = 'NM_000277.3';
SET VARIABLE vbc_clinvar_id = 'clinvar:458082';
SET VARIABLE vbc_hgvs = ['NM_000277.3:c.865G>A', 'c.865G>A', 'p.Gly289Arg'];
SET VARIABLE condition_ids = ['clinvar.trait:3795'];
SET VARIABLE codon = 289;
SET VARIABLE vbc_alt_aa = 'Arg';
