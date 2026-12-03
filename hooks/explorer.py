"""MkDocs hook: generate the explorer pages before each build (spec §2.5)."""

from pathlib import Path

from svcv4_model.explorer import build_all


def on_pre_build(config, **kwargs):
    root = Path(config["config_file_path"]).parent
    build_all(root, Path(config["docs_dir"]))
