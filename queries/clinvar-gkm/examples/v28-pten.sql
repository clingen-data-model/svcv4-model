-- v28-pten.sql — v28 PTEN NM_000314.8:c.802-3T>A
-- Query: inf_in_range.sql. SPL_INF: variants in the same intron, intron 7 (SM 12, SM 19).
--
-- Intron 7 lies between exon 7 (ends c.801) and exon 8 (starts c.802): NCBI RefSeq NM_000314.8,
-- CDS at 846..2057. Intronic positions are written from c.801 (c.801+n) or c.802 (c.802-n).
--
-- Run from queries/clinvar-gkm/, after setting release_dir:
--   duckdb -cmd "SET VARIABLE release_dir='<release>'" -cmd ".read examples/v28-pten.sql" \
--          -cmd ".read setup.sql" -c ".read inf_in_range.sql"

SET VARIABLE gene_symbol = 'PTEN';
SET VARIABLE mane_transcript = 'NM_000314.8';
SET VARIABLE vbc_hgvs = ['NM_000314.8:c.802-3T>A', 'c.802-3T>A'];
SET VARIABLE condition_ids = ['clinvar.trait:10363'];
SET VARIABLE c_start = 801;
SET VARIABLE c_end = 802;
SET VARIABLE consequence_filter = 'any';
SET VARIABLE include_intronic = true;
