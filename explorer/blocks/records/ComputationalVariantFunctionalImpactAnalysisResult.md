The output of one in silico predictor for one variant: the score the tool gave and, where the tool offers one, its own category for that score. Predictive evidence starts from such scores, so a classification needs to record which tool was run and what it returned.

`ComputationalVariantFunctionalImpactAnalysisResult` is a VA-Spec class. Each record holds one tool's result for one variant:

- `focus` — a pointer to the variant in the bundle's `variants` section;
- `specifiedBy` — the predictor or method that produced the score;
- `transcriptVariationContext` — the transcript the prediction was made against;
- `impactScore` — the primary score the tool reported;
- `impactScoreType` — what that score is, such as a raw or a scaled score;
- `categoricalImpact` — the tool's own label for the score, when it gives one;
- `impactedFeatureType` and `impactedFeature` — the kind of feature affected and which one, such as a splice site;
- `sourceDataSet` — where the score was read from, such as a precomputed annotation set.

Further outputs of the same tool can go in `ancillaryResults`. Values the tool does not report are left out.

**Where it comes from.** Running the predictor, or reading its precomputed scores from a published dataset.

**What points to it.** The data items that read predictor output list these records in `sourceRecords`: `inSilicoPrediction` (`predictor`, `score`) on the in silico codes such as `MIS_PRD_INIT_INSILICO`, and `splicePrediction` (`predictor`, `scores`) on `SPL_PRD_INIT_SPLICE`. The `variantConsequence` data item on the `PFD` line cites the splice predictor results for `spliceImpactPredicted`. The `informativeVariant` data item on the informative-variant codes can cite them too, for predictions about the informative variant. The record keeps the tool's output as reported; the data item holds the value the code's rule reads.
