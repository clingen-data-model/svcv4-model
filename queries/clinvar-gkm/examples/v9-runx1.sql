-- v9-runx1.sql — v9 RUNX1 NM_001754.5:c.1412_1413dup (p.Leu472AlafsTer123)
-- Query: inf_in_range.sql. CDS_INF: PTCs downstream of the VBC, up to the native stop (SM 9, SM 19).
--
-- Native stop: NCBI RefSeq NM_001754.5, CDS 195..1637, so the stop codon ends at c.1443.
--
-- Run from queries/clinvar-gkm/, after setting release_dir:
--   duckdb -cmd "SET VARIABLE release_dir='<release>'" -cmd ".read examples/v9-runx1.sql" \
--          -cmd ".read setup.sql" -c ".read inf_in_range.sql"

SET VARIABLE gene_symbol = 'RUNX1';
SET VARIABLE mane_transcript = 'NM_001754.5';
SET VARIABLE vbc_hgvs = ['NM_001754.5:c.1412_1413dup', 'c.1412_1413dup'];
SET VARIABLE condition_ids = ['clinvar.trait:53344'];
SET VARIABLE c_start = 1412;
SET VARIABLE c_end = 1443;
SET VARIABLE consequence_filter = 'ptc';
