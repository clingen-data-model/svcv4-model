A `REG` line is the regulatory family total under `PFD`: the evidence that the VBC changes how much of a gene is made, without changing the protein's sequence. It covers a VBC in a promoter or in a 5′ or 3′ untranslated region (UTR). A VBC in a distal regulatory element, such as an enhancer, has no framework of its own yet; an expert may adapt this one when an experiment links the element to the gene and the gene's validity for the MDE is moderate or stronger.

It holds two child lines: `REG_PRD_FXN` (the predictive and functional evidence under a combination cap) and `REG_INF` (informative variants). The rule adds the two and caps the family total.

The routing is set by where the VBC lies. A VBC with a predicted splice effect goes to `SPL` instead. A VBC that also reaches the coding sequence is scored on its coding path (`NUL` or `CDS`) as well, and the higher result is kept. For most such variants the predictive evidence alone is weak, so a strong result usually rests on functional or human data.

`REG` and its codes are provisional, and the route map has no regulatory entry yet. No practice variant reaches `REG`, so no bundle carries these lines.
