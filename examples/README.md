# Examples

Example payloads, each checked in CI.

Run the validation locally:

```sh
uv run python scripts/validate_examples.py
uv run python scripts/validate_bundles.py
```

## Files

| File | What it illustrates |
|---|---|
| [`classification-example-01.json`](classification-example-01.json) | A minimal, illustrative `Statement` with two `EvidenceLine`s (one clinical observation, one functional assay). All values are **placeholder content** — the shape is real; the data is not. Checked by the `Statement` model and `schemas/json/Statement.schema.json`. |
| [`case-inputs/<WORKFLOW>.json`](case-inputs/) | One input per Case workflow, its `case` checked against `schemas/json/case/<WORKFLOW>.schema.json` and the rest against `WorkflowParameters`. Values come from the Practice Variant Set entry named on the [Case applicability](../docs/reference/case-applicability.md) page. `scripts/export_case_views.py` fills that page's JSON examples from them. |
| [`practice-variant-set/`](practice-variant-set/) | The 32 practice-variant bundles, with notes and the source transcriptions; see its [README](practice-variant-set/README.md). Checked by `scripts/validate_bundles.py`. |

These examples will grow and gain fidelity as the SVCv4 Standards and
the GA4GH GKS VA-Spec SVCv4 community profile firm up. Today they
exist primarily to exercise the scaffold and to give downstream
implementers a concrete target to test against.
