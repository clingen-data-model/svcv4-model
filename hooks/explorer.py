"""MkDocs hook: generate the explorer pages before each build (spec §2.5)."""

from pathlib import Path

from mkdocs.exceptions import PluginError

from svcv4_model.explorer import build_all


def on_pre_build(config, **kwargs):
    root = Path(config["config_file_path"]).parent
    try:
        build_all(root, Path(config["docs_dir"]))
    except Exception as e:
        first = (str(e).splitlines() or [""])[0]
        raise PluginError(f"explorer: {type(e).__name__}: {first}") from e
