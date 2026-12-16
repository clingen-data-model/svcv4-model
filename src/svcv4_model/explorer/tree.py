"""The registry code tree, as the explorer sees it (spec §3.1, §12)."""

from __future__ import annotations

import json
import re
from pathlib import Path

TREE_PATH = Path(__file__).resolve().parents[3] / "docs" / "_generated" / "explorer-tree.json"
SHORT_DESCRIPTION_MAX = 160
#: The pattern of a case type (a cell), hosted on its parent's page.
CELL_METHOD_TYPE = "case-count-grouping-assessment"
#: A sentence ends at ". " before an uppercase letter, but not after "e.g." or "i.e.".
_SENTENCE_END = re.compile(r"(?<!\be\.g\.)(?<!\bi\.e\.)(?<=\.)\s+(?=[A-Z])")


class Nodes:
    """Registry nodes with their parent/child links and cell/page-host rules."""

    def __init__(self, tree: dict) -> None:
        self._node: dict[str, dict] = {}
        self._parent: dict[str, str | None] = {}
        self._kids: dict[str, list[str]] = {}
        self._walk(tree["tree"], None)

    def _walk(self, node: dict, parent: str | None) -> None:
        code = node["code"]
        self._node[code] = node
        self._parent[code] = parent
        self._kids.setdefault(code, [])
        if parent is not None:
            self._kids[parent].append(code)
        for child in node.get("children", []):
            self._walk(child, code)

    def all_codes(self) -> list[str]:
        """Every code in the registry tree, cells included."""
        return list(self._node)

    def node(self, code: str) -> dict:
        """The raw tree node for a registry code."""
        return self._node[code]

    def short_description(self, code: str) -> str:
        """The first sentence of the code's description (else its label), capped at a
        word boundary."""
        node = self._node[code]
        text = (node.get("description") or "").strip()
        text = _SENTENCE_END.split(text, maxsplit=1)[0] if text else node["label"]
        if len(text) > SHORT_DESCRIPTION_MAX:
            head = text[:SHORT_DESCRIPTION_MAX]  # room for "…" once the cut word goes
            cut = head.rfind(" ")
            text = (head[:cut] if cut > 0 else head[: SHORT_DESCRIPTION_MAX - 1]).rstrip(
                " ,;:—–-("
            ) + "…"
        return text

    def in_registry(self, code: str) -> bool:
        """Whether the code is in the registry tree."""
        return code in self._node

    def parent(self, code: str) -> str | None:
        """The parent code."""
        return self._parent.get(code)

    def children(self, code: str) -> list[str]:
        """The child codes."""
        return list(self._kids.get(code, []))

    def used_under(self, code: str) -> list[str]:
        """For a shared step, the codes it sits under in a bundle (else empty)."""
        return list(self._node.get(code, {}).get("usedUnder", []))

    def steps_used_under(self, code: str) -> list[str]:
        """The shared steps that sit under ``code`` in a bundle."""
        return [c for c, n in self._node.items() if code in n.get("usedUnder", [])]

    def ancestors(self, code: str) -> list[str]:
        """Root-first path to the code, inclusive."""
        out: list[str] = []
        c: str | None = code
        while c is not None:
            out.append(c)
            c = self._parent.get(c)
        return out[::-1]

    def is_cell(self, code: str) -> bool:
        """A case type: a count-times-points row of the code above it (e.g. a CLN_AFF or
        an x_INF class), shown on that code's page."""
        return code in self._node and self._node[code].get("methodType") == CELL_METHOD_TYPE

    def page_host(self, code: str, bundle_parent: str | None = None) -> str:
        """The code whose page shows this code: itself, or the nearest non-cell ancestor."""
        if code not in self._node:
            # page-minted: a row beneath a registry leaf or a cell, else its own page
            if bundle_parent in self._node and (
                self.display_kind(bundle_parent) == "leaf" or self.is_cell(bundle_parent)
            ):
                return self.page_host(bundle_parent)
            return code
        c = code
        while self.is_cell(c):
            parent = self._parent[c]
            assert parent is not None
            c = parent
        return c

    def page_codes(self) -> list[str]:
        """Codes that get a page: every code but a cell."""
        return [c for c in self._node if not self.is_cell(c)]

    def display_kind(self, code: str) -> str:
        """Leaf if every child is a cell (e.g. CLN_AFF), else the tree's kind."""
        kids = self.children(code)
        if kids and all(self.is_cell(k) for k in kids):
            return "leaf"
        return self._node[code]["kind"] if code in self._node else "leaf"


def load_nodes(path: Path = TREE_PATH) -> Nodes:
    """Load the committed registry tree."""
    return Nodes(json.loads(path.read_text()))
