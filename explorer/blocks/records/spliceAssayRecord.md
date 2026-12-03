The RNA studies of a VBC's effect on splicing, as reported: the assays done, the RNA and protein change observed, and how much of the transcript was abnormal. Splicing evidence from an experiment carries more than a prediction, so a classification needs the reported findings and their source.

The record is a plain VA-Spec `DataItem` with `name` `spliceAssayRecord`. It belongs to one variant. Its `value` holds:

- `variant` and `transcript` — the variant studied, a pointer into the bundle's `variants` section, and the transcript the changes are given on;
- `assays` — the kinds of assay done, such as RT-PCR;
- `sample` — the material studied: a pointer to the `CaseObservation` of the person whose RNA was used, or a description such as a minigene;
- `observedRna` and `observedProtein` — the RNA change seen and the protein change it implies;
- `abnormalSplicingObserved` and `concordantWithPrediction` — whether abnormal splicing was seen, and whether it matches the prediction;
- `aberrantProductLevel` — how much of the transcript from the VBC's allele is abnormal, as reported.

**Where it comes from.** Published RNA studies and clinical laboratory reports, cited in `reportedIn`.

**What points to it.** The `spliceAssayResult` data item on an `SPL_SPA` line lists this record in `sourceRecords`, and carries the curator's judgment of the aberrant product level. The `proteinConsequencePrediction` data item on an `SPL_PRD_INIT` line cites it too, where the observed change informs the predicted protein consequence.
