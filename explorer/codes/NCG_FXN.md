An `NCG_FXN` line holds the functional evidence for a VBC in a non-coding RNA gene: assays of the RNA's level or function. It follows the functional-assay pattern shared by the other families.

It holds the `functionalAssayResult` data item, with the assay `result` and its `calibratedStrength`. The assay must measure the disease mechanism, agree with the known disease-causing variants, and be able to measure this VBC's effect.

The line is ND when no functional data were found, and NA when the only assay cannot measure the mechanism or this variant's effect. Its score is combined with `NCG_PRD` in `NCG_PRD_FXN`; the rule sets the points and the cap. The code is provisional, and no practice variant reaches it.
