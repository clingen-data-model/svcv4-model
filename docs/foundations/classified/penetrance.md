# Penetrance

**Proposition slot:** `penetranceQualifier` · **In a bundle:** written inline in
the Proposition, not as an entry in `concepts`

## What it means

Penetrance is the share of people carrying a pathogenic variant who show the
condition. It differs from one disease to another, and within a disease it often
rises with age. SVCv4 does not classify penetrance; it uses penetrance to judge
how much weight some observations can bear. An unaffected adult carrier means
little for a condition with low penetrance, and a great deal for one that is
close to fully penetrant.

## In the Proposition

VA-Spec 1.1.0 gives `VariantPathogenicityProposition` an optional
`penetranceQualifier`: the penetrance of the pathogenic effect, given as a coded
concept. The proposed design for the bundles places it in the Proposition as an
inline HPO term, rather than as an entry in the bundle's `concepts` section, so it has
no concept-type page of its own.

The synthetic test bundle does not carry a `penetranceQualifier`, and the
existing pages of this site do not yet describe how it is filled. In keeping
with the rule that an attribute left out was not reported, a classification
that does not state a penetrance simply leaves the slot out.

## Where penetrance enters the evidence

In the existing pages, penetrance is an **input to the evidence**, captured
where an observation or a calculation needs it, rather than a property of the
Proposition. It enters in three places:

| Where | What is captured | Code |
|---|---|---|
| Unaffected individuals | the **age-matched penetrance** for each unaffected carrier: whether the person is old enough, for this condition's penetrance estimate, for being unaffected to count. A carrier younger than the penetrance window, or a condition whose penetrance is unknown, falls in a low or unknown penetrance cell, such as `CLN_UAF_DOM_LOW`, and scores 0. | [`CLN_UAF`](../../explore/codes/CLN_UAF.md) |
| Disease allele frequency threshold | an **expected penetrance** estimate, one of the inputs (with disease prevalence and locus and allelic heterogeneity) from which the DAFT is calculated. The population frequency is compared against the DAFT. | [`POP_FRQ`](../../explore/codes/POP_FRQ.md) |
| Homozygotes in a population database | whether the MDE's **penetrance and severity** mean that affected people would not be expected in the database, which decides whether homozygous or hemizygous occurrences count at all | [`POP_HMZ`](../../explore/codes/POP_HMZ.md) |

The case model also records age-matched penetrance for alternative-cause and
segregation evidence ([`CLN_ALT`](../../explore/codes/CLN_ALT.md),
[`LOC_SEG`](../../explore/codes/LOC_SEG.md)), where an unaffected carrier at
near-complete penetrance changes how a family or a second variant is read.

## In the bundle

Each of these is a field in a data item on a leaf line, not a separate concept:

- [`unaffectedIndividualObservation`](../../explore/blocks/data-items/unaffectedIndividualObservation.md)
  carries `ageMatchedPenetrance`, read by `CLN_UAF`'s cells.
- [`daft`](../../explore/blocks/data-items/daft.md) carries the threshold
  `POP_FRQ` reads; the inputs it was calculated from, penetrance among them,
  are traced through its `sourceRecords`.
- [`homozygoteTally`](../../explore/blocks/data-items/homozygoteTally.md)
  carries the gate on whether affected people are expected in the database.

How the `penetranceQualifier` in the Proposition relates to these per-line
values, for example to the penetrance estimate behind the DAFT, is not yet set
out.

## See also

- [Disease (MDE)](disease.md): the penetrance estimates above are made for
  the MDE.
- [Data items](../evidence/data-items.md)
