-- v19-tp53.sql — v19 TP53 NM_000546.6:c.641A>T (p.His214Leu)
-- Query: inf_same_codon.sql. MIS_INF: other missense changes at codon 214 (SM 6, SM 19).
--
-- Run from queries/clinvar-gkm/, after setting release_dir:
--   duckdb -cmd "SET VARIABLE release_dir='<release>'" -cmd ".read examples/v19-tp53.sql" \
--          -cmd ".read setup.sql" -c ".read inf_same_codon.sql"

SET VARIABLE gene_symbol = 'TP53';
SET VARIABLE mane_transcript = 'NM_000546.6';
SET VARIABLE vbc_hgvs = ['NM_000546.6:c.641A>T', 'c.641A>T', 'p.His214Leu'];
SET VARIABLE condition_ids = ['clinvar.trait:10539'];
SET VARIABLE codon = 214;
SET VARIABLE vbc_alt_aa = 'Leu';
