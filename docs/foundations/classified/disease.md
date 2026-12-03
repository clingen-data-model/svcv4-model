# Disease (MDE)

**Proposition slot:** `object` · **In a bundle:** `concepts`, a
`MappableConcept` with `conceptType` `Disease` ·
**Building block:** [`Disease`](../../explore/blocks/concepts/Disease.md)

## What it means

The **MDE** (Mendelian Disease Entity) is the disease or condition the variant
is classified *against*. An MDE is a gene and phenotype pairing, not a gene
name alone. It is the object of the Proposition.

## Don't assume the same condition

The relationship between a gene and its MDEs is not one to one. One gene may be
associated with more than one MDE, with different modes of inheritance,
different mechanisms, or both: for example, a dominant gain-of-function
disorder and a separate recessive loss-of-function disorder. A classification
is therefore always made for one specific MDE, never for "the gene" in general.
The SVCv4 Standards' guidance on multiple disorders rests on this point.

Two consequences follow:

- Two classifications of the same variant against different MDEs are
  different Propositions, and can reach different results (see
  [The Proposition](proposition.md#one-variant-several-classifications)).
- Evidence gathered for one MDE does not carry over to another on its own. A
  phenotype that is specific for one condition may not be for another.

## In the bundle

The MDE is an entry in the bundle's `concepts` section, keyed by its id. It is
usually coded with a MONDO term. When a group defines its own condition rather
than using an existing term, that condition is a concept of its own, with its
own id; it is not merged with a similar MONDO term. From the synthetic test
bundle:

```json
"concepts": {
  "MONDO:0000001": {
    "id": "MONDO:0000001",
    "type": "MappableConcept",
    "conceptType": "Disease",
    "name": "test disease",
    "primaryCoding": { "system": "MONDO", "code": "MONDO:0000001" }
  }
}
```

and in the Proposition:

```json
"object": "#/concepts/MONDO:0000001"
```

The concept-type page, [`Disease`](../../explore/blocks/concepts/Disease.md),
shows the shape the practice bundles use and what points to it.

## Where the MDE matters in the evidence

Several inputs are set per MDE rather than per variant:

- The **DAFT** (disease allele frequency threshold), the ceiling on how common
  a pathogenic variant for this MDE could be, which the population frequency
  is compared against under [`POP_FRQ`](../../explore/codes/POP_FRQ.md).
- **Phenotype specificity**: whether a proband's phenotype is specific for or
  consistent with the MDE, read under
  [`CLN_AFF`](../../explore/codes/CLN_AFF.md).
- **Gene-disease validity** for the gene and MDE pair, which the SVCv4
  Standards use as a precondition on some predictive evidence and on which
  classes can be reached.

## See also

- [Gene](gene.md) and [Mode of inheritance](moi.md): the other parts of the
  gene and disease pairing.
- [`Disease` concept type](../../explore/blocks/concepts/Disease.md)
