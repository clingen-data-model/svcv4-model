"""Links between explorer pages: code pages, derived-spec sections, record anchors (spec §3.4)."""

from __future__ import annotations

import re

from svcv4_model.explorer.tree import Nodes

MASTER_NAMESPACE = "svcv4"
_ID_RE = re.compile(r"^(?P<ns>[a-z0-9-]+):(?P<code>[A-Z0-9_]+):(?P<ver>[0-9.]+)$")


def record_anchor(key: str) -> str:
    """The HTML anchor id of an evidence, concept or variant record, from its bundle key."""
    return "r-" + re.sub(r"[^A-Za-z0-9._-]", "-", key)


class Linker:
    """Builds links for one page. `site_rel` is the relative URL from the page to the site root."""

    def __init__(self, nodes: Nodes, site_rel: str) -> None:
        self.nodes = nodes
        self.site_rel = site_rel

    def _host_and_fragment(self, code: str, bundle_parent: str | None) -> tuple[str, str]:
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
        """URL for a `<namespace>:<CODE>:<version>` id, or None if it is not an SVCv4 id."""
        m = _ID_RE.match(specified_by_id)
        if not m:
            return None
        ns, code, ver = m["ns"], m["code"], m["ver"]
        if ns == MASTER_NAMESPACE:
            return self.code_url(code, bundle_parent)
        if ns.endswith("-" + MASTER_NAMESPACE):
            host = self.nodes.page_host(code, bundle_parent)
            return f"{self.site_rel}explore/codes/{host}/#{ns}-{ver}"
        return None
