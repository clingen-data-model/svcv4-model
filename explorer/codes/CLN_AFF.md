A `CLN_AFF` line records affected probands who carry the VBC: observations that the variant is seen in people who have the MDE.

The mode of inheritance in the Proposition selects one of two subtotals, `CLN_AFF_MONO` (monoallelic) or `CLN_AFF_BIAL` (biallelic), and each proband is placed in one cell:

- monoallelic cells cross phenotype specificity for the MDE (specific or consistent) with testing extent (thorough or limited), plus cells for a proband whose phenotype is explained by an additional P/LP variant and for one whose phenotype is not consistent with the MDE;
- biallelic cells cross testing extent (thorough or incomplete), the co-occurrence likelihood of the two variants (rare or uncommon, for thorough testing) and the second allele (confirmed in trans with a P/LP variant, confirmed in trans with a VUS, or assumed in trans with a P/LP variant). Further cells cover a homozygous VBC, by testing extent; a P/LP variant in a different gene that explains the phenotype; a phenotype not consistent with the MDE; and a heterozygous VBC with no valid in-trans second variant.

Each cell line holds `affectedCaseObservation` data items, which carry the phenotype specificity and point to the case records they describe. The rule sets the points per cell and how cells add up.

`CLN_AFF` is gated by `POP_FRQ`: when the VBC is too common, the line is NA. It is ND when no affected probands were found. In practice, look at which cells hold probands, since phenotype specificity and testing extent change how much each proband counts.
