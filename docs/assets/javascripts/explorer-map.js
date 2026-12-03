/* The code map (spec §5): turns the static nested list in #explorer-map into a collapsible
 * ARIA tree with a filter, Expand all / Collapse all, keyboard movement and the selected code
 * kept in the URL hash. Without this script the page is still a plain nested list of links.
 *
 * Each item is <li><a data-code="CODE" href="…"><code>CODE</code></a>
 * <span class="xm-label">label</span> <span class="xm-badge">…</span>… [<ul>…</ul>]</li>.
 * The full id is computed (svcv4:<CODE>:4.0), so map-data.json is not fetched.
 */
(function () {
  const OPEN_DEPTH = 2; // items above this depth start open: SVCV4, HOD / PFD, then families

  function initMap(root) {
    if (root.dataset.xmReady) return; // document$ fires again on instant navigation
    const tree = root.querySelector(":scope > ul");
    if (!tree) return;
    root.dataset.xmReady = "1";

    const items = []; // pre-order
    const byCode = new Map();

    function walk(ul, depth, parent) {
      for (const li of ul.children) {
        if (li.tagName !== "LI") continue;
        const link = li.querySelector(":scope > a[data-code], :scope > p > a[data-code]");
        const sub = li.querySelector(":scope > ul");
        const code = link ? link.dataset.code : "";
        const label = li.querySelector(":scope .xm-label");
        const item = {
          li, link, sub, code, depth, parent, kids: [],
          text: [code, "svcv4:" + code + ":4.0", label ? label.textContent : ""]
            .join("\n").toLowerCase(),
        };
        li.dataset.code = code;
        li.setAttribute("role", "treeitem");
        li.setAttribute("aria-level", String(depth + 1));
        li.tabIndex = -1;
        if (link) link.tabIndex = -1; // the tree item takes focus; Enter follows the link
        const toggle = document.createElement(sub ? "button" : "span");
        toggle.className = "xm-toggle";
        if (sub) {
          toggle.type = "button";
          toggle.tabIndex = -1;
          sub.setAttribute("role", "group");
        } else {
          toggle.setAttribute("aria-hidden", "true");
        }
        li.insertBefore(toggle, li.firstChild);
        item.toggle = sub ? toggle : null;
        if (parent) parent.kids.push(item);
        items.push(item);
        if (code) byCode.set(code, item);
        if (sub) walk(sub, depth + 1, item);
      }
    }
    walk(tree, 0, null);
    if (!items.length) return;

    tree.classList.add("xm-tree");
    tree.setAttribute("role", "tree");
    tree.setAttribute("aria-label", "SVCv4 codes");

    const open = new Set();
    let query = "";
    let active = items[0];

    function openToDepth() {
      open.clear();
      items.forEach((it) => {
        if (it.sub && it.depth < OPEN_DEPTH) open.add(it);
      });
    }

    function openAncestors(item) {
      for (let p = item.parent; p; p = p.parent) open.add(p);
    }

    // ── controls ────────────────────────────────────────────────────────────
    const controls = document.createElement("div");
    controls.className = "xm-controls";
    controls.innerHTML =
      '<button type="button" data-xm="expand">Expand all</button> ' +
      '<button type="button" data-xm="collapse">Collapse all</button>';
    const status = document.createElement("p");
    status.className = "xm-status";
    status.setAttribute("aria-live", "polite");
    root.insertBefore(status, tree);
    root.insertBefore(controls, status);

    controls.addEventListener("click", (e) => {
      const btn = e.target.closest("button[data-xm]");
      if (!btn) return;
      open.clear();
      if (btn.dataset.xm === "expand") items.forEach((it) => it.sub && open.add(it));
      render();
    });

    // ── filter ──────────────────────────────────────────────────────────────
    const filter = document.getElementById("map-filter");
    if (filter) {
      filter.hidden = false;
      filter.addEventListener("input", () => {
        query = filter.value.trim().toLowerCase();
        if (query) {
          open.clear();
          items.forEach((it) => {
            if (it.text.includes(query)) openAncestors(it);
          });
        } else {
          openToDepth();
        }
        render();
      });
    }

    // ── rendering ───────────────────────────────────────────────────────────
    function isShown(item) {
      if (item.li.hidden) return false;
      for (let p = item.parent; p; p = p.parent) if (!open.has(p)) return false;
      return true;
    }

    function visible() {
      return items.filter(isShown);
    }

    function render() {
      // An item shows when there is no filter, or it matches, or something below or above it does.
      const match = new Set();
      const keep = new Set();
      if (query) {
        items.forEach((it) => {
          if (!it.text.includes(query)) return;
          match.add(it);
          for (let p = it; p; p = p.parent) keep.add(p);
        });
      }
      let count = 0;
      items.forEach((it) => {
        const hit = match.has(it);
        const underHit = query && (function () {
          for (let p = it.parent; p; p = p.parent) if (match.has(p)) return true;
          return false;
        })();
        it.li.hidden = Boolean(query) && !keep.has(it) && !underHit;
        it.li.classList.toggle("xm-match", hit);
        let marker = it.li.querySelector(":scope > .xm-hit");
        if (hit && !marker) {
          marker = document.createElement("span");
          marker.className = "xm-hit";
          marker.textContent = "match";
          it.li.insertBefore(marker, it.sub || null);
        } else if (!hit && marker) {
          marker.remove();
        }
        if (hit) count++;
        if (it.sub) {
          const isOpen = open.has(it);
          it.sub.hidden = !isOpen;
          it.li.setAttribute("aria-expanded", String(isOpen));
          it.toggle.textContent = isOpen ? "−" : "+";
          it.toggle.setAttribute("aria-label", (isOpen ? "Close " : "Open ") + it.code);
        }
      });
      status.textContent = query
        ? count === 1 ? "1 code matches." : count + " codes match."
        : "";
      if (!isShown(active)) {
        let p = active.parent;
        while (p && !isShown(p)) p = p.parent;
        active = p || visible()[0] || items[0];
      }
      items.forEach((it) => {
        it.li.tabIndex = it === active ? 0 : -1;
      });
    }

    // ── selection, hash, focus ──────────────────────────────────────────────
    function select(item, focus) {
      active = item;
      items.forEach((it) => {
        it.li.tabIndex = it === item ? 0 : -1;
        if (it === item) it.li.setAttribute("aria-selected", "true");
        else it.li.removeAttribute("aria-selected");
      });
      if (item.code && location.hash !== "#" + item.code) {
        history.replaceState(history.state, "", "#" + item.code);
      }
      if (focus) item.li.focus();
    }

    function fromHash() {
      if (!root.isConnected) {
        window.removeEventListener("hashchange", fromHash); // the page was replaced
        return;
      }
      const item = byCode.get(decodeURIComponent(location.hash.slice(1)));
      if (!item) return;
      if (query && filter) {
        filter.value = "";
        query = "";
      }
      openAncestors(item);
      render();
      select(item, true);
      item.li.scrollIntoView({ block: "center" });
    }

    tree.addEventListener("click", (e) => {
      const li = e.target.closest("li[role=treeitem]");
      const item = li && items.find((it) => it.li === li);
      if (!item) return;
      if (e.target.closest(".xm-toggle") && item.sub) {
        if (open.has(item)) open.delete(item);
        else open.add(item);
        render();
        select(item, true);
      } else {
        select(item, false); // keep the code in the hash, so Back returns to it
      }
    });

    tree.addEventListener("focusin", (e) => {
      const li = e.target.closest("li[role=treeitem]");
      const item = li && items.find((it) => it.li === li);
      if (item) select(item, false);
    });

    // ── keyboard ────────────────────────────────────────────────────────────
    tree.addEventListener("keydown", (e) => {
      if (e.altKey || e.ctrlKey || e.metaKey) return;
      const li = e.target.closest("li[role=treeitem]");
      const item = li && items.find((it) => it.li === li);
      if (!item) return;
      const shown = visible();
      const i = shown.indexOf(item);
      let next = null;
      switch (e.key) {
        case "ArrowDown":
          next = shown[i + 1];
          break;
        case "ArrowUp":
          next = shown[i - 1];
          break;
        case "Home":
          next = shown[0];
          break;
        case "End":
          next = shown[shown.length - 1];
          break;
        case "ArrowRight":
          if (item.sub && !open.has(item)) {
            open.add(item);
            render();
          } else if (item.sub) {
            next = item.kids.find(isShown);
          }
          break;
        case "ArrowLeft":
          if (item.sub && open.has(item)) {
            open.delete(item);
            render();
          } else {
            next = item.parent;
          }
          break;
        case "Enter":
          if (item.link) item.link.click();
          break;
        default:
          return;
      }
      e.preventDefault();
      if (next) select(next, true);
    });

    window.addEventListener("hashchange", fromHash);

    openToDepth();
    render();
    if (byCode.has(decodeURIComponent(location.hash.slice(1)))) fromHash();
  }

  function init() {
    const root = document.getElementById("explorer-map");
    if (root) initMap(root);
  }

  // Material for MkDocs exposes document$ (an RxJS subject) that fires on every page load,
  // including instant navigation. Fall back to DOMContentLoaded.
  if (window.document$ && typeof window.document$.subscribe === "function") {
    window.document$.subscribe(init);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
