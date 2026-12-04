A published calibration of one functional assay's score set: ranges of the assay's score, each matched to a functional class and to the strength of evidence it supports. A functional result can only be weighed once the assay's scores have been calibrated against variants of known effect, so a classification keeps the calibration it used.

The record is a plain VA-Spec `DataItem` with `name` `functionalAssayCalibrationRecord`. It belongs to the score set, not to one variant. Its `value` holds:

- `gene` — the gene the assay measures;
- `scoreSet`, `calibration` and `title` — the MaveDB score set, the calibration's identifier and its name;
- `functionalClasses` — each class with its `label` and `functionalClass`, its score range (`scoreFrom`, `scoreBelow`), its `oddsPath`, the ACMG/AMP evidence the calibration assigns it (`acmgEvidence`), and how many variants of the score set fall in it (`variantCount`).

**Where it comes from.** MaveDB, which holds the score set and its calibrations; `specifiedBy` names the OddsPath method and `reportedIn` the publication.

**What points to it.** The `functionalAssayResult` data item on a `MIS_FXN` line lists this record in `sourceRecords`. The data item carries the variant's own score and class; this record says what the scores mean. Guidance on reading several assays together is a different record, an `assayCalibrationRecord`.
