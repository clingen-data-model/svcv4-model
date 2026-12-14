A `NUL_PRD` line is the predictive evidence for a null VBC: the initial prediction that the protein is absent, scaled by molecular mechanism and exon relevance.

It holds two child lines:

- `NUL_PRD_INIT`: the initial points, from the first row of the branch's table that applies;
- `NUL_PRD_EXON_REL`: the factor for molecular mechanism and exon relevance.

On most null branches (predicted NMD without rescue, non-stop decay) the initial prediction is a fixed starting value; the rule sets it. How much of it remains then depends on the molecular mechanism and exon relevance, which apply to positive points only. For a whole-gene deletion only the mechanism applies, since the VBC is the entire gene. When the `NUL_PRD` score is lower than the initial prediction, the difference comes from that adjustment or the predictive cap; check `NUL_PRD_EXON_REL`.
