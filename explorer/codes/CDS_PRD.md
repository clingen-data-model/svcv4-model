A `CDS_PRD` line stands for the predictive evidence about a coding-sequence VBC: initial points from the spectrum that fits how the VBC reached `CDS`, scaled by the molecular mechanism and the relevance of the VBC's exon.

It holds child lines of two kinds:

- initial-point spectra: `CDS_PRD_INIT_INSILICO` (an in-frame indel predictor), `CDS_PRD_INIT_PROT_IMP` (protein impact by decay pathway or extension), `CDS_PRD_INIT_ALT_START_IMP` and `CDS_PRD_INIT_ALT_START_FXN` (a downstream alternative start codon), and `CDS_PRD_INIT_MECH_IMP` (the altered region against the disease mechanism);
- the adjuster `CDS_PRD_EXON_REL`, which scales the initial points.

The spectrum used differs by variant type and branch. In the practice bundles, the initial points for the protein-impact, alternative-start and mechanism spectra are recorded on one `CDS_PRD_INIT` line rather than on separate spectrum lines.

Read the score as the value after scaling. The adjustment applies to positive initial points only, so a negative initial value passes through unchanged. The workflow pages note branches where the mechanism and exon adjustment is not applied: in-frame indels in a simple sequence repeat, a proven functional alternative start, and duplications that include a terminal exon. ND means no predictive data were found; the whole-gene duplication branch codes `CDS_PRD` NA.
