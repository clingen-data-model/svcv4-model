The epidemiology of a disease for one gene: how common the disease is, how penetrant, how it is inherited, and the other inputs from which the disease allele frequency threshold (DAFT) is calculated. Population evidence compares the variant's frequency with that threshold, and asks whether affected people would be expected in a population database at all, so a classification needs to show where those inputs came from.

The record is a plain VA-Spec `DataItem` with `name` `epidemiologyRecord`. It belongs to the gene and disease, not to one variant, so one record serves every variant classified against that disease. Its `value` holds the inputs as collected:

- `condition` and `gene` — the disease (MDE) and gene the figures apply to;
- `modeOfInheritance` — how the disease is inherited;
- `onset` — when the disease usually appears;
- `penetrance` — the expected penetrance;
- `prevalence` — how common the disease is in the population;
- `locusHeterogeneity` — the share of cases due to this gene;
- `allelicHeterogeneity` — the share of cases due to any single variant;
- `homozygotesExpectedInPopulationDatabases` — whether, given the disease's penetrance and severity, affected homozygous or hemizygous people would be expected in a population database.

Inputs the source does not give are left out, not filled with placeholders.

**Where it comes from.** Published estimates of disease prevalence and penetrance, or a threshold an expert group has already curated for the disease.

**What points to it.** The `daft` data item on a `POP_FRQ` line lists this record in `sourceRecords`; its `value` is the threshold itself, and the record shows what it was calculated from. The `homozygoteTally` data item under `POP_HMZ` also cites it. The variant's observed frequency comes from a separate record, a `CohortAlleleFrequencyStudyResult`.
