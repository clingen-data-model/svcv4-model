An `SPL_PRD_INIT_MECH_IMP` line gives initial predictive points for a splice VBC from how the region its splice change alters relates to the disease mechanism. Its inputs record whether the altered region has some evidence of a role in the disease, the evidence tying that region to the mechanism, and the GenCC mechanism level.

It reads three inputs:

- the `molecularMechanismRecord` evidence record: its `confidence`, the GenCC mechanism level (Established, Likely, Suspected or Uncertain);
- the `proteinConsequencePrediction` DataItem: `regionWithSomeEvidenceAffected`;
- the `criticalRegion` DataItem: `mechanismEvidence`.

This is one of two initial spectra under `SPL_PRD`; the other is `SPL_PRD_INIT_SPLICE`. The rule sets the points along the spectrum. The practice bundles do not carry an `SPL_PRD_INIT_MECH_IMP` line; these inputs appear on a single `SPL_PRD_INIT` line. The registry marks this code as provisional.
