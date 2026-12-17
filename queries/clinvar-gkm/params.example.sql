-- params.example.sql — the parameters, set for PAH c.865G>A (p.Gly289Arg), practice variant v7.
--
-- Copy this file, change the values for your VBC, then run, from queries/clinvar-gkm/:
--   duckdb -cmd ".read my-params.sql" -cmd ".read setup.sql" -c ".read inf_same_codon.sql"
-- Not every query reads every parameter; each query's header lists the ones it reads.

-- Where the unpacked ClinVar-GKM parquet release lives (the folder holding manifest.json).
SET VARIABLE release_dir = '/path/to/clinvar-gkm-data/1.3/2026-12-15';

-- The VBC's gene, as ClinVar writes it in variation names: "NM_000277.3(PAH):c.865G>C ...".
SET VARIABLE gene_symbol = 'PAH';

-- The MANE Select transcript. Positions are read from ClinVar's HGVS on it; the version may differ.
SET VARIABLE mane_transcript = 'NM_000277.3';

-- Other transcripts to read positions on, e.g. one that carries an alternative exon. Usually none.
SET VARIABLE extra_transcripts = []::VARCHAR[];

-- The VBC's ClinVar variation id. Leave NULL for a VBC ClinVar does not have.
SET VARIABLE vbc_clinvar_id = 'clinvar:458082';

-- How the VBC is written, for spotting summaries that name it (possible circularity).
SET VARIABLE vbc_hgvs = ['NM_000277.3:c.865G>A', 'c.865G>A', 'p.Gly289Arg', 'p.G289R'];

-- The ClinVar trait ids for the MDE, picked with condition_lookup.sql. Add allelic MDEs that share
-- the mechanism.
SET VARIABLE condition_ids = ['clinvar.trait:3795'];

-- 'strict': only SCVs at 3 or 4 stars count (the SM 19 wording).
-- 'fallback': a 1 or 2 star SCV also counts when the variant has no 3 or 4 star SCV for the
--             condition, and its aggregate for the condition is criteria-provided, not
--             conflicting, and on the same side (P/LP, VUS or B/LB).
SET VARIABLE star_rule = 'strict';

-- Window parameters. Each query reads only its own; see its header.
SET VARIABLE codon = 289;            -- inf_same_codon: the VBC's codon on the MANE transcript
SET VARIABLE vbc_alt_aa = 'Arg';     -- inf_same_codon: the VBC's new amino acid (three letters)
