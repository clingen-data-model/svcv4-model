A `LOC_PHE` line records how specific the proband's phenotype is to the VBC's gene: whether the phenotype points to this gene in particular rather than to many genes, as shown by the diagnostic yield of testing for that phenotype.

It reads the data item `locusPhenotypeSpecificity`: the gene specificity for the phenotypes (roughly the inverse of the number of genes known to cause them) and the diagnostic yield. Its rule sorts the diagnostic yield into bands, from a yield too low to count, through low, moderate and high, to the highest. The bands are part of the rule, not codes of their own; the rule sets their boundaries and points.

Unlike the other case workflows, `LOC_PHE` does not depend on the mode of inheritance. It is ND when no phenotype-specificity evidence was found. In practice, check the diagnostic yield first, since it selects the band.
