A `CLN_ALT` line records alternative causes: probands with the MDE whose disease is explained by another P/LP variant. Such an observation counts against the VBC's causality. The alternate variant must itself be classified P/LP to count.

Each proband is placed in one of five case types, which sit directly under `CLN_ALT`, by where the alternate variant lies and by what the phenotype shows:

- `CLN_ALT_SAME_ONE` and `CLN_ALT_OTHER_ONE`: the alternate variant is in the same gene or in another gene, and the phenotype is not more severe than expected, so only one variant contributes;
- `CLN_ALT_SAME_BOTH` and `CLN_ALT_OTHER_BOTH`: the phenotype is more severe than expected, so both variants may contribute;
- `CLN_ALT_SAME_REC`: a P/LP variant in the same gene is confirmed in trans with the VBC, yet the recessive disease the two would cause is absent, at an age when penetrance is high.

The recessive case applies to the same gene only. `CLN_ALT` is not used for a recessive MDE or an MDE with multiple genetic contributors. A same-gene alternate variant needs its phase with respect to the VBC to be known.

Each case-type line holds `alternativeCauseObservation` data items, carrying the phenotype severity, the alternative variant, and the case each observation describes. The rule sets the points per case type.

Phenotype severity is what separates the case types: a more severe phenotype than expected suggests the VBC may be contributing alongside the alternate variant, which weighs differently from a phenotype fully explained by it. The line is ND when no proband with an alternative cause was found.
