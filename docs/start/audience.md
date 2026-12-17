# Who it's for

The site has three kinds of reader. Each needs something different from it, so
each has a short reading path below. All three paths start with
[The problem](the-problem.md), which shows the same classification at
increasing depth.

## Implementers

People who build tools: curation interfaces, scorers, exporters and importers.

**What you need:** the full code tree, the shape of the line at each code, the
data items and records a leaf line carries, and the JSON Schemas.

1. [The problem](the-problem.md): the levels of detail a tool may need to
   handle.
2. [Classification vs Method model](classification-vs-method.md): what this
   model carries and what it leaves to the methods.
3. The [code map](../explore/map.md), then the code pages: each gives the line
   shape and, for a leaf code, its data items as paths into the bundle.
4. The [building blocks](../explore/blocks/index.md): each data-item, record
   and concept type, with the codes that use it.
5. [JSON Schemas](../reference/schemas.md) and the
   [Python API](../reference/model.md).

## Producers

Labs, VCEPs and curation groups that emit SVCv4 classifications.

**What you need:** what a classification contains at each level of detail,
which data items each leaf code expects, and how to point to the records you
collected.

1. [The problem](the-problem.md): the depth ladder, from a summary-level
   classification to a fully evidence-based one.
2. [SVCv4 Standards in brief](svcv4-in-brief.md): points, codes and the
   Summary Table.
3. The [code index](../explore/codes/index.md): find the codes you score and
   read their *Data items* sections.
4. The [building blocks](../explore/blocks/index.md), in particular the record
   types, for the collected records a data item points to.
5. The [Practice Variant Set](../examples/practice-variant-set/index.md):
   worked examples.

## Consumers

Anyone who reads or ingests an SVCv4 classification.

**What you need:** how to read a `Statement` and walk down its lines, and what
ND, NA and NE mean.

1. [SVCv4 Standards in brief](svcv4-in-brief.md): the classification bands
   and the Summary Table.
2. [The problem](the-problem.md): what each level of detail lets you answer.
3. [How to read this site](reading-this-site.md): badges, markers, pointers,
   and ND / NA / NE.
4. The [code map](../explore/map.md): follow a classification from the top
   down.
5. The [Glossary](../reference/glossary.md) for terms such as VBC and MDE.

## Reviewers

If you are reviewing the model, the most useful feedback is whether the
**shape** of the evidence matches how curators and tools actually work: a field
named oddly, missing, redundant or scoped wrong. Open items are listed on
[Known gaps](../reference/known-gaps.md).
