An `SPL_PRD_EXON_REL` line holds the exon-relevance adjuster for a splice VBC: a factor that scales the initial predictive points according to how many disease-relevant transcripts include the VBC's exon and, where the rule uses it, the disease mechanism class. Its output is a multiplier, not points of its own.

It reads:

- the score of the initial-points line (`SPL_PRD_INIT` in the bundles);
- the `transcriptRelevance` DataItem: `exonRelevanceTier` (All, Most or Few), `maneStatus` (a gate), and `mechanismClass`;
- the `molecularMechanismRecord` evidence record: `mechanism`, when a mechanism class is used.

The factor applies to positive initial points only, and the uncertain and unlikely splice paths skip it. The mechanism part depends on the gene-disease validity of the MDE; the rule sets the level it requires. The rule sets the factor for each tier. When the line is scored, compare it with the initial points to see how much the exon's relevance reduced the predictive evidence.
