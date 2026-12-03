A `variantConsequence` records what the VBC does to its gene and transcript:
the kind of change, where it falls, how far it reaches and whether it keeps
the reading frame. It is the one data item the `PFD` line carries of its own,
and it routes the VBC: `entryWorkflows` names the variant-type workflow the
VBC enters, which selects the family or families beneath `PFD`.

- `genesAffected`, `geneType` — how many genes the change touches, and what
  kind of gene.
- `transcript`, `transcriptStatus` — a pointer to the transcript read, in the
  bundle's `concepts` section, and its MANE status.
- `molecularConsequence` — the Sequence Ontology term for the consequence.
- `changeType`, `location`, `extent` — the kind of change, such as a
  substitution or deletion; the part of the transcript it falls in; and how
  far it reaches, such as within one exon.
- `framePreserved`, `met1Affected`, `wholeGene`, `firstCodingExonDeleted` —
  whether the reading frame is kept, whether the start codon is changed,
  whether the change covers the whole gene, and whether it removes the first
  coding exon.
- `intron`, `intronPosition`, `canonicalDinucleotide` — for a change outside
  the exons, the intron, the position relative to the nearest exon, and the
  canonical splice dinucleotide it changes.
- `spliceImpactPredicted`, `nmdPredicted` — whether a splice effect, or
  nonsense-mediated decay, is predicted at this first step.
- `entryWorkflows` — the variant-type workflow or workflows the VBC enters,
  such as missense.
- `sourceRecords` — the `variantAnnotationRecord` the consequence was read
  from, and where used the gene's `transcriptSetRecord` and predictor result
  records.

The fields that describe the change are present for every VBC; the intronic,
splice and decay fields appear only where they apply. The routing itself is
set out on the `PFD` code page. What the change does to the protein is
recorded further down, in `proteinConsequencePrediction`.
