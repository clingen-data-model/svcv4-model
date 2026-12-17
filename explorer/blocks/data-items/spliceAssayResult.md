A `spliceAssayResult` records what an RNA experiment showed about the VBC's
effect on splicing: RT-PCR or RNA sequencing of patient material, or a
minigene assay. A predicted splice effect is a forecast; an assay shows
whether the abnormal transcript is actually made and how much of it. It is
read by `SPL_SPA`, which sits beside the splice prediction in the splice
family.

- `aberrantProductLevel` — how much of the transcript from the VBC's allele is
  abnormal: near complete or complete, substantial, or incomplete or none. This
  is the curator's main judgment, made from the assay's own measurements and
  controls.
- `sampleSource` — `patient` (RNA from a person who carries the VBC) or
  `engineered` (a minigene or other construct). Some splice paths accept
  engineered constructs only.
- `concordantWithPrediction` — whether the product matches the predicted one;
  when it does not, the curator reconsiders the splice path.
- `sourceRecords` — the study the result came from and other supporting
  records in the bundle's `evidence` section.

An assay that leaves a substantial share of normal transcript gives weaker
evidence than one in which the normal transcript from the VBC's allele is
absent. What the abnormal transcript does to the protein is recorded with the
splice prediction, in `proteinConsequencePrediction`.

RNA splicing assays are kept apart from the protein functional assays:
they are recorded here, not as `functionalAssayResult`, and the `SPL_FXN`
code is kept for assays of the protein's function.

Results are curated from the literature and from clinical laboratory RNA
studies. A study that did not report the level of aberrant product leaves the
field out.
