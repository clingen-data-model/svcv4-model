A `CDS_INF` line stands for informative variants: variants other than the VBC, classified for the same MDE, that inform its classification. For `CDS` what counts as informative depends on how the VBC reached the family. The workflow pages give these eligibility rules:

- in-frame indels in a simple sequence repeat: a shorter repeat length for pathogenic informative variants, a longer one for benign;
- other in-frame indels, including small in-frame duplications: an effect the same as or less damaging than the VBC's for pathogenic, the same or more damaging for benign;
- exon deletions: a variant deleting a similarly altered or removed region;
- exon duplications: variants duplicating a similar region, with an effect no more damaging than the VBC's for pathogenic, no less damaging for benign;
- nonsense and frameshift: a P/LP premature stop between the VBC and the alternative start (rescue branch) or downstream of the VBC (no-NMD branch);
- extensions (frameshift or stop-lost): variants with an equivalent protein extension;
- start-lost: distinct variants within the start codon.

It holds the `informativeVariant` data item (`variant`, `classification`, `aminoAcid`, which routes same versus distinct amino-acid change, `grantham`, and `reviewStatus`, a gate) and the `criticalRegion` data item (`kind`). The registry's groups for `CDS_INF` are currently generic placeholders. The branch-specific groups are still to be captured, as the variant-impact pathways reference explains. The rule sets the points and cap; see Rules as documented.

Only distinct variants count, each must have reached its classification through evidence other than the VBC's, and an external classification must pass the review-status gate and a circularity check. Informative-variant points are not scaled by exon relevance. Variants of uncertain significance do not move the score, and ND means no informative variants were found. On the proven functional alternative-start and terminal-exon gain branches only benign informative variants count; a P/LP informative variant there is a reason to reconsider the path. The practice bundles also carry lines coded `CDS_INF_BLB`, which the registry does not define.
