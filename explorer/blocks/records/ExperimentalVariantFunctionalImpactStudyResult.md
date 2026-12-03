The result of a laboratory assay or study that measured the variant's effect on function. Functional evidence rests on such measurements, so a classification needs the reported result, the assay that produced it and the dataset it was taken from.

This is a VA-Spec class. Each record holds one reported result for one variant:

- `focus` — a pointer to the variant in the bundle's `variants` section;
- `specifiedBy` — the assay that was performed;
- `functionalImpactScore` — the score the assay or study reported for the variant;
- `sourceDataSet` — the full dataset the result belongs to, such as a published multiplexed assay;
- `reportedIn` — the publication or resource that reports it.

VA-Spec also allows `ancillaryResults` and `qualityMeasures` for further values, such as replicate measures. Values the study does not report are left out.

**Where it comes from.** Published functional studies, including multiplexed assays of variant effect, curated from the literature or from a data resource such as MaveDB.

**What points to it.** The `functionalAssayResult` data item on the functional codes (`MIS_FXN`, `NUL_FXN`, `CDS_FXN`, `SPL_FXN`) lists this record in `sourceRecords`. The curator's judgements sit on the data item, not here: `result`, how the assay's outcome for the variant is read, and `calibratedStrength`, the strength the assay's calibration supports, for example from an OddsPath. The record keeps the measurement; the data item says what it means for this classification.

RNA splicing assays are read under a separate code, `SPL_SPA`, through the `spliceAssayResult` data item.
