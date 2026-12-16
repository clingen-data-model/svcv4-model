The gene-disease validity of the gene and the MDE: how firmly the gene is shown to cause the disease. Variant evidence only means something for a gene that causes the disease, so the validity limits how far a classification can go.

The record is a plain VA-Spec `DataItem` with `name` `geneDiseaseValidityRecord`. It belongs to the gene and disease, not to one variant. Its `value` holds:

- `condition` and `gene` — the disease (MDE) and gene the validity applies to;
- `modeOfInheritance` — the inheritance the curation is for, when the bundle has that concept;
- `classification` — the ClinGen classification: Definitive, Strong, Moderate, Limited, Disputed, Refuted, or not classified.

Values the source does not give are left out.

**Where it comes from.** A ClinGen gene-disease validity curation.

**What reads it.** `SVCV4` reads `classification` by a registry path, `evidence:geneDiseaseValidityRecord.classification`, to limit the highest class (manuscript Table 2): Moderate allows up to Likely Pathogenic, Limited up to VUS-high, and below Limited the variant is not classified. The validity also decides whether the molecular-mechanism multiplier applies (SM 18). Every practice variant carries one. Thirty-one are ClinGen curations, all Definitive. ACVRL1's and USH2A's are for the gene's own form of the MDE (HHT type 2, Usher syndrome type 2). ClinGen has not curated ATXN7L3, so its record is a GenCC submission (Ambry Genetics, Strong). `transcriptRelevance` cites it among its `sourceRecords`, and the Statement among its evidence.
