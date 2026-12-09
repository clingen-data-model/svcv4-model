"""The practice-variant artifact: HTML pages written from the repo, and read back into it.

`pages` writes `index.html` and one `<slug>.html` per practice variant from
`examples/practice-variant-set/<slug>/{bundle.json,notes.md,source.md}`. `recover` reads such
pages back into a bundle and a `notes.md`. The two are inverses: recovering the generated pages
gives the repo files byte for byte (`scripts/export_pv_artifact.py --check`).
"""
