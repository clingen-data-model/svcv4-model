A `PFD` line is the second top line of the classification. It carries the predictive and functional evidence about the VBC's molecular effect, labeled Variant Impact in the Summary Table.

It holds one family line per variant-impact family:

- `MIS`, a missense VBC (single amino-acid change);
- `NUL`, a null VBC (absent protein);
- `CDS`, a coding-sequence VBC (alteration, elongation or truncation);
- `SPL`, a splice VBC (altered splicing).

The variant type selects the family. A missense VBC goes to `MIS`; canonical splice, intronic and synonymous variants go to `SPL`; an in-frame indel goes to `CDS`. Nonsense, frameshift, start-lost, stop-lost, exon-deletion and exon-duplication variants go to `NUL` or `CDS`, by the branch their variant-type workflow takes, such as whether nonsense-mediated decay is predicted. For a missense VBC, the missense workflow also assesses the splice path and applies the higher of the two.

Only the selected family contributes to the `PFD` score. A family line that is present but not counted carries the not-contributing marker. So read a `PFD` line by first finding the contributing family, then following its prediction, functional and informative-variant lines beneath. The rule sets how each family's parts combine.
