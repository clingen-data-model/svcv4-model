-- pkp2.sql — PKP2 NM_001005242.3:c.1379-2006C>A (NM_004572.4:c.1481C>A, p.Ser494Ter)
-- Query: inf_in_range.sql. NUL_INF and exon relevance: PTCs in the alternative exon (SM 8, SM 18, SM 19).
--
-- The alternative exon is exon 6 of NM_004572.4 (NCBI RefSeq exon feature 1425..1556, CDS at 47..2692),
-- so c.1379..c.1510 on that transcript; on MANE NM_001005242.3 it lies in intron 5.
-- Condition: Arrhythmogenic right ventricular dysplasia, picked with condition_lookup for MONDO:0016587.
--
-- Run from queries/clinvar-gkm/, after setting release_dir:
--   duckdb -cmd "SET VARIABLE release_dir='<release>'" -cmd ".read examples/pkp2.sql" \
--          -cmd ".read setup.sql" -c ".read inf_in_range.sql"

SET VARIABLE gene_symbol = 'PKP2';
SET VARIABLE mane_transcript = 'NM_001005242.3';
SET VARIABLE extra_transcripts = ['NM_004572.4'];
SET VARIABLE transcript = 'NM_004572.4';
SET VARIABLE vbc_hgvs = ['NM_001005242.3:c.1379-2006C>A', 'c.1379-2006C>A', 'NM_004572.4:c.1481C>A', 'c.1481C>A'];
SET VARIABLE condition_ids = ['clinvar.trait:6619'];
SET VARIABLE c_start = 1379;
SET VARIABLE c_end = 1510;
SET VARIABLE consequence_filter = 'ptc';
