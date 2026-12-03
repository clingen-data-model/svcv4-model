A `MIS_PRD_INIT_INSILICO` line holds the initial predictive points for a missense VBC, taken from one in-silico predictor. The analyst chooses the predictor in advance from the calibrated predictors approved by ClinGen, or uses an alternative calibrated in-house. The predictor's raw score is read through that tool's calibration to give initial points, which can lean toward pathogenic or toward benign. This code applies to missense VBCs only.

It holds one DataItem, `inSilicoPrediction`, with the `predictor` (which tool was used) and its raw `score`.

Read this line as the starting point, not the result: `MIS_PRD` carries the points after exon relevance is applied by `MIS_PRD_EXON_REL`. Because the predictor is chosen before its score is seen, the line names one tool. The rule sets how each tool's scores map to points; see Rules as documented.
