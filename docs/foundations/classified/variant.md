# Variant (VBC)

**Proposition slot:** `subject` · **In a bundle:** `variants`, as a GA4GH VRS
`Allele`

## What it means

The **VBC** (variant being classified) is the single variant under evaluation.
Every workflow gathers evidence *about* it, and every line of evidence in a
classification is, in the end, evidence about this one variant. It is the
subject of the Proposition.

## In the bundle

The VBC is an entry in the bundle's `variants` section, keyed by its id. It is
written as a GA4GH VRS `Allele`: a location on a reference sequence and the
sequence state at that location. The Proposition's `subject` points to it. From
the synthetic test bundle:

```json
"variants": {
  "ga4gh:VA.TESTTESTTESTTESTTESTTESTTESTTEST": {
    "id": "ga4gh:VA.TESTTESTTESTTESTTESTTESTTESTTEST",
    "type": "Allele",
    "name": "NC_000001.11:g.1000A>G",
    "location": {
      "type": "SequenceLocation",
      "sequenceReference": {
        "type": "SequenceReference",
        "refgetAccession": "SQ.TESTTESTTESTTESTTESTTESTTESTTEST"
      },
      "start": 999,
      "end": 1000
    },
    "state": { "type": "LiteralSequenceExpression", "sequence": "G" }
  }
}
```

and in the Proposition:

```json
"subject": "#/variants/ga4gh:VA.TESTTESTTESTTESTTESTTESTTESTTEST"
```

The VRS id (`ga4gh:VA.…`) is computed from the allele itself, so two systems
that describe the same allele arrive at the same id. Other identifiers for the
same variant, such as a ClinVar or ClinGen Allele Registry (CAID) id, can be
carried on the `Allele` alongside it.

## Other variants in `variants`

The VBC is not the only variant a classification names. Evidence often refers
to others: a second variant found in trans in an affected individual, an
alternative cause of disease, or an informative variant at the same codon.
These also live in `variants`, each once, and the records that mention them
point to them. Only the Proposition's `subject` marks which one is being
classified.

## Records that point to it

Collected records name the variant by pointer rather than repeating it. In the
synthetic bundle, the case record's `subject` and the population frequency
record's `focus` both point to the VBC:

```json
"svcv4.record:TINY.proband-1": {
  "id": "svcv4.record:TINY.proband-1",
  "type": "CaseObservation",
  "subject": "#/variants/ga4gh:VA.TESTTESTTESTTESTTESTTESTTESTTEST"
}
```

## See also

- [The Proposition](proposition.md)
- [Records and the bundle](../evidence/records-and-bundle.md): the `variants`
  section, ids and pointers.
- [Building blocks](../../explore/blocks/index.md): the record types that point
  to variants.
