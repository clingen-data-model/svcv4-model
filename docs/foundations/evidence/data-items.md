# Data items

**In a bundle:** in a leaf line's `hasEvidenceItems` ·
**Explore:** [data-item types](../../explore/blocks/index.md#data-items)

## What a data item is

A data item is the curated structure a leaf code's rule reads: the values a
curator judged the code on. It is a VA-Spec `DataItem` with two parts:

| Field | Holds |
|---|---|
| `name` | the data-item type, such as `alleleFrequency` or `affectedCaseObservation`. Each type has a building-block page. |
| `value` | the curated values, as an object whose fields depend on the type, and `sourceRecords` |

Data items sit only on leaf lines, or on the cell lines beneath a leaf.
Combining lines hold child lines instead (see
[Evidence lines](evidence-lines.md#combining-lines-and-leaf-lines)).

## `sourceRecords`: where a value came from

A data item's `value` may include `sourceRecords`: JSON Pointers to the records
in the bundle's `evidence` section that the value was taken or calculated from.
From the synthetic test bundle, the two data items on a `POP_FRQ` line
(placeholders in angle brackets):

```json
{
  "type": "DataItem",
  "name": "alleleFrequency",
  "value": {
    "faf": "<number>",
    "sourceRecords": ["#/evidence/svcv4.record:TINY.gnomad"]
  }
}
```

```json
{
  "type": "DataItem",
  "name": "daft",
  "value": {
    "value": "<number>",
    "sourceRecords": ["#/evidence/svcv4.record:TESTG-test.epidemiology"]
  }
}
```

The filtering allele frequency points to the gnomAD frequency result it was
read from; the DAFT points to the disease epidemiology it was calculated from.
A data item can also point to a record for another reason. In the synthetic
bundle an `affectedCaseObservation` names the case it describes in `case`, and
lists the same record in `sourceRecords`:

```json
{
  "type": "DataItem",
  "name": "affectedCaseObservation",
  "value": {
    "case": "#/evidence/svcv4.record:TINY.proband-1",
    "phenotypeSpecificity": "SPECIFIC",
    "testingExtent": "THOROUGH",
    "sourceRecords": ["#/evidence/svcv4.record:TINY.proband-1"]
  }
}
```

Fields a curator did not find or report are left out. A data item never holds
placeholders such as "not reported".

## Data items and records

| | Data item | Record |
|---|---|---|
| Where | on a leaf line, inside the `Statement` | in the bundle's `evidence` section |
| What | the curated values one code's rule reads | the evidence as collected: a case, a frequency result, a study, an earlier classification |
| Shape | named by the code's needs (`alleleFrequency`, `daft`) | a VA-Spec class such as `CohortAlleleFrequencyStudyResult`, or a `DataItem` with a record name such as `epidemiologyRecord` |
| Reuse | belongs to one line | kept once, keyed by its id; any number of data items can point to it |

A record can serve several codes. One case record, for example, can be the
source of observations under more than one clinical code. Keeping it once in
`evidence` and pointing to it avoids copying it into each line. See
[Records and the bundle](records-and-bundle.md).

## Finding a data item's page

Each data-item type has a page under
[Building blocks](../../explore/blocks/index.md#data-items), for example
[`alleleFrequency`](../../explore/blocks/data-items/alleleFrequency.md) and
[`affectedCaseObservation`](../../explore/blocks/data-items/affectedCaseObservation.md).
It shows the fields the rules read and lists the codes whose lines carry it.
Each code page in turn lists the data items its rule reads, linked to these
pages.

## See also

- [Evidence lines](evidence-lines.md)
- [Records and the bundle](records-and-bundle.md)
- [Code index](../../explore/codes/index.md)
