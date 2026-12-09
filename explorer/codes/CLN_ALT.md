A `CLN_ALT` line records alternative causes: probands with the MDE whose disease is explained by another P/LP variant. Such an observation counts against the VBC's causality. The alternate variant must itself be classified P/LP to count.

Its cells sit directly under `CLN_ALT` and are split by where the alternate variant lies:

- same gene, a different P/LP variant in the VBC's gene: phenotype not more severe than expected; phenotype more severe than expected, so both alleles may contribute; and a recessive phenotype not observed even though the VBC and the alternate variant are in trans.
- other gene, a P/LP variant in a different gene: phenotype not more severe than expected, and phenotype more severe than expected.

Each cell line holds `alternativeCauseObservation` data items, carrying the phenotype severity, the alternative variant, and the case each observation describes. The rule sets the points per cell.

Phenotype severity is what separates the cells: a more severe phenotype than expected suggests the VBC may be contributing alongside the alternate variant, which weighs differently from a phenotype fully explained by it. The line is ND when no proband with an alternative cause was found.
