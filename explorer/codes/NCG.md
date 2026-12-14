An `NCG` line is the non-coding gene family total under `PFD`: the evidence that the VBC damages a gene whose product is an RNA, not a protein. It covers a VBC in a non-coding RNA gene, from a single base to one or more exons.

It holds two child lines: `NCG_PRD_FXN` (the predictive and functional evidence under a combination cap) and `NCG_INF` (informative variants). The rule adds the two and caps the family total.

Some VBCs in a non-coding RNA gene go elsewhere. A deletion of the whole gene, and of no other gene, is scored under `NUL` on the whole-gene deletion branch. A VBC predicted to alter splicing goes to `SPL`. A deletion that takes in more than one gene falls under the CNV standards, not this framework. For most such variants the predictive evidence alone is weak, so a strong result usually rests on functional or human data.

`NCG` and its codes are provisional, and the route map has no non-coding gene entry yet. No practice variant reaches `NCG`, so no bundle carries these lines.
