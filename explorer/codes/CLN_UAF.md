A `CLN_UAF` line records unaffected individuals who carry the VBC, within the age range of the penetrance estimate. Someone who has the variant but not the disease, at an age when the MDE would be expected to have appeared, counts against the variant's causality.

It reads the data item `unaffectedIndividualObservation`: the age-matched penetrance, how the individual carries the VBC (zygosity), and the case each observation describes. Each individual is placed in one cell, by age-matched penetrance and by how the VBC is carried:

- high, or near-complete, age-matched penetrance, for a dominant MDE or a VBC that is homozygous, hemizygous, or in trans with a pathogenic variant;
- low or unknown age-matched penetrance;
- a recessive or X-linked MDE where the individual is heterozygous with no confirmed in-trans P/LP variant.

The rule sets the points per cell. `CLN_UAF` can only count against pathogenicity, and it is not gated by `POP_FRQ`. Age-matched penetrance is what to check first: an unaffected carrier too young to show the MDE, or of an MDE with low or unknown penetrance, earns nothing. The line is ND when no unaffected carriers with clinical details were found.
