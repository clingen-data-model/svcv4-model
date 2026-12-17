An `NCG_PRD` line is the predictive evidence for a VBC in a non-coding RNA gene: the initial points, scaled by the mechanism and relevance matrix.

It holds two child lines:

- `NCG_PRD_INIT`: the initial points, from the first row that applies;
- `PRD_MECH_EXON_REL`: the fraction of those points carried forward.

The mechanism in the matrix must be consistent with the predicted direction of effect. The prediction can only count toward pathogenicity or be zero, and it is small: no predictor is designed or calibrated for non-coding RNAs. Compare the `NCG_PRD` score with the score on `NCG_PRD_INIT` to see what the matrix changed. This line feeds `NCG_PRD_FXN`, where it is combined with the functional evidence. No practice variant reaches it.
