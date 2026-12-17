-- v16-dysf.sql — v16 DYSF NM_001130987.2:c.5626G>A (p.Asp1876Asn)
-- Query: inf_same_codon.sql. MIS_INF: other missense changes at codon 1876 (SM 6, SM 19).
--
-- The one candidate the bundle cites, p.Asp1876His, is a one-star LP whose summary rests on other
-- pathogenic variants at this residue (cites_same_residue), the VBC among them.
--
-- Run from queries/clinvar-gkm/, after setting release_dir:
--   duckdb -cmd "SET VARIABLE release_dir='<release>'" -cmd ".read examples/v16-dysf.sql" \
--          -cmd ".read setup.sql" -c ".read inf_same_codon.sql"

SET VARIABLE gene_symbol = 'DYSF';
SET VARIABLE mane_transcript = 'NM_001130987.2';
SET VARIABLE vbc_hgvs = ['NM_001130987.2:c.5626G>A', 'c.5626G>A', 'p.Asp1876Asn'];
SET VARIABLE condition_ids = ['clinvar.trait:9484'];
SET VARIABLE codon = 1876;
SET VARIABLE vbc_alt_aa = 'Asn';
