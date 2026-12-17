# Foundations

Short pages on the parts of an SVCv4 classification, in two groups. Each page
says what the part means and where it sits in a bundle, then links into
[Explore](../explore/map.md), where the generated pages show the structure in
full. The Foundations pages teach; the Explore pages show the shapes and list
what uses them.

!!! note "Draft"

    The SVCv4 Standards are not yet finalized and are still changing to varying
    degrees, and this model changes with them. The examples on these pages are
    synthetic: they show shapes, not real curations.

## What is being classified

A classification is about one question: does this variant cause this disease,
under these conditions? These pages cover the parts of that question.

| Page | What it covers | Proposition slot |
|---|---|---|
| [The Proposition](classified/proposition.md) | the question as a whole, in subject, predicate, object and qualifiers | — |
| [Variant (VBC)](classified/variant.md) | the variant being classified | `subject` |
| [Disease (MDE)](classified/disease.md) | the Mendelian Disease Entity it is classified against | `object` |
| [Gene](classified/gene.md) | the gene context | `geneContextQualifier` |
| [Mode of inheritance](classified/moi.md) | how the variant and disease are inherited | `modeOfInheritanceQualifier` |
| [Transcript](classified/transcript.md) | the transcript the predictive evidence is read against | `transcriptQualifier` (proposed) |
| [Penetrance](classified/penetrance.md) | how penetrance enters a classification | `penetranceQualifier` |

## How the evidence is structured

The answer to that question is a `Statement`, backed by lines of evidence,
backed by curated data items, backed by collected records.

| Page | What it covers |
|---|---|
| [Statement](evidence/statement.md) | the classification itself, and the root of the code tree |
| [Evidence lines](evidence/evidence-lines.md) | one line per code: combining and leaf lines, `specifiedBy`, scores, ND, NA and NE |
| [Data items](evidence/data-items.md) | the curated values on a leaf line, and how they point to records |
| [Records and the bundle](evidence/records-and-bundle.md) | the four sections of a bundle, ids, pointers and the bundle format version |

## Where to go next

- [Code map](../explore/map.md): the whole SVCv4 code tree on one page.
- [Code index](../explore/codes/index.md): every code and its method id.
- [Building blocks](../explore/blocks/index.md): the data items, records and
  concepts a classification is made of.
