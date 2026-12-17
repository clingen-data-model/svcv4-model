A `CLN_UAF` line records unrelated unaffected individuals who carry the VBC (one per family), within the age range of the penetrance estimate. Someone who has the variant but not the disease, at an age when the MDE would be expected to have appeared, counts against the variant's causality.

It reads the data item `unaffectedIndividualObservation`: the age-matched penetrance, how the individual carries the VBC (zygosity), any second variant in trans, and the case each observation describes. Each individual is placed in one case type. The columns are how the VBC is carried:

- `DOM`: a dominant or semidominant MDE, and the individual is heterozygous;
- `HOM`: a recessive or X-linked MDE, and the individual is homozygous or hemizygous;
- `TRANSP`: a recessive or X-linked MDE, and the individual is heterozygous with a pathogenic variant confirmed in trans;
- `TRANSLP`: the same, with a likely pathogenic variant confirmed in trans.

The rows are the age-matched penetrance at the individual's age: near complete (`NEAR`), high (`HIGH`), or lower or unknown (`LOW`). A case type is named by column and row, such as `CLN_UAF_DOM_NEAR`. One further case type, `CLN_UAF_NON`, holds a heterozygous individual with a recessive or X-linked MDE and no P/LP variant confirmed in trans; it earns nothing. The first three columns stay separate even where they score alike, so a specification can weigh them differently.

The rule sets the points per case type. `CLN_UAF` can only count against pathogenicity, and it is not gated by `POP_FRQ`. Age-matched penetrance is what to check first: an unaffected carrier too young to show the MDE, or of an MDE with low or unknown penetrance, earns nothing. A proband whose phenotype is not consistent with the MDE is also recorded here. The line is ND when no unaffected carriers with clinical details were found.
