An `alternativeCauseObservation` records an affected individual who carries
the VBC and also carries another pathogenic or likely pathogenic variant that
explains their disease. Such a case counts against the VBC: if the other
variant accounts for the phenotype, the VBC need not be the cause. The other
variant may be in the same gene (the `CLN_ALT_SAME_*` case types) or in a
different gene (`CLN_ALT_OTHER_*`).

- `case` — a pointer to the individual's `CaseObservation` record.
- `alternativeVariant` — the other variant: its `geneRelation` (same gene as
  the VBC or a different one), how it is classified, and for the same gene its
  phase with respect to the VBC. Only a pathogenic or likely pathogenic
  variant counts.
- `zygosity` — how the individual carries the VBC.
- `phenotypeSeverity` — how severe the disease is compared with what the
  alternative variant alone would be expected to cause.
- `expectedIfBothContribute` — whether the phenotype is more severe than
  expected, as it would be if both variants contributed. This chooses the
  case type.
- `recessiveDisease` — for a recessive MDE, whether the disease would be
  expected given the VBC and the alternative variant in trans.
- `ageMatchedPenetrance` — whether the individual is old enough for the
  absence of a more severe or recessive phenotype to mean something.
- `notCountedReason` — why a recorded observation does not count, kept rather
  than dropping it.
- `sourceRecords` — the case record and the `Statement` record holding the
  alternative variant's classification.

The case types read these judgments: `CLN_ALT_SAME_ONE` and
`CLN_ALT_OTHER_ONE` when the phenotype is not more severe than expected,
`CLN_ALT_SAME_BOTH` and `CLN_ALT_OTHER_BOTH` when it is, and
`CLN_ALT_SAME_REC` when a recessive phenotype is absent although the VBC and
a pathogenic variant are in trans.

Cases come from published reports and clinical laboratory data. Fields the
curator did not find or report are left out.
