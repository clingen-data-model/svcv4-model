A `transcriptRelevance` records whether the part of the gene the VBC affects
matters for the disease. A gene can have several transcripts, and an exon
present in only some of them, or in none expressed in the affected tissue, may
not matter. A strong predicted effect on such an exon counts for less. It is
read by the shared exon-relevance steps (`PRD_EXON_REL`, `PRD_MECH_EXON_REL`
and, for `mechanismClass`, `PRD_MECH`), which adjust the initial predictive
result rather than adding evidence of its own. `CLN_AFF`
and `CLN_DNV` read the tier as a gate: their points count in full for `All`,
half for `Most`, and not at all for `Few`.

- `exonRelevanceTier` — how many of the disease-relevant transcripts contain
  the exon the VBC affects: `All`, `Most` or `Few`.
- `exonKnownIrrelevant` — whether the exon is known not to matter for the
  disease, for example because it is absent from the transcripts expressed in
  the affected tissue. When true, the relevance fraction is 0.
- `establishedPathogenicInExon` — whether the exon harbours expert-classified
  or well-established pathogenic variants. When true, there is no relevance
  reduction.
- `maneStatus` — the MANE status of the transcript read: MANE Select, MANE
  Plus Clinical, or neither. It anchors the judgment of exon relevance: an
  exon in neither takes `Few`.
- `mechanismClass` — how well established it is that the disease arises
  through the mechanism the VBC acts by, such as loss of function.
- `sourceRecords` — the gene's `molecularMechanismRecord`, and `Statement`
  records of classified variants in the exon that bear on its relevance.

The mechanism itself and its confidence are kept on the gene's
`molecularMechanismRecord`, whose `mechanism` the exon-relevance codes also
read. The relevance tier is a judgment about the variant's exon; the
mechanism is a judgment about the gene and the disease, so one record serves
every variant in the gene.

The tier is curated from transcript annotations and expression data, read
against the transcript in the Proposition's `transcriptQualifier`. Values the
curator could not establish are left out.
