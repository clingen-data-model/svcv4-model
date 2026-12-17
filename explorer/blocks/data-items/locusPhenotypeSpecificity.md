A `locusPhenotypeSpecificity` records how specifically the patient's
phenotype points to this gene, for `LOC_PHE`. When a phenotype is caused by
variants in only one gene or a few, and testing that gene finds the cause in a
large share of patients, finding a rare variant there in a patient with the
phenotype is itself evidence that the variant is responsible. When many genes
cause the same phenotype, it is much weaker evidence.

- `diagnosticYield` — the diagnostic yield of testing this gene in people
  with the phenotype: the share of tested patients in whom the gene explains
  the disease. The rule reads this value against bands.
- `diagnosticYieldBand` — the band the yield falls in, as recorded with it.
- `geneSpecificity` — how specific the phenotype is to the gene, roughly the
  inverse of the number of genes known to cause it. The registry names this
  path, but the practice variant bundles keep gene-level values on the
  `locusPhenotypeRecord` instead.
- `nonSegregationObserved` — whether a non-segregation was seen in the family.
  One is enough to zero `LOC_PHE`.
- `semanticSimilarity` — for an ultra-rare disorder with no yield data, how
  closely the patient's phenotype matches the disease's, which can give up to
  +2.0.
- `patientSampleAssay` — data from the patient's own samples, such as an
  RNA-seq or proteomic outlier or a validated episignature, which count as
  phenotype specificity.
- `sourceRecords` — the `locusPhenotypeRecord` the yield was taken from, and
  the `CaseObservation` record of the patient whose phenotype is being
  matched.

The bands are part of the `LOC_PHE` rule, not codes of their own: from a yield
too low to count, through low, moderate and high, to the highest.

The diagnostic yield belongs to the gene and the phenotype, not to the
variant, so one `locusPhenotypeRecord` can serve every variant in the gene
classified against the same phenotype. It is curated from published cohort
studies and from testing laboratories' experience. The mode of inheritance
does not enter `LOC_PHE`. Values the curator could not establish are left
out.
