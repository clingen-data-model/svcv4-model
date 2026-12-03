A `functionalAssayResult` records what a laboratory experiment showed about
the VBC's effect on the function of the protein: a cellular or biochemical
assay, or a multiplexed assay of variant effect that measures many variants at
once. A result showing loss or alteration of function supports pathogenicity;
a result showing normal function counts against it. It is read by the
functional codes of each family (`MIS_FXN`, `NUL_FXN`, `CDS_FXN`, `SPL_FXN`).

- `result` — the assay's reading for the VBC.
- `functionalClass` — the class the assay assigns, such as normal or abnormal
  function.
- `functionalScore` — the assay's numeric score for the VBC, when it reports
  one.
- `calibratedStrength` — how much weight the result can bear, from the assay's
  calibration.
- `oddsPath` — the odds of pathogenicity: the likelihood ratio that calibrates
  the assay against variants of known effect.
- `calibration` — where that calibration came from, such as a published
  calibration or a MaveDB entry.
- `sourceRecords` — the study record the result came from, an
  `ExperimentalVariantFunctionalImpactStudyResult`.

The curator judges whether the assay can count at all. It must reflect the
disease's molecular mechanism, and its calibration needs both pathogenic and
benign control variants. When several assays measure the same function, the
curator decides how they combine rather than counting each.

RNA splicing assays are not functional assays here: they are recorded as
`spliceAssayResult` and read by `SPL_SPA`.

Results are curated from the literature and from databases of variant effect
measurements. Fields the study did not report are left out.
