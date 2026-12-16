"""Export the SVCv4 code tree that the docs explorer is built on.

This is the spine of the explorer: it walks the master assessment registry
(``svcv4_model.assessment``, specification ``svcv4:4.0``) from its root through
every child and writes one nested tree. Each node carries its code, ruleset id,
parent code, label and description, the group and ``methodType`` of the pattern
it instantiates, the data items it reads (the pattern's, then any of its own: key,
role, example, and the path this node reads each one from) and its output kind.

Only structure is exported. Practice-variant bundles, per-code pages and nav are
later steps (see ``docs/superpowers/specs/2026-12-02-docsite-explorer-design.md``).

Outputs:
  * docs/_generated/explorer-tree.json

Run from the repo root:

    uv run python scripts/export_explorer.py           # write the file
    uv run python scripts/export_explorer.py --check   # exit 1 if it is out of date
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from svcv4_model.assessment import (
    ASSESSMENT_TYPES,
    MASTER_NAMESPACE,
    MASTER_VERSION,
    Ruleset,
    children,
    make_spec_id,
    node_data_items,
    resolve,
    roots,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
TREE_PATH = REPO_ROOT / "docs" / "_generated" / "explorer-tree.json"

#: Version of the tree JSON contract that the map widget reads. Bump the minor
#: version for added fields, the major version for renamed or removed ones.
TREE_FORMAT = "0.3.0"


def _node(rs: Ruleset, depth: int, seen: set[str]) -> dict[str, Any]:
    if rs.id in seen:
        raise ValueError(f"cycle or repeated node in the registry at {rs.id}")
    seen.add(rs.id)
    pattern = ASSESSMENT_TYPES[rs.method_type]
    kids = [_node(resolve(c.id), depth + 1, seen) for c in children(rs.id)]
    return {
        "code": rs.code,
        "id": rs.id,
        "parent": resolve(rs.parent).code if rs.parent else None,
        "usedUnder": [resolve(u).code for u in rs.used_under],
        "depth": depth,
        "label": rs.label,
        "description": rs.description,
        "provisional": rs.provisional,
        "kind": "combining" if kids else "leaf",
        "group": pattern.group,
        "methodType": pattern.method_type,
        "patternTitle": pattern.title,
        "outputKind": pattern.output_kind,
        "dataItems": [
            {
                "key": di.key,
                "path": di.path,
                "role": di.role,
                "example": di.example,
            }
            for di in node_data_items(rs)
        ],
        "children": kids,
    }


def build_tree(namespace: str = MASTER_NAMESPACE, version: str = MASTER_VERSION) -> dict[str, Any]:
    """Return the registry of one specification release as a nested tree.

    Children keep the registry's registration order (parent-first, as written in
    ``assessment.py``), which is deterministic and reads in Summary-Table order.
    Raises ``ValueError`` unless the release has exactly one root.
    """
    top = roots(namespace, version)
    if len(top) != 1:
        raise ValueError(
            f"expected one root in {make_spec_id(namespace, version)}, "
            f"found {[r.code for r in top]}"
        )
    seen: set[str] = set()
    tree = _node(resolve(top[0].id), 0, seen)
    return {
        "treeFormat": TREE_FORMAT,
        "specification": make_spec_id(namespace, version),
        "generatedBy": "scripts/export_explorer.py",
        "nodeCount": len(seen),
        "tree": tree,
    }


def render(tree: dict[str, Any]) -> str:
    """Stable text form: sorted keys, 2-space indent, trailing newline."""
    return json.dumps(tree, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def iter_nodes(node: dict[str, Any]):
    """Depth-first walk over a tree node and its descendants."""
    yield node
    for child in node["children"]:
        yield from iter_nodes(child)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n", 1)[0])
    parser.add_argument(
        "--check",
        action="store_true",
        help="do not write; exit 1 if the committed tree differs from the registry",
    )
    args = parser.parse_args(argv)
    text = render(build_tree())
    rel = TREE_PATH.relative_to(REPO_ROOT).as_posix()
    if args.check:
        current = TREE_PATH.read_text() if TREE_PATH.exists() else None
        if current != text:
            print(
                f"{rel} is out of date. Run `uv run python scripts/export_explorer.py` "
                "and commit the result.",
                file=sys.stderr,
            )
            return 1
        print(f"  - {rel} is up to date")
        return 0
    TREE_PATH.parent.mkdir(parents=True, exist_ok=True)
    TREE_PATH.write_text(text)
    print(f"  - {rel}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
