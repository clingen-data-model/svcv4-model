# Mode of inheritance (MOI)

**Proposition slot:** `modeOfInheritanceQualifier` · **In a bundle:**
`concepts`, a `MappableConcept` with `conceptType` `MOI` ·
**Building block:** [`MOI`](../../explore/blocks/concepts/MOI.md)

## What it means

The mode of inheritance says how the variant's relationship to the MDE is
inherited: monoallelic (autosomal dominant), biallelic (autosomal recessive),
X-linked, or semidominant. It is part of the question being asked, so a change
of MOI is a change of Proposition.

## How MOI changes which codes apply

MOI is not descriptive metadata. It steers which path the evidence takes, so an
incorrect MOI can send a classification down the wrong path without any other
sign of error. For example:

| Code | What MOI decides |
|---|---|
| [`CLN_AFF`](../../explore/codes/CLN_AFF.md) | which group of cells an affected proband is scored in: the monoallelic cells (`CLN_AFF_MONO_…`) or the biallelic cells (`CLN_AFF_BIAL_…`), which also look at the second variant in trans |
| [`POP_HMZ`](../../explore/codes/POP_HMZ.md) | which cell homozygous or hemizygous occurrences fall in: dominant MDE (`POP_HMZ_DOM`) or semidominant, recessive or X-linked MDE (`POP_HMZ_OTH`) |
| [`LOC_SEG`](../../explore/codes/LOC_SEG.md) | how co-segregation in a family is read; segregation cannot be assessed without an MOI |
| [`LOC_PHE`](../../explore/codes/LOC_PHE.md) | nothing: locus phenotype specificity does not depend on MOI |

The [`MOI` concept-type page](../../explore/blocks/concepts/MOI.md) lists every
code whose rule reads the MOI.

## In the bundle

The MOI is an entry in the bundle's `concepts` section, coded with an HPO
inheritance term (from the "Mode of inheritance" branch of HPO). From the
synthetic test bundle:

```json
"concepts": {
  "HP:0000006": {
    "id": "HP:0000006",
    "type": "MappableConcept",
    "conceptType": "MOI",
    "name": "Autosomal dominant inheritance",
    "primaryCoding": { "system": "HP", "code": "HP:0000006" }
  }
}
```

and in the Proposition:

```json
"modeOfInheritanceQualifier": "#/concepts/HP:0000006"
```

Rules that depend on MOI read it from the Proposition, at the path
`proposition.modeOfInheritanceQualifier`.

## See also

- [Disease (MDE)](disease.md): one gene can have MDEs with different modes of
  inheritance.
- [`MOI` concept type](../../explore/blocks/concepts/MOI.md)
