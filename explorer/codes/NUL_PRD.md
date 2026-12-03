A `NUL_PRD` line is the predictive evidence for a null VBC: the initial prediction that the protein is absent, scaled by molecular mechanism and exon relevance.

It holds the parts of the initial prediction and the adjuster that scales it:

- `NUL_PRD_INIT_PROT_IMP`: the predicted effect on the protein, by decay pathway;
- `NUL_PRD_INIT_ALT_START_IMP`: whether a downstream alternative start codon could rescue the protein;
- `NUL_PRD_INIT_ALT_START_FXN`: functional data that protein from that alternative start still works;
- `NUL_PRD_INIT_MECH_IMP`: how the region the VBC alters relates to the disease mechanism;
- `NUL_PRD_EXON_REL`: the factor for molecular mechanism and exon relevance.

In the practice bundles the spectrum inputs are recorded on one `NUL_PRD_INIT` line.

On several null branches (predicted NMD without rescue, non-stop decay) the initial prediction is a fixed starting value; the rule sets it. How much of it remains then depends on the molecular mechanism and exon relevance, which apply to positive points only. For a whole-gene deletion only the mechanism applies, since the VBC is the entire gene. When the `NUL_PRD` score is lower than the initial prediction, the difference comes from that adjustment or the predictive cap; check `NUL_PRD_EXON_REL`.
