-- v6-nf1.sql — v6 NF1 NM_001042492.3:c.3496G>C (p.Gly1166Arg)
-- Query: inf_splice_site.sql. SPL_INF: other changes at the same last exon base, exon 26 (SM 6, SM 19).
--
-- Exon 26 ends at c.3496: NCBI RefSeq NM_001042492.3, exon feature 3648..3829 with the CDS at 334..8853.
--
-- Run from queries/clinvar-gkm/, after setting release_dir:
--   duckdb -cmd "SET VARIABLE release_dir='<release>'" -cmd ".read examples/v6-nf1.sql" \
--          -cmd ".read setup.sql" -c ".read inf_splice_site.sql"

SET VARIABLE gene_symbol = 'NF1';
SET VARIABLE mane_transcript = 'NM_001042492.3';
SET VARIABLE vbc_hgvs = ['NM_001042492.3:c.3496G>C', 'c.3496G>C', 'p.Gly1166Arg'];
SET VARIABLE condition_ids = ['clinvar.trait:5630'];
SET VARIABLE boundary_c_pos = 3496;
SET VARIABLE side = 'donor';
SET VARIABLE include_boundary_base = true;
