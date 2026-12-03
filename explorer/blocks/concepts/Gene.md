The gene that gives the classification its gene context: the gene the variant sits in and through which it is thought to act on the disease. It fills the Proposition's `geneContextQualifier` slot.

Usually the variant's own gene is the gene associated with the disease. The model does not assume so: when a curator weighs an alternative cause of disease under `CLN_ALT`, the other variant may sit in a different gene, and that gene is named by the evidence, not by the Proposition.

The concept is a GKS `MappableConcept` in the bundle's `concepts` section, keyed by its id:

- `conceptType` — `Gene`;
- `name` — the gene symbol;
- `primaryCoding` — the HGNC identifier (`system`, `code`).

**What refers to it.** The Proposition's `geneContextQualifier` points to it. Some evidence belongs to the gene, or to the gene and disease, rather than to one variant: the disease epidemiology behind the DAFT (`epidemiologyRecord`), the molecular mechanism (`molecularMechanismRecord`), the diagnostic yield of testing for a phenotype (`locusPhenotypeRecord`), and which of its transcripts and exons are relevant. These records name the gene by pointer, so one gene concept serves every record that refers to it.

The transcript the predictive evidence is read against is a separate concept, `Transcript`.
