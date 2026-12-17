An `informativeVariant` records a variant other than the VBC whose
classification tells us something about the VBC, such as a different change
at the same codon. A pathogenic variant at the same position supports the
VBC's pathogenicity; benign variants there count against it. It is read by
the informative-variant codes of each family (`MIS_INF`, `NUL_INF`,
`CDS_INF`, `SPL_INF`, `REG_INF`, `NCG_INF`).

One data item records one distinct variant. Only distinct variants count; how
often a variant has been observed does not.

- `variant` — a pointer to the informative variant in the bundle's `variants`
  section.
- `classification` — how it is classified: pathogenic or likely pathogenic,
  uncertain, or benign or likely benign.
- `reviewStatus` — the review status of that classification. Only a
  classification with enough review, such as one from an expert panel, counts.
- `distinctFromVbc` — whether the variant reached its classification through
  evidence other than the VBC's, so the VBC is not counted through it.
- `circularity` — whether the variant's classification rests on the VBC:
  `none found`, `found` or `could not be checked`. Only `none found` counts.
- `predictiveEvidenceOnly` — whether the classification rests on predictive
  data alone. An LP so classified does not count.
- Eligibility facts the rules ask about, recorded when the curator has them:
  `classifiedUnderSvcv4` (counts without ClinVar stars), `mdeMechanism` (a
  variant from a gain-of-function MDE does not count for a VBC whose MDE is
  loss-of-function), `inPathWindow` (outside the window the VBC's path sets,
  it does not count), `effectMechanism` (for a missense VBC, whether the
  variant acts through the amino-acid change or through splicing), and
  `sameMechanismShown` (for `NCG_INF`, the same mechanistic effect shown
  independently).
- `position`, `consequence` — where it lies and its predicted effect.
- `aminoAcid` — for a missense VBC, whether the informative variant makes the
  same amino-acid change as the VBC or a different one.
- `granthamDistance`, `vbcGranthamDistance` — for a different amino-acid
  change, how drastic each substitution is: the Grantham distance from the
  wild-type residue to the informative variant's amino acid, and to the VBC's.
- `spliceImpactPredicted`, `predictedSpliceProduct` — for a splice variant,
  whether a splice effect is predicted (`likely`, `indeterminate` or
  `unlikely`) and, when one is, the product.
- `countedReason` or `notCountedReason` — why the variant counts or does not.
  A variant the curator considered but did not count keeps its reason rather
  than being dropped.
- `sourceRecords` — the `Statement` record of the variant's classification,
  usually another group's ClinVar submission, and the
  `ComputationalVariantFunctionalImpactAnalysisResult` records used for the
  comparison.

Whether the VBC lies in a qualifying region is recorded once, in
`criticalRegion`. Fields that do not apply, such as the Grantham values for a
null variant, are left out.
