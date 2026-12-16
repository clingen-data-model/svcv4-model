An `NCG_FXN` line holds the functional evidence for a VBC in a non-coding RNA gene: assays of the RNA's level or function. It follows the functional-assay pattern shared by the other families.

It holds the `functionalAssayResult` data item: the assay `result`, its `calibratedStrength` (an OddsPath, a MaveMD calibration, or the small-experiment tables), the `controls`, `calibrationSource`, `oddsPath` and `functionalScore` when recorded, and two gates: `fidelityToMechanism` (the assay measures a mechanism consistent with the MDE) and `measuresVbcConsequence` (it can measure this VBC's molecular consequence). When either gate fails the line is NA.

The line is ND when no functional data were found, and NA when the only assay cannot measure the mechanism or this variant's effect. Its score is combined with `NCG_PRD` in `NCG_PRD_FXN`; the rule sets the points and the cap. The code is provisional, and no practice variant reaches it.
