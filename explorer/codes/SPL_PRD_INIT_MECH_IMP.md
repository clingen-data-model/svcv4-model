An `SPL_PRD_INIT_MECH_IMP` line gives initial predictive points for a splice VBC from how the region its splice change alters relates to the disease mechanism. Its inputs record whether the altered region has some evidence of a role in the disease, the evidence tying that region to the mechanism, and the GenCC mechanism level. The variant-type workflow pages do not yet describe this spectrum separately for `SPL`.

It reads three inputs:

- the `molecularMechanismRecord` evidence record: its `confidence`, the GenCC mechanism level (Established, Likely, Suspected or Uncertain);
- the `proteinConsequencePrediction` DataItem: `regionWithSomeEvidenceAffected`;
- the `criticalRegion` DataItem: `mechanismEvidence`.

This is one of two initial spectra under `SPL_PRD`; the other is `SPL_PRD_INIT_SPLICE`. The rule sets the points along the spectrum. In the practice bundles the inputs for this spectrum are recorded on one `SPL_PRD_INIT` line, not on a line of this code. The registry marks this code as provisional.
