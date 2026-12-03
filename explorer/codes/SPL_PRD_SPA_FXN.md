An `SPL_PRD_SPA_FXN` line stands for the splice VBC's prediction, splice assay and functional evidence taken together and held under one combination cap. It is the splice form of the predictive-plus-functional combination that every variant-impact family has; the splice family adds the splice assay step between prediction and function.

It holds two child lines:

- `SPL_PRD_SPA`: the splice prediction and splice assay, already combined under their own cap;
- `SPL_FXN`: functional assays of the protein.

The two are added and the sum is capped; the rule sets the cap, and on the unlikely path it allows only a benign-direction result. Informative variants (`SPL_INF`) are not part of this line and are added at `SPL`. The model keeps the child lines as well as this held value, so a reader can see each part and the capped combination. Compare this score with the sum of its children to see whether the cap was reached.
