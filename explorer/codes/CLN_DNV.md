A `CLN_DNV` line records affected individuals in whom the VBC occurred de novo, that is, it was inherited from neither parent. Such observations support pathogenicity, mainly under dominant or X-linked inheritance.

It reads the data item `deNovoCaseObservation`: whether parentage was confirmed, the phenotype specificity for the MDE, and the case each observation describes. Each individual is placed in one cell, by phenotype specificity (specific or consistent) and parentage (confirmed or unconfirmed), with a further cell for a phenotype not consistent with the MDE. The rule sets the points per cell.

The strength of a de novo observation depends on whether parentage was confirmed and on phenotype specificity, so those are the two values to check. `CLN_DNV` is gated by `POP_FRQ`: when the VBC is too common, it is NA. It stays in place when a case-control study is applied under `CLN_CCS`. It is ND when no de novo occurrence was found.
