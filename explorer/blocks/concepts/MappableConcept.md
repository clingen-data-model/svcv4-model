The general GKS class for a named, coded concept, shown here for concepts that are not a gene, disease, mode of inheritance or transcript. Every entry in the bundle's `concepts` section has the `type` `MappableConcept`. Most also carry a `conceptType` (`Gene`, `Disease`, `MOI`, `Transcript`) and have their own page. This page covers those that carry none, because no concept type applies.

Its fields are those of the GKS class:

- `id` — the concept's id, which is also its key in `concepts`;
- `name` — a label;
- `primaryCoding` — the term the concept is coded with, as `system` and `code`;
- `mappings` — codings for the same concept in other systems, each with its relation, when known;
- `conceptType` — absent on concepts shown here.

A concept needs at least a `name` or a `primaryCoding`. Fields that are not known are left out.

**Where it comes from.** A term that a record or data item needs to name, taken from the terminology the source uses.

**What refers to it.** Records and data items point to such a concept with a JSON Pointer into `concepts` (`#/concepts/<id>`), so the concept is kept once however many entries name it. The Proposition's slots each point to one of the typed concepts, not to one of these.
