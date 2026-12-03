A `CDS_PRD_INIT_MECH_IMP` line stands for an initial predictive assessment of how the region a coding-sequence VBC alters relates to the disease mechanism. The registry describes its pattern as region alteration on a molecular-mechanism spectrum. The variant-type workflow pages do not yet describe this spectrum separately for `CDS`.

It reads three inputs:

- the `molecularMechanismRecord` evidence record, for the confidence in the disease mechanism (Established, Likely, Suspected or Uncertain);
- `proteinConsequencePrediction`, for `regionWithSomeEvidenceAffected`;
- `criticalRegion`, for `mechanismEvidence`.

The rule sets the points; see Rules as documented.

In the practice bundles these inputs are recorded on one `CDS_PRD_INIT` line rather than on a separate `CDS_PRD_INIT_MECH_IMP` line. The `molecularMechanismRecord` record is also read by `CDS_PRD_EXON_REL`, so read the two lines together when the mechanism is in question. Like the other spectra, its points are initial points that `CDS_PRD_EXON_REL` scales.
