An `SPL_PRD` line holds the predictive evidence that the VBC disrupts splicing, after the initial points are scaled for how relevant the VBC's exon is to the disease. It is the splice family's predictive roll-up.

It holds the initial-points lines and the adjuster:

- `SPL_PRD_INIT_SPLICE`: a calibrated splice predictor's estimate of the effect on splicing;
- `SPL_PRD_INIT_MECH_IMP`: how the region the splice VBC alters relates to the disease mechanism;
- `SPL_PRD_EXON_REL`: the exon-relevance multiplier.

The registry treats the two initial spectra as alternatives, and the exon-relevance factor applies to positive initial points only; on the uncertain and unlikely paths it is not used. The practice bundles carry one `SPL_PRD_INIT` line in place of separate `SPL_PRD_INIT_*` lines, and `SPL_PRD_EXON_REL` reads its score from that line. When reading a line, check the splice path and initial points first, then whether the exon-relevance factor lowered them.
