A part of the protein, such as a domain, a motif or the run of residues an exon encodes, and what is known of its role. Whether a VBC removes or alters a part of the protein that matters bears on its predicted effect, so a classification needs the feature and its source.

The record is a plain VA-Spec `DataItem` with `name` `proteinFeatureRecord`. It belongs to the gene, not to one variant. Its `value` varies with the feature described:

- `gene`, `transcript` and `protein` — the gene, the transcript the positions are given on, and the UniProt protein;
- `kind`, `name` and the position fields (`start`, `end`, `residues`, `sequence`, `exons`) — what the feature is and where it lies;
- `functionalRoleEstablished` — whether the feature's role in the protein's function is well established;
- `length`, `domains`, `firstDomain`, `segment`, `signalPeptide`, `enclosingDomain`, `enclosingFeature` — the protein's length and the annotated features in or around the region;
- `inFrameAtg` — in-frame start codons in the region, where a start codon is at issue;
- `pathogenicVariantsInRegion` — pointers into the bundle's `variants` section for pathogenic variants in the region.

**Where it comes from.** UniProt annotations, read directly where `specifiedBy` names the method, and the literature on the protein, cited in `reportedIn`.

**What points to it.** The `criticalRegion` data item on `CDS_PRD_INIT` and `SPL_PRD_INIT` lines lists this record in `sourceRecords`, as does the `proteinConsequencePrediction` data item on `CDS_PRD_INIT` and `NUL_PRD_INIT` lines. The record describes the feature; whether the VBC's region counts as critical is the curator's judgment, kept on `criticalRegion`.
