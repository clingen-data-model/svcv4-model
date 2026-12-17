A `proteinConsequencePrediction` records the curator's prediction of what the
VBC does to the protein, for nonsense, frameshift, start-lost, stop-lost,
in-frame and exon-level changes and for splice changes that alter the reading
frame. Whether the transcript is degraded, how much of the protein is lost,
and whether a downstream start codon can rescue it decide how strongly the
prediction supports pathogenicity. It is read by the initial predictive codes
of the null, coding and splice families (`NUL_PRD_INIT`, `CDS_PRD_INIT`,
`SPL_PRD_INIT`).

Which branch applies:

- `nmdPredicted`, `nonStopDecayPredicted`, `extensionBeyondNativeStop` — the
  inputs: whether nonsense-mediated decay or non-stop decay is predicted, and
  whether the protein is extended past its native stop.
- `ptcDistanceToLastJunction` — the fact behind the NMD prediction: the
  distance in nucleotides from the premature stop to the last exon-exon
  junction, positive when the stop is upstream of it.
- `workflowPath` — the branch taken: `nmd`, `non_stop_decay`, `no_nmd` or
  `extension`. `candidatePaths` lists the branches considered, each with its
  `workflowPath` and whether it was `selected`.

What is lost:

- `proteinFractionAltered` — the fraction of the protein removed, duplicated
  or disrupted; for an alternative start, the part before it.
- `criticalDomainAffected`, `criticalDomainExtent` —
  whether a critical domain or region is lost, and how much of it.
- `regionWithSomeEvidenceAffected` — whether the change alters a region with
  some evidence of importance, read with the molecular mechanism.
- `similarVariantInterference` — for an extended protein, functional evidence
  that similar variants interfere with function.
- `triplosensitivity` — for a whole-gene duplication, `known triplosensitive`
  or `not triplosensitive`; left out when there is no evidence either way.

Rescue by another start codon, under `alternativeStart`:

- `present`, `candidates` — whether an in-frame start lies downstream, and
  where.
- `rescuePredicted` — whether it is predicted to rescue the protein.
- `experimentalData` — whether its use is `proven` or `unproven`.
- `functional` — whether the shorter protein keeps its function.
- `candidateBlockingVariants`, `rescueBlockedByPtc` — whether known pathogenic
  variants or a premature stop between the starts rule rescue out.

`sourceRecords` points to the predictor results behind the prediction
(`ComputationalVariantFunctionalImpactAnalysisResult` records) and to
`Statement` records of other variants' classifications, such as pathogenic
variants between two start codons.

The prediction is made against the transcript in the Proposition's
`transcriptQualifier`, from the variant's position, exon structure and
protein annotations. Fields for branches that do not apply are left out.
