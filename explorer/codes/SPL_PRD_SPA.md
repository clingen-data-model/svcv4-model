An `SPL_PRD_SPA` line stands for the splice prediction and the splice assay of the VBC taken together under a combination cap. It is the held value of prediction plus assay that the splice workflows record before functional evidence is added.

It holds two child lines:

- `SPL_PRD`: the splice predictive evidence, scaled by exon relevance;
- `SPL_SPA`: RNA or minigene assays of the VBC's effect on splicing.

How the assay works with the prediction depends on the splice path: on some paths the assay result scales the predictive evidence up or down, on the uncertain path it adds to it, and on the unlikely path it can only add benign evidence. The rule sets how, and sets the cap. When there is no splice assay, `SPL_SPA` is ND and this line rests on the prediction alone. In practice, read `SPL_PRD` first for the expected splice effect, then `SPL_SPA` for whether an assay confirmed, weakened or contradicted it.
