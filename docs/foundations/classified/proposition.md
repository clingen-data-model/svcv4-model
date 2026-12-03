# The Proposition

**In a bundle:** `classification` → the `Statement` → `proposition`

## What it means

A classification answers one question: *does this variant cause this disease?*
VA-Spec writes the question as a **Proposition**, and SVCv4 uses the
`VariantPathogenicityProposition`. Its parts follow the SPOQ pattern:
**S**ubject, **P**redicate, **O**bject and **Q**ualifiers.

```text
            subject              predicate          object
   ┌────────────────────┐   ┌─────────────┐   ┌───────────────────┐
   │ the variant (VBC)  │ → │ isCausalFor │ → │ the disease (MDE) │
   └────────────────────┘   └─────────────┘   └───────────────────┘
        qualifiers: gene · mode of inheritance · transcript · penetrance
```

The Proposition states the question only. The `Statement` that holds it gives
the answer: a direction, a score and a classification (see
[Statement](../evidence/statement.md)).

## Which slot each page fills

| Slot | Holds | Page |
|---|---|---|
| `subject` | the variant being classified | [Variant (VBC)](variant.md) |
| `predicate` | always `isCausalFor` | — |
| `object` | the disease the variant is classified against | [Disease (MDE)](disease.md) |
| `geneContextQualifier` | the gene | [Gene](gene.md) |
| `modeOfInheritanceQualifier` | the mode of inheritance | [Mode of inheritance](moi.md) |
| `transcriptQualifier` | the transcript (proposed; see below) | [Transcript](transcript.md) |
| `penetranceQualifier` | penetrance | [Penetrance](penetrance.md) |

`subject`, `predicate` and `object` are required. The qualifiers narrow the
question.

`transcriptQualifier` is not part of VA-Spec 1.1.0. It is proposed for the next
version of `VariantPathogenicityProposition`. Until then, the bundle validator
sets it aside before it checks the `Statement` against the VA-Spec 1.1.0 schema.

## In the bundle

The Proposition is written inline in the `Statement`. Its slots do not repeat
the variant or the concepts; they point to them with JSON Pointers into the
bundle's `variants` and `concepts` sections (see
[Records and the bundle](../evidence/records-and-bundle.md)). From the synthetic
test bundle:

```json
"proposition": {
  "type": "VariantPathogenicityProposition",
  "subject": "#/variants/ga4gh:VA.TESTTESTTESTTESTTESTTESTTESTTEST",
  "predicate": "isCausalFor",
  "object": "#/concepts/MONDO:0000001",
  "geneContextQualifier": "#/concepts/HGNC:0001",
  "modeOfInheritanceQualifier": "#/concepts/HP:0000006",
  "transcriptQualifier": "#/concepts/NM_000001.1"
}
```

## One variant, several classifications

A classification is always made for one Proposition. Change the disease or the
mode of inheritance and the question changes, so the answer can too. One gene
can be associated with more than one disease, for example a dominant
gain-of-function disorder and a separate recessive loss-of-function disorder.
The same variant can then be pathogenic for one and benign for the other. Each
is its own `Statement` with its own Proposition, and neither says anything
about the other.

## See also

- [Statement](../evidence/statement.md): the answer to the Proposition.
- [Concept types](../../explore/blocks/index.md#concept-types): the concepts
  the qualifiers point to.
