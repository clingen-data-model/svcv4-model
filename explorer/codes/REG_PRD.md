A `REG_PRD` line is the predictive evidence for a regulatory VBC: the initial points for the predicted change in gene regulation, scaled by the mechanism and relevance matrix.

It holds two child lines:

- `REG_PRD_INIT`: the initial points, from the first row that applies;
- `PRD_MECH_EXON_REL`: the fraction of those points carried forward.

The mechanism in the matrix must be consistent with the predicted direction of effect: a VBC predicted to lower the gene's product is weighed against loss of function. No row gives negative points, since no predictor is yet calibrated for these variants, so the line counts only toward pathogenicity or is zero; manuscript Table 3 gives the code a floor of −1, which is open with the authors. Compare the `REG_PRD` score with the score on `REG_PRD_INIT` to see what the matrix changed. This line feeds `REG_PRD_FXN`, where it is combined with the functional evidence. No practice variant reaches it.
