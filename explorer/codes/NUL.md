A `NUL` line is the null family total under `PFD`: the evidence that the VBC leaves no protein, for example through nonsense-mediated decay (NMD) or non-stop decay. No variant type enters `NUL` directly. Several variant types reach it through the branch where the protein is predicted to be absent, and their other branches go to `CDS`:

- nonsense and frameshift VBCs with predicted NMD and no rescue from an alternative start codon;
- frameshift and stop-lost VBCs with predicted non-stop decay;
- start-lost VBCs with no usable alternative start codon;
- exon deletions of the whole gene, subgenic deletions with predicted NMD, and deletions of the start-codon exon with no alternative start;
- exon duplications with predicted NMD.

It holds two child lines: `NUL_PRD_FXN` (the predictive and functional evidence under a combination cap) and `NUL_INF` (informative variants). The rule adds the two and caps the family total; see Rules as documented.

The branch that led to `NUL` shapes what is underneath: it sets the initial prediction and which informative variants are eligible. To see the branch, look at the decay pathway recorded on the initial-prediction evidence (`proteinConsequencePrediction.workflowPath`) under `NUL_PRD`.
