What is known about a phenotype and the gene, independent of any one case: how often testing people with that phenotype finds a cause in this gene. Locus phenotype evidence asks whether a proband's phenotype points to this gene in particular, so a classification needs these gene-level facts.

The record is a plain VA-Spec `DataItem` with `name` `locusPhenotypeRecord`. Its `value` holds the gene-level facts that earlier lived on each case:

- `condition` and `gene` — the disease (MDE) and gene the facts apply to;
- `phenotypeDefinition` — how the phenotype group was defined in the source;
- `phenotypes` — the phenotype terms in that group;
- `testingMethod` — the kind of testing the yield was measured with;
- `diagnosticYield` — how often testing for those phenotypes finds a cause in this gene.

Values the source does not report are left out.

**Where it comes from.** Published cohort studies and diagnostic yield reports for the phenotype. Because it describes the gene and phenotype, not one person, it is kept once and can serve every case and variant that shares them.

**What points to it.** The `locusPhenotypeSpecificity` data item on a `LOC_PHE` line lists this record in `sourceRecords`, often together with the `CaseObservation` of the proband whose phenotype is being matched. The curator records on the data item what the rule reads: `geneSpecificity`, how specific the phenotype is to the gene, and `diagnosticYield`. The line's cell code names the band the yield falls in. Mode of inheritance plays no part here: locus phenotype specificity does not depend on it.
