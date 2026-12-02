# Affected (CLN_AFF)

**`CLN_AFF`** captures evidence from **affected individuals** carrying the VBC —
observations that the variant is seen in people who have the disease/condition
(MDE). Workflows exist for autosomal-dominant and for autosomal-recessive /
X-linked inheritance.

## What evidence to capture

Required for an Affected case (see the full
[applicability table](../../case-model.md)):

- `moi` — mode of inheritance.
- `pop_frq_points` — the population-frequency contribution.
- `sex` / `phenotypes` — proband sex and phenotypes (optional but encouraged).
- **`pheno_specificity_for_mde`** — how closely the phenotype(s) match what is
  expected for the MDE.
- **`testing.covers_all_genes_relevant_to_mde`** — whether the test covered all
  genes relevant to the MDE.
- `vbc` — the variant being classified (`id`, case-level `zygosity`).
- `additional_variant_exists` — whether another relevant variant is present.

Optional refinement factors ([Supplementary Material 4](https://docs.google.com/document/d/17XnPmgTpzgQ8hfzOZNCcXIBwnNwbVkP0KIv3Dw5Bz_M/edit)),
which downgrade a proband's category alongside testing thoroughness:

- `testing.non_genetic_etiology_excluded` — whether a non-genetic etiology for
  the proband's phenotype has been excluded (`TriState`; a sibling to
  `covers_all_genes_relevant_to_mde`).

Conditional:

- **`compound_het_variant`** — only for a biallelic evaluation where the VBC is
  heterozygous; its zygosity is fixed to `HET` and phase to `TRANS`. For
  biallelic scoring it also carries `co_occurrence_likelihood` — the gnomAD
  co-occurrence bucket (`<0.0001` / `>0.0001–0.01`, or `NOT_ASSESSED`) that
  SM 4's Table 2 uses to select a row, computed as
  (in-trans + unphased counts) / gnomAD v2 exome total.
- **`additional_variants`** — captured when `additional_variant_exists` is `TRUE`.

## Scoring

The points for `CLN_AFF` are produced by its workflow in
ClinGen CSpec; this model captures the evidence
the workflow consumes — including the two SM 4 factors above (the
co-occurrence bucket and the non-genetic-etiology flag), which are **captured,
not computed** here. See [Case model & applicability](../../case-model.md) for the
exact `CLN_AFF` field applicability and [Case & segregation data collection](../../../collecting/case/index.md)
for a worked example.

**Transcript gate (SM 4 Tables 1 and 2).** Points are assigned only when the exon(s) containing the
VBC are in all clinically relevant transcripts, and are halved when the exon is in most of them.
Record this as `vbc.exon_in_relevant_transcripts` (`ALL` / `MOST` / `FEW`); with `FEW` the row
does not apply. The rule is set out in the
[scoring map](../../../reference/scoring-map/clinical.md).

**Cancer hotspot row (SM 4 Table 1).** For a monoallelic MDE, a VBC reported 10 or more times in a
cancer hotspot database adds +2.0 to `CLN_AFF`, and 2 to 9 reports add +1.0. Record the count as
`vbc.cancer_hotspot_report_count`. The reference scorer adds the row once per VBC, not once per
proband; that reading is an open question for the authors.
