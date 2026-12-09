# Contributing

This page covers local development for the `svcv4-model` repository.

## Prerequisites

- Python ≥ 3.11
- [uv](https://docs.astral.sh/uv/) for dependency management

## Install

From the repo root:

```sh
uv sync --all-groups
```

This installs the package itself (in editable mode), the dev
dependencies (pytest, ruff, jsonschema), and the docs dependencies
(mkdocs + Material + mkdocstrings).

## Common commands

```sh
# Lint
uv run ruff check .
uv run ruff format --check .

# Tests
uv run pytest

# Regenerate JSON Schemas after a model change
uv run python scripts/export_schemas.py

# Validate every example fixture
uv run python scripts/validate_examples.py

# Serve the docs locally
uv run mkdocs serve
```

## How to add or change a model class

1. Edit the relevant module under `src/svcv4_model/`.
2. Re-export new public names from `src/svcv4_model/__init__.py` if
   you want them in `__all__` (and therefore in the generated
   schemas).
3. Add or update tests under `tests/`.
4. Re-run `uv run python scripts/export_schemas.py`. The committed
   `schemas/json/*.json` must match the freshly generated output, or
   CI will fail.
5. Validate the examples still pass: `uv run python scripts/validate_examples.py`.

## How to add or encode a worked example

Worked examples are the [Practice Variant Set](../examples/practice-variant-set/index.md) —
one entry per spreadsheet tab under `examples/practice-variant-set/<slug>/`, next
to the tab's transcription in `source.md`. To encode a captured entry:

1. Add its bundle, `bundle.json`, and the notes that walk through it, `notes.md`,
   in the same folder.
2. Check it: `uv run python scripts/validate_bundles.py`.
3. Build the site: `uv run mkdocs build --strict`. The explorer hook generates
   the page, `docs/examples/practice-variant-set/<slug>.md`, and the catalog,
   `docs/examples/practice-variant-set/index.md`, from the bundles. Neither is
   tracked; a new page also needs its entry in the `mkdocs.yml` nav.

The synthetic `examples/classification-example-01.json` scaffold remains only as
a minimal `Statement` test fixture; new examples come from the pilots.

## How to regenerate the practice-variant artifact pages

The practice variants are also kept as a private set of HTML pages (a claude.ai
artifact): a register, `index.html`, and one `<slug>.html` per variant. The repo
is the source for them. Each page lays out the variant's `notes.md` sections in
order, with the bundle's JSON windows placed in them; each window has the doc
site's Compact view and the JSON. Method codes link to their code pages on the
live doc site. The register reads gene, variant, MDE, MOI and the tab link from
each `source.md`, and the source line and open questions from `notes.md`.

Both scripts need [pandoc](https://pandoc.org) on the PATH.

```sh
# Write the pages (build/ is not tracked)
uv run python scripts/export_pv_artifact.py build/pv-artifact

# Check that the pages give back the repo files: each page is written to a
# temporary folder and read back, and must match bundle.json byte for byte
# and notes.md exactly. Nothing in the repo is written.
uv run python scripts/export_pv_artifact.py --check
```

Publishing the pages is a manual step. An edit made on a published page can be
brought back with `scripts/recover_pvs_bundles.py <dir-of-pages>`, which writes
each `bundle.json` and `notes.md` (use `--root` to write somewhere else first and
compare). In the evidence section, a record's prose is one paragraph plus any
**Note:** or **Check:** paragraphs after it; another paragraph starts the next
record's prose, so add prose there in the repo rather than on the page.

## Style

- Ruff is configured in `pyproject.toml` (line length 100, target
  Python 3.11, selected lint rules `E F I B UP SIM`). Match the
  existing style; format with `uv run ruff format`.
- Pydantic models use `model_config = ConfigDict(extra="forbid")` —
  schema strictness is intentional. Don't relax it without a reason
  documented in the diff.
- Every public field has a `Field(..., description="...")`. That
  description ends up in the JSON Schema and the rendered docs;
  keep it accurate.

## Releasing

Release tooling will land when the first published release is in
sight. Until then, the model is still pre-1.0 and breaking changes
are expected.
