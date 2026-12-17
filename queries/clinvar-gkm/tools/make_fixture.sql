-- make_fixture.sql — cut a small ClinVar-GKM release for the tests.
--
-- Copies, for the genes listed, every row the queries can reach: the variations, their
-- pathogenicity propositions, the SCV / VCV / RCV records on those propositions, the conditions
-- and condition sets they cite, and the VRS alleles, copy-number variants and locations behind
-- the variations. submitter and sequenceReference are small and copied whole.
--
-- Run (from any directory):
--   duckdb -cmd "SET VARIABLE release_dir='<release>'; SET VARIABLE out_dir='<out>';
--                SET VARIABLE genes=['PAH','HNF4A','RS1'];" -c ".read queries/clinvar-gkm/tools/make_fixture.sql"
-- then copy <release>/manifest.json into <out>.

CREATE TEMP TABLE fx_gene AS
SELECT * FROM read_parquet(getvariable('release_dir') || '/gene.parquet')
WHERE list_contains(getvariable('genes'), name);

-- A variation belongs to a gene when its name carries "(GENE):" or its clinvarGeneList names the gene.
CREATE TEMP TABLE fx_variation AS
SELECT v.*
FROM read_parquet(getvariable('release_dir') || '/variation.parquet') v
WHERE list_bool_or([v.name LIKE '%(' || g || '):%' FOR g IN getvariable('genes')])
   OR len(list_intersect(
        flatten([[x.gene FOR x IN e.value_object_array] FOR e IN v.extensions IF e.name = 'clinvarGeneList']),
        (SELECT list(id) FROM fx_gene))) > 0;

CREATE TEMP TABLE fx_pp AS
SELECT * FROM read_parquet(getvariable('release_dir') || '/propositionPathogenicity.parquet')
WHERE subject IN (SELECT id FROM fx_variation);

CREATE TEMP TABLE fx_condition_set AS
WITH RECURSIVE sets(id) AS (
    SELECT object FROM fx_pp WHERE object_section = 'conditionSet'
    UNION
    SELECT c.id
    FROM sets s
    JOIN read_parquet(getvariable('release_dir') || '/conditionSet.parquet') cs ON cs.id = s.id,
         unnest(cs.concepts) AS t(c)
    WHERE c.section = 'conditionSet'
)
SELECT * FROM read_parquet(getvariable('release_dir') || '/conditionSet.parquet')
WHERE id IN (SELECT id FROM sets);

CREATE TEMP TABLE fx_condition AS
SELECT * FROM read_parquet(getvariable('release_dir') || '/condition.parquet')
WHERE id IN (SELECT object FROM fx_pp WHERE object_section = 'condition')
   OR id IN (SELECT c.id FROM fx_condition_set, unnest(concepts) AS t(c) WHERE c.section = 'condition');

CREATE TEMP TABLE fx_member AS
SELECT m.id, m.section FROM fx_variation, unnest(members) AS t(m);

CREATE TEMP TABLE fx_allele AS
SELECT * FROM read_parquet(getvariable('release_dir') || '/allele.parquet')
WHERE id IN (SELECT id FROM fx_member);

CREATE TEMP TABLE fx_cn_change AS
SELECT * FROM read_parquet(getvariable('release_dir') || '/copyNumberChange.parquet')
WHERE id IN (SELECT id FROM fx_member);

CREATE TEMP TABLE fx_cn_count AS
SELECT * FROM read_parquet(getvariable('release_dir') || '/copyNumberCount.parquet')
WHERE id IN (SELECT id FROM fx_member);

COPY fx_gene TO (getvariable('out_dir') || '/gene.parquet');
COPY fx_variation TO (getvariable('out_dir') || '/variation.parquet');
COPY fx_pp TO (getvariable('out_dir') || '/propositionPathogenicity.parquet');
COPY (SELECT * FROM read_parquet(getvariable('release_dir') || '/scv.parquet')
      WHERE proposition IN (SELECT id FROM fx_pp)) TO (getvariable('out_dir') || '/scv.parquet');
COPY (SELECT * FROM read_parquet(getvariable('release_dir') || '/vcv.parquet')
      WHERE proposition IN (SELECT id FROM fx_pp)) TO (getvariable('out_dir') || '/vcv.parquet');
COPY (SELECT * FROM read_parquet(getvariable('release_dir') || '/rcv.parquet')
      WHERE proposition IN (SELECT id FROM fx_pp)) TO (getvariable('out_dir') || '/rcv.parquet');
COPY fx_condition TO (getvariable('out_dir') || '/condition.parquet');
COPY fx_condition_set TO (getvariable('out_dir') || '/conditionSet.parquet');
COPY (SELECT * FROM read_parquet(getvariable('release_dir') || '/submitter.parquet'))
    TO (getvariable('out_dir') || '/submitter.parquet');
COPY fx_allele TO (getvariable('out_dir') || '/allele.parquet');
COPY fx_cn_change TO (getvariable('out_dir') || '/copyNumberChange.parquet');
COPY fx_cn_count TO (getvariable('out_dir') || '/copyNumberCount.parquet');
COPY (SELECT * FROM read_parquet(getvariable('release_dir') || '/location.parquet')
      WHERE id IN (SELECT location FROM fx_allele UNION SELECT location FROM fx_cn_change
                   UNION SELECT location FROM fx_cn_count)) TO (getvariable('out_dir') || '/location.parquet');
COPY (SELECT * FROM read_parquet(getvariable('release_dir') || '/sequenceReference.parquet'))
    TO (getvariable('out_dir') || '/sequenceReference.parquet');
