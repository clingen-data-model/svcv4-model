The molecular mechanism by which variants in the gene cause the disease, and how firmly that mechanism is established. Predictive evidence about a variant's effect only counts in full when that effect matches the disease mechanism, so a classification needs the mechanism and its level of support.

The record is a plain VA-Spec `DataItem` with `name` `molecularMechanismRecord`. It belongs to the gene and disease, not to one variant. Its `value` holds:

- `condition` and `gene` — the disease (MDE) and gene the mechanism applies to;
- `mechanism` — the kind of mechanism, such as loss of function;
- `confidence` — how well established that mechanism is, on the GenCC scale: Established, Likely, Suspected or Uncertain.

Values the source does not give are left out.

**Where it comes from.** A curated gene-disease mechanism, such as a GenCC submission or a published gene curation. The mechanism level is read together with the gene-disease validity of the pair: for a disease at Limited validity or below, the mechanism is treated as Uncertain.

**What reads it.** Unlike most records, it is read by registry paths, `evidence:molecularMechanismRecord.<field>`, rather than only through `sourceRecords`. The region-alteration codes (`NUL_PRD_INIT_MECH_IMP`, `CDS_PRD_INIT_MECH_IMP`, `SPL_PRD_INIT_MECH_IMP`) read `confidence`. The exon-relevance codes (`MIS_PRD_EXON_REL`, `NUL_PRD_EXON_REL`, `CDS_PRD_EXON_REL`, `SPL_PRD_EXON_REL`) read `mechanism`, alongside the `transcriptRelevance` data item on their own lines. One record serves every variant in the gene classified against the disease.
