A `MIS_FXN` line holds the functional evidence for a missense VBC: experimental assays of the variant's effect, such as protein or cellular assays and animal models. It follows the functional-assay pattern shared by the other families.

It holds one DataItem, `functionalAssayResult`, with the assay `result` and its `calibratedStrength` (for example an OddsPath or a MaveMD calibration).

A protein or cellular assay is calibrated using both pathogenic and benign variant controls. An assay that cannot measure the disease's molecular mechanism, or cannot assess an amino-acid change, is not applicable (NA), and several assays combine by rule. RNA splicing assays are not recorded here; they belong to the splice path (`SPL_SPA`). The line is ND when no functional data were found. Its score is combined with `MIS_PRD` in `MIS_PRD_FXN`; the rule sets the points and the cap.
