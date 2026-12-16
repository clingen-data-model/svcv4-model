# How to read this site

The site teaches the structure first, then shows it in practice. It has these
parts.

## Start here

This section: what the site is, who it is for, the problem it addresses, the
SVCv4 Standards in brief, and where the Classification Model ends and the
Method Model begins.

## Foundations

[Foundations](../foundations/index.md) has short pages in two groups:

- **What is being classified:** the Proposition, the variant (VBC), the disease
  (MDE), gene, mode of inheritance, transcript and penetrance.
- **How the evidence is structured:** the `Statement`, evidence lines, data
  items, and records and the bundle.

Each Foundations page links into the explorer below.

## Explore

The explorer follows the SVCv4 code tree: the `SVCV4` classification, then
`HOD` and `PFD`, then the families (`POP`, `CLN`, `LOC`; `MIS`, `NUL`, `CDS`,
`SPL`), then their codes down to the leaf codes.

### The map

The [code map](../explore/map.md) shows the whole tree on one page. Use + and −
to open and close a branch, or the arrow keys once the tree has focus. The
filter box finds a code by its code, method id or label. Each code links to its
page.

### Code pages

Every code has a page. Each page opens with the code's **method id**, for
example `svcv4:CLN_AFF:4.0`, in plain text so site search finds it. Search for
the full id or the bare code (`CLN_AFF`). The [code index](../explore/codes/index.md)
lists every code in tree order, with a filter, when search is not enough.

A code page has these sections:

- **What it means**, and **where it sits**: parent, siblings and children.
- **Line shape**: a skeleton of the code's evidence line. A combining code's
  line holds child lines; a leaf code's line holds data items.
- **Data items** (leaf codes): the inputs the code's rule reads, as paths into
  the bundle, each linked to its building block.
- **Cells** (some leaf codes): the case-type cells beneath the leaf.
  These are rows on the leaf's page, each with an anchor, not pages of their
  own.
- **Specification**: the method id and the pattern its rule follows. The rule
  itself is not restated.
- **Outcomes without a score**: when the line can be ND or NA.
- **In practice**: every practice-variant line specified by this code. Each
  row links to that line on its variant page, and each line there links back
  to the code page.

### Building blocks

The [building blocks](../explore/blocks/index.md) are the structures a
classification is built from, each explained once:

- **Data-item types** sit on leaf lines.
- **Record types** sit in a bundle's `evidence` section; data items point to
  them.
- **Concept types** sit in a bundle's `concepts` section; the proposition and
  records point to them.

Each building-block page lists the codes that use it. Code pages link to
building blocks instead of repeating them.

## Practice variants

The [Practice Variant Set](../examples/practice-variant-set/index.md) is 32
real-world variants curated for the SVCv4 pilots. They show the structure in
practice; the values are illustrative.

## Badges and markers

| Mark | Meaning |
|---|---|
| combining | The code's line holds child lines and combines their scores. |
| leaf | The code's line holds data items. |
| cell | A case-type cell beneath a leaf code; a row on the leaf's page. |
| provisional | The registry flags the node as provisional, for example a deeper method-level subcode. |
| *No practice example yet* | The code is in the registry, but no practice variant has a line for it. |
| *Not in registry* | A practice variant uses the code, but the registry has no node for it. |

## Reading the JSON

- **Compact | JSON.** Where a block has this switch, *Compact* shows the same
  object as short indented rows and *JSON* shows the exact text. Compact keys
  are in plain words; hover a key to see its JSON name. Ids, codes, sources and
  other technical fields sit in a fold on each row, marked **more**. Open it
  to see them. Both views hold the same content.
- **Placeholders.** In a line-shape skeleton, values in angle brackets, such as
  `<number>`, stand for real values.
- **Pointers.** A bundle keeps each variant, concept and record once, keyed by
  its id. Other parts point to it with a JSON Pointer such as
  `#/concepts/MONDO:0000001` or `#/evidence/<record id>`. A data item's
  `sourceRecords` lists the records its value came from.
- **ND, NA and NE.** A line with no score is coded instead: **ND** means no
  data was found for the code; **NA** means the code does not apply to this
  variant; **NE** means the code was not evaluated. Each is an `evidenceOutcome` in the `SVCv4` coding system. A
  scored line carries no `evidenceOutcome`. Its `name` is its code with its
  score, such as `CLN_AFF_MONO_CONS_EXCL(0.5)`; it is a label, and the score
  and direction carry the result.
- **Omitted attributes.** An attribute left out means it was not reported.
  The model does not use placeholders such as "not reported".

## Variant-type pathways and Reference

The [variant-type pathways](../explore/pathways/index.md) describe how each
kind of variant reaches a PFD family. The **Reference** pages hold the
[rules as documented](../reference/rules/index.md), spec coverage, the
glossary, credits and similar material.
