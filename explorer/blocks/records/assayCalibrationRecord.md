How several functional assays of one gene are read together for a disease. When more than one assay has measured the variant, the curator needs to know which assays count and how their results combine, rather than counting each, so a classification needs that guidance and where it came from.

The record is a plain VA-Spec `DataItem` with `name` `assayCalibrationRecord`. It belongs to the gene and disease, not to one variant. Its `value` holds:

- `gene` and `condition` — the gene and the disease (MDE) the guidance applies to;
- `assays` — the publications that describe the assays covered;
- `rules` — each combination of assay results the guidance names, with the strength of evidence it supports.

**Where it comes from.** Published guidance from an expert group for the gene, cited in `reportedIn`; `contributions` records its release.

**What points to it.** The `functionalAssayResult` data item on a `MIS_FXN` line names this record in `calibrationSource` and lists it in `sourceRecords`. The assay results for the variant sit on the data item, not here. A calibration of a single assay's score set is a different record, a `functionalAssayCalibrationRecord`.
