An `SPL_PRD` line holds the predictive evidence that the VBC disrupts splicing, after the initial points are scaled for how relevant the VBC's exon is to the disease. It is the splice family's predictive roll-up.

It holds two child lines:

- `SPL_PRD_INIT`: the initial points for the splice path, from a calibrated splice predictor's estimate and the predicted product, and on some paths from how much of the protein, or of a critical region, the altered transcript changes;
- `PRD_MECH_EXON_REL`: the exon-relevance multiplier.

The exon-relevance factor applies to positive initial points only; on the uncertain and unlikely paths it is not used. `PRD_MECH_EXON_REL` reads its score from the `SPL_PRD_INIT` line. When reading a line, check the splice path and initial points first, then whether the exon-relevance factor lowered them.
