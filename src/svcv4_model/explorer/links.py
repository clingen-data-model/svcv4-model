"""Links between explorer pages: code pages, cell rows, record anchors (spec §3.4)."""

from __future__ import annotations

import re
from collections.abc import Mapping
from typing import Any

from svcv4_model.explorer.tree import Nodes

MASTER_NAMESPACE = "svcv4"
ID_RE = re.compile(r"^(?P<ns>[a-z0-9-]+):(?P<code>[A-Z0-9_]+):(?P<ver>[0-9.]+)$")


def record_anchor(key: str) -> str:
    """The HTML anchor id of an evidence, concept or variant record, from its bundle key."""
    return "r-" + re.sub(r"[^A-Za-z0-9._-]", "-", key)


class Linker:
    """Builds links for one page. `site_rel` is the relative URL from the page to the site root.

    `bundle_parents` maps a code to its parent line's code in the page's bundle, so page-minted
    codes find their host row; an explicit `bundle_parent` argument overrides it. `record_page`
    is the URL of the page that holds the bundle's record anchors; empty means this page.
    `bundle` is the page's bundle, so the Compact view can name the records a pointer reaches.
    """

    def __init__(
        self,
        nodes: Nodes,
        site_rel: str,
        bundle_parents: Mapping[str, str] | None = None,
        record_page: str = "",
        bundle: Mapping[str, Any] | None = None,
    ) -> None:
        self.nodes = nodes
        self.site_rel = site_rel
        self.bundle_parents = bundle_parents or {}
        self.record_page = record_page
        self.bundle: Mapping[str, Any] = bundle or {}

    def record_url(self, key: str) -> str:
        """URL of a record's anchor, on `record_page`."""
        return f"{self.record_page}#{record_anchor(key)}"

    def _host_and_fragment(self, code: str, bundle_parent: str | None) -> tuple[str, str]:
        bundle_parent = bundle_parent or self.bundle_parents.get(code)
        host = self.nodes.page_host(code, bundle_parent)
        return host, (f"#{code}" if host != code else "")

    def code_url(self, code: str, bundle_parent: str | None = None) -> str:
        """URL of the code's page, with `#<CODE>` when the code is a row on its host page."""
        host, frag = self._host_and_fragment(code, bundle_parent)
        return f"{self.site_rel}explore/codes/{host}/{frag}"

    def code_md(self, code: str, from_docs_rel: str, bundle_parent: str | None = None) -> str:
        """A Markdown link to the code's source page; `from_docs_rel` is the path up to docs/."""
        host, frag = self._host_and_fragment(code, bundle_parent)
        return f"[`{code}`]({from_docs_rel}explore/codes/{host}.md{frag})"

    def id_url(self, specified_by_id: str, bundle_parent: str | None = None) -> str | None:
        """URL for a master `svcv4:<CODE>:<version>` id; None for any other id.

        Ids in other namespaces stay plain text: customizing the rules is out of scope for now
        (spec §12, Q17).
        """
        m = ID_RE.match(specified_by_id)
        if not m or m["ns"] != MASTER_NAMESPACE:
            return None
        return self.code_url(m["code"], bundle_parent)
