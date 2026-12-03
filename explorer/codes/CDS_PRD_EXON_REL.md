A `CDS_PRD_EXON_REL` line stands for the adjustment of the initial predictive points by how relevant the VBC's exon is to the disease-relevant transcripts and by the disease mechanism. Its output is a factor, not points: it scales the score on the `CDS_PRD_INIT` line, and the result is what `CDS_PRD` carries.

It reads:

- the score on the `CDS_PRD_INIT` line (the points being scaled);
- the `transcriptRelevance` data item: `exonRelevanceTier` (All, Most or Few), `maneStatus` (a gate), and `mechanismClass`;
- the `molecularMechanismRecord` evidence record, for its `mechanism`.

The rule sets the factors for each tier and mechanism; see Rules as documented.

The adjustment applies to positive initial points only. The mechanism part depends on the gene-disease validity of the MDE; the rule sets the level it requires. Where the initial value is zero or negative, this line does not change it. The workflow pages note branches where the adjustment is not applied: in-frame indels in a simple sequence repeat, a proven functional alternative start, and duplications that include a terminal exon. In practice, check which transcript was assessed (its MANE status) and the exon-relevance tier, since a low tier can remove most or all of the initial points.
