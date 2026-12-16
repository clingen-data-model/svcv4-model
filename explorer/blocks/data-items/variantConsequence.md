A `variantConsequence` records what the VBC does to its gene and transcript:
the kind of change, where it falls, how far it reaches and whether it keeps
the reading frame. It is the one data item the `PFD` line carries of its own,
and it routes the VBC: `entryWorkflows` names the variant-type workflow the
VBC enters, and the gate fields record the facts that workflow branches on to
reach its family or families beneath `PFD`.

Every `variantConsequence` carries these core fields:

- `genesAffected`, `geneType` — how many genes the change touches, and what
  kind of gene.
- `mitochondrial` — whether the VBC is in the mitochondrial genome, where there
  are no introns, so splicing and NMD do not apply (SM 22): the `SPL` line is
  NA and `nmdPredicted` is not asked.
- `transcript`, `transcriptStatus` — a pointer to the transcript read, in the
  bundle's `concepts` section, and its MANE status.
- `molecularConsequence` — the Sequence Ontology term for the consequence.
- `changeType`, `location` — the kind of change, such as a substitution or
  deletion, and the part of the transcript it falls in.
- `entryWorkflows` — the variant-type workflow or workflows the VBC enters,
  one of: missense, nonsense, frameshift, in-frame indel, canonical splice,
  intronic, synonymous, exon deletion, exon duplication, start lost, stop
  lost, regulatory, non-coding gene.
- `sourceRecords` — the `variantAnnotationRecord` the consequence was read
  from, and the records each gate value was read from: the gene's
  `transcriptSetRecord`, splice predictor results, an `alternativeStartRecord`
  or ClinVar submissions.

`extent` (how far the change reaches, such as within one exon) and `intron`
appear where they were reported.

The gate fields each entry type carries are below. A gate in parentheses is asked
only on the branch named. The branches themselves are drawn on the
[pathway pages](../../pathways/index.md).

| Entry type | Gate fields |
|---|---|
| [missense](../../pathways/missense.md) | `spliceImpactPredicted`, `met1Affected` |
| [nonsense](../../pathways/nonsense.md) | (`nmdPredicted`, when not mitochondrial); (`rescuePredicted`, when NMD is predicted) |
| [frameshift](../../pathways/frameshift.md) | `framePreserved`, `nonStopDecayPredicted`; (`nmdPredicted`, when not mitochondrial); (`rescuePredicted`, when NMD is predicted) |
| [in-frame indel](../../pathways/inframe-indel.md) | `framePreserved`, `spliceImpactPredicted` |
| [canonical splice](../../pathways/canonical-splice.md) | `intronPosition`, `canonicalDinucleotide`, `spliceImpactPredicted` |
| [intronic](../../pathways/intronic-synonymous.md), [synonymous](../../pathways/intronic-synonymous.md) | `intronPosition` (intronic only), `spliceImpactPredicted` |
| [exon deletion](../../pathways/exon-deletion.md) | `geneType`, `wholeGene`; (`firstCodingExonDeleted`, when not whole-gene); (`nmdPredicted`, when the first coding exon is kept and not mitochondrial); (`alternativeStart`, when it is deleted) |
| [exon duplication](../../pathways/exon-duplication.md) | `geneType`, `wholeGene`; (`molecularlyTandem`, `bothBreakpointsInCds`, when not whole-gene); (`nmdPredicted`, when both breakpoints are in the CDS and not mitochondrial) |
| [start lost](../../pathways/start-lost.md) | `met1Affected`, `alternativeStart` |
| [stop lost](../../pathways/stop-lost.md) | `nonStopDecayPredicted` |
| regulatory (SM 17) | `regionType`, `spliceImpactPredicted`, `includesCodingRegion`; (`creTargetLinkEstablished`, `gdvModerateOrAbove`, for a distal CRE) |
| non-coding gene (SM 17) | `wholeGene`, `singleGeneOnly`; (`spliceImpactPredicted`, when not whole-gene) |

What the gates mean:

- `framePreserved`, `met1Affected` — whether the reading frame is kept, and
  whether the start codon is changed. A missense VBC that changes the start
  codon is assessed as start lost (SM 6).
- `nmdPredicted`, `nonStopDecayPredicted` — whether nonsense-mediated decay,
  or non-stop decay, is predicted for the transcript.
- `rescuePredicted` — whether an in-frame alternative start codon is expected
  to restart translation: one is present and no pathogenic premature stop
  lies between it and the VBC.
- `alternativeStart` — for start lost, and an exon deletion of the first coding
  exon, which of three options holds: `none` (no alternative start), `predicted`
  (a possible alternative start, not proven) or `functional` (the protein from
  it is shown to function).
- `wholeGene`, `firstCodingExonDeleted` — whether a deletion covers the whole
  gene, and whether it removes the first coding exon.
- `geneType` — for an exon deletion or duplication, a non-coding RNA gene
  switches the entry to non-coding gene (SM 13, 14).
- `molecularlyTandem`, `bothBreakpointsInCds` — whether a duplication is
  shown to be in tandem, and whether both its breakpoints lie inside the start
  and end of the CDS. A breakpoint outside the CDS leads to a path with no
  table, where the analyst may also use splice (`SPL`) codes.
- `intronPosition`, `canonicalDinucleotide` — the position relative to the
  nearest exon, and the canonical splice dinucleotide changed. Together they
  decide between the canonical splice and intronic workflows.
- `spliceImpactPredicted` — the splice predictors' outcome: `likely`,
  `indeterminate` or `unlikely` (SM 11, 12). For a missense VBC it sets which
  splice path is taken beside the amino-acid path; an in-frame indel, a
  regulatory VBC or a VBC in a non-coding RNA gene with a `likely` splice effect
  is also assessed on `SPL`.
- `regionType`, `includesCodingRegion` — for a regulatory VBC, the region
  (`promoter`, `UTR`, `UTR intron` or `distal CRE`) and whether the VBC also
  reaches the coding sequence, which adds its coding workflow; the higher total
  applies.
- `creTargetLinkEstablished`, `gdvModerateOrAbove` — for a distal CRE, whether
  the element has a validated link to the target gene and the gene's validity
  for the MDE is Moderate or stronger; both are needed for it to be classified.
- `singleGeneOnly` — for a non-coding RNA gene, whether the VBC reaches only
  this gene; one that reaches more than one follows the CNV standards.

The family line keeps the detail behind each gate: the predicted protein,
the alternative-start candidates and the splice product are recorded further
down, in `proteinConsequencePrediction` and `splicePrediction`.
