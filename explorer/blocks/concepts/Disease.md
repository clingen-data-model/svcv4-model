The disease the variant is classified against: the Mendelian Disease Entity (MDE), a pairing of gene and phenotype rather than a gene name alone. It fills the Proposition's `object` slot, so it is part of the question the classification answers.

A gene can be associated with more than one MDE, with different modes of inheritance or mechanisms. A classification is therefore always made for one MDE, and two classifications of the same variant against different MDEs are different Propositions that can reach different results. Evidence gathered for one MDE does not carry over to another on its own.

The concept is a GKS `MappableConcept` in the bundle's `concepts` section, keyed by its id:

- `conceptType` — `Disease`;
- `name` — the disease's label;
- `primaryCoding` — the term it is coded with, usually from MONDO (`system`, `code`).

When a group defines its own condition rather than using an existing term, that condition is a concept of its own with its own id; it is not merged with a similar MONDO term.

**What refers to it.** The Proposition's `object` points to it, and so does the `object` of any cited `Statement` record about the same disease. Several inputs are set per MDE rather than per variant: the DAFT behind `POP_FRQ` (from an `epidemiologyRecord`), the phenotype specificity judged on each case under `CLN_AFF`, the molecular mechanism (`molecularMechanismRecord`), and the gene-disease validity of the pair.
