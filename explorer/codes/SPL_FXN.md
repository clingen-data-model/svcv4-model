An `SPL_FXN` line holds functional evidence for a splice VBC: protein or cellular assays and animal models that test the effect on the protein. It uses the same functional-assay rule as the other variant-impact families. RNA splicing assays are not part of it; they go under `SPL_SPA`.

It holds the `functionalAssayResult` DataItem; the rule reads its `result` and its `calibratedStrength` (from an OddsPath or a calibrated MaveDB set).

An assay that does not reflect the disease's molecular mechanism contributes nothing, and several assays combine by rule. On the unlikely splice path its result is held to the benign direction. When no functional assay was found, the line is ND. `SPL_FXN` adds to the prediction-plus-assay value under the `SPL_PRD_SPA_FXN` cap; the rule sets the points and the cap.
