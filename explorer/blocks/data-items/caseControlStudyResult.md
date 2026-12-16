A `caseControlStudyResult` is meant to record a variant-specific case-control
study for `CLN_CCS`: how often the VBC is found in people with the MDE compared
with matched people without it. Strong enrichment in cases supports
pathogenicity; no enrichment, or an odds ratio near or below one, counts
against it. Unlike the other clinical data items it describes a study, not an
individual, so it has no `case` pointer.

The registry's paths name the fields the rule is meant to read:

- `oddsRatio` — the odds ratio for carrying the VBC in cases compared with
  controls, the measure of enrichment.
- `oddsRatioCiLower`, `oddsRatioCiUpper` — the confidence interval around the
  odds ratio. It must exclude 1.0 for the study to score.
- `caseCount` — the number of unrelated cases studied.
- `caseVariantCount` — the number of cases that carry the VBC.
- `controlCount` — the number of controls studied.
- `controlsMatched` — whether the controls were matched to the cases.

SM 4 counts a study only with at least 5 cases carrying the VBC, at least 100
unrelated cases and matched controls. Whether ascertainment bias was
considered is described elsewhere on this site but is not read by the code
list.

This structure is not yet seen in practice. None of the practice variant
bundles carries a `CLN_CCS` line, so the field names above follow the pattern
of the other result data items (`functionalAssayResult`, `spliceAssayResult`)
and may change once a bundle records a study. The result would be curated from
a published study, and its `sourceRecords` would point to a record of that
study in the bundle's `evidence` section; which record type holds it is also
open.
