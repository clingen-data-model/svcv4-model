A `CDS` line is the coding-sequence family total within Predictive & Functional Data (PFD). It stands for the predictive, functional and informative-variant evidence about a VBC whose predicted effect is a protein made in an altered form (shortened, extended, or with residues added or removed) rather than an absent one. In-frame indels always reach `CDS`. Nonsense, frameshift, start-lost, stop-lost, exon-deletion and exon-duplication VBCs reach it on the branches where the protein is still expected to be made: no NMD, NMD with rescue from an alternative start codon, a potential alternative start, a proven functional alternative start, a C-terminal extension, an exon deletion or duplication that does not trigger NMD, or a duplication that includes a terminal exon. Their other branches route to `NUL`.

It holds two child lines:

- `CDS_PRD_FXN`, the predictive and functional evidence under a combination cap;
- `CDS_INF`, the informative variants.

The rule sets how the two add up and caps the family total; see Rules as documented.

Because `CDS` has many origins, read the branch first. The predictive lines record it as `workflowPath` on the `proteinConsequencePrediction` data item, and what counts as informative evidence depends on it. A scored `CDS` line has a direction and a score. A line coded NA records that the codes were evaluated and do not apply (the exon-duplication workflow codes a whole-gene duplication this way). ND means no evidence was found. On some branches (a proven functional alternative start, or a gain-type duplication that includes a terminal exon) the workflow allows only evidence toward benign, so the total cannot point toward pathogenic.
