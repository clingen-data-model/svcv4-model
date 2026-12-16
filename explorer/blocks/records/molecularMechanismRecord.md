The molecular mechanism by which variants in the gene cause the disease, and how firmly that mechanism is established. Predictive evidence about a variant's effect only counts in full when that effect matches the disease mechanism, so a classification needs the mechanism and its level of support.

The record is a plain VA-Spec `DataItem` with `name` `molecularMechanismRecord`. It belongs to the gene and disease, not to one variant. Its `value` holds:

- `condition` and `gene` — the disease (MDE) and gene the mechanism applies to;
- `mechanism` — the kind of mechanism, such as loss of function;
- `confidence` — how well established that mechanism is, on the GenCC scale: Established, Likely, Suspected or Uncertain;
- `geneDiseaseValidity` — the gene-disease validity of the pair, e.g. Definitive or Moderate.

Values the source does not give are left out.

**Where it comes from.** A curated gene-disease mechanism, such as a GenCC submission or a published gene curation. The mechanism level is read together with the gene-disease validity of the pair: for a disease at Limited validity or below, the mechanism is treated as Uncertain.

**What reads it.** Unlike most records, it is read by registry paths, `evidence:molecularMechanismRecord.<field>`, rather than only through `sourceRecords`. The mechanism steps (`PRD_MECH_EXON_REL` and `PRD_MECH`) read `mechanism` and `geneDiseaseValidity`, alongside the `transcriptRelevance` data item on their own lines. One record serves every variant in the gene classified against the disease.
