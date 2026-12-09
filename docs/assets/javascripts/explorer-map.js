/* The code map (spec §5): turns the static nested list in #explorer-map into a collapsible
 * ARIA tree with a filter, Expand all / Collapse all, "show to depth N" buttons, keyboard
 * movement and the selected code kept in the URL hash. Without this script the page is still a
 * plain nested list of links.
 *
 * Each item is <li><a data-code="CODE" href="…"><code>CODE</code></a>
 * <span class="xm-label">label</span> <span class="xm-badge">…</span>… [<ul>…</ul>]</li>.
 * The full id is computed (svcv4:<CODE>:4.0), so map-data.json is not fetched.
 */
(function () {
  const OPEN_DEPTH = 2; // shown to depth 2 at first: SVCV4 (depth 0), HOD / PFD, then families
  const HASH_DELAY = 150; // ms; arrow keys rewrite the hash once movement pauses

  /** The code named by the URL hash; a malformed escape falls back to the raw text. */
  function hashCode() {
    const raw = location.hash.slice(1);
    try {
      return decodeURIComponent(raw);
    } catch (e) {
      return raw;
    }
  }

  function initMap(root, signal) {
    const tree = root.querySelector(":scope > ul");
    if (!tree) return;
    root.dataset.xmReady = "1";

    const items = []; // pre-order
    const byCode = new Map();
    const byLi = new Map();

    function walk(ul, depth, parent) {
      for (const li of ul.children) {
        if (li.tagName !== "LI") continue;
        const link = li.querySelector(":scope > a[data-code], :scope > p > a[data-code]");
        const sub = li.querySelector(":scope > ul");
        const code = link ? link.dataset.code : "";
        const label = li.querySelector(":scope > .xm-label, :scope > p > .xm-label");
        const item = {
          li, link, sub, code, depth, parent, kids: [],
          text: code
            ? [code, "svcv4:" + code + ":4.0", label ? label.textContent : ""]
              .join("\n").toLowerCase()
            : "",
        };
        // The row: everything before the nested list, so focus and selection mark this line only.
        const row = document.createElement("span");
        row.className = "xm-row";
        while (li.firstChild && li.firstChild !== sub) row.appendChild(li.firstChild);
        li.insertBefore(row, sub);
        item.row = row;

        li.dataset.code = code;
        li.setAttribute("role", "treeitem");
        li.setAttribute("aria-level", String(depth + 1));
        li.tabIndex = -1;
        if (link) {
          link.tabIndex = -1; // the tree item takes focus; Enter follows the link
          link.id = "xm-" + code;
          const names = [link.id];
          if (label) {
            label.id = "xm-" + code + "-label";
            names.push(label.id);
          }
          li.setAttribute("aria-labelledby", names.join(" ")); // not the whole subtree
        }
        const toggle = document.createElement(sub ? "button" : "span");
        toggle.className = "xm-toggle";
        if (sub) {
          toggle.type = "button";
          toggle.tabIndex = -1;
          sub.setAttribute("role", "group");
        } else {
          toggle.setAttribute("aria-hidden", "true");
        }
        row.insertBefore(toggle, row.firstChild);
        item.toggle = sub ? toggle : null;
        if (parent) parent.kids.push(item);
        items.push(item);
        byLi.set(li, item);
        if (code) byCode.set(code, item);
        if (sub) walk(sub, depth + 1, item);
      }
    }
    walk(tree, 0, null);
    if (!items.length) return;

    tree.classList.add("xm-tree");
    tree.setAttribute("role", "tree");
    tree.setAttribute("aria-label", "SVCv4 codes");

    let open = new Set();
    let depthShown = OPEN_DEPTH; // the depth button the open branches match, or null
    let beforeFilter = null; // {open, depthShown} when the filter was started
    let query = "";
    let active = items[0];
    let hashTimer = 0;
    signal.addEventListener("abort", () => clearTimeout(hashTimer));

    const maxDepth = Math.max(...items.map((it) => it.depth));

    /** Open every branch above `depth`, so codes down to that depth show (SVCV4 is depth 0). */
    function openToDepth(depth) {
      open.clear();
      items.forEach((it) => {
        if (it.sub && it.depth < depth) open.add(it);
      });
      depthShown = depth;
    }

    function openAncestors(item) {
      for (let p = item.parent; p; p = p.parent) open.add(p);
    }

    function matches() {
      return query ? items.filter((it) => it.text.includes(query)) : [];
    }

    function itemOf(target) {
      const li = target.closest("li[role=treeitem]");
      return li ? byLi.get(li) : undefined;
    }

    // ── controls ────────────────────────────────────────────────────────────
    const controls = document.createElement("div");
    controls.className = "xm-controls";
    let depthButtons = "";
    for (let n = 1; n <= maxDepth; n++) {
      depthButtons +=
        ' <button type="button" data-xm-depth="' + n + '" aria-pressed="false"' +
        ' aria-label="Show codes to depth ' + n + '">' + n + "</button>";
    }
    controls.innerHTML =
      '<button type="button" data-xm="expand">Expand all</button> ' +
      '<button type="button" data-xm="collapse">Collapse all</button>' +
      (depthButtons
        ? ' <span class="xm-depth" role="group" aria-labelledby="xm-depth-label">' +
          '<span id="xm-depth-label">Show to depth:</span>' + depthButtons + "</span>"
        : "");
    const status = document.createElement("p");
    status.className = "xm-status";
    status.setAttribute("aria-live", "polite");
    root.insertBefore(status, tree);
    root.insertBefore(controls, status);

    controls.addEventListener("click", (e) => {
      const btn = e.target.closest("button[data-xm], button[data-xm-depth]");
      if (!btn) return;
      if (btn.dataset.xmDepth) {
        openToDepth(parseInt(btn.dataset.xmDepth, 10));
      } else if (btn.dataset.xm === "expand") {
        openToDepth(maxDepth);
      } else {
        open.clear();
        depthShown = null;
      }
      // While filtering, the matches stay in view: their branches stay open.
      matches().forEach(openAncestors);
      render();
    });

    // ── filter ──────────────────────────────────────────────────────────────
    const filter = document.getElementById("map-filter");

    function clearFilter() {
      if (!query) return;
      if (filter) filter.value = "";
      query = "";
      if (beforeFilter) ({ open, depthShown } = beforeFilter);
      beforeFilter = null;
    }

    if (filter) {
      filter.hidden = false;
      filter.addEventListener("input", () => {
        const q = filter.value.trim().toLowerCase();
        if (q && !query) beforeFilter = { open: new Set(open), depthShown };
        if (!q) {
          clearFilter();
        } else {
          query = q;
          open.clear();
          depthShown = null;
          matches().forEach(openAncestors);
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
      // With a filter, an item shows when it matches, or something below or above it does.
      const match = new Set(matches());
      const keep = new Set();
      match.forEach((it) => {
        for (let p = it; p; p = p.parent) keep.add(p);
      });
      const underMatch = (it) => {
        for (let p = it.parent; p; p = p.parent) if (match.has(p)) return true;
        return false;
      };
      items.forEach((it) => {
        const hit = match.has(it);
        it.li.hidden = Boolean(query) && !keep.has(it) && !underMatch(it);
        it.li.classList.toggle("xm-match", hit);
        let marker = it.row.querySelector(":scope > .xm-hit");
        if (hit && !marker) {
          marker = document.createElement("span");
          marker.className = "xm-hit";
          marker.textContent = "match";
          it.row.appendChild(marker);
        } else if (!hit && marker) {
          marker.remove();
        }
        if (it.sub) {
          const isOpen = open.has(it);
          it.sub.hidden = !isOpen;
          it.li.setAttribute("aria-expanded", String(isOpen));
          it.toggle.textContent = isOpen ? "−" : "+";
          it.toggle.setAttribute("aria-label", (isOpen ? "Close " : "Open ") + it.code);
        }
      });
      controls.querySelectorAll("button[data-xm-depth]").forEach((b) => {
        b.setAttribute("aria-pressed", String(Number(b.dataset.xmDepth) === depthShown));
      });
      const count = match.size;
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
    function writeHash(item, delay) {
      clearTimeout(hashTimer);
      const write = () => {
        if (item.code && hashCode() !== item.code) {
          history.replaceState(history.state, "", "#" + encodeURIComponent(item.code));
        }
      };
      if (delay) hashTimer = setTimeout(write, delay);
      else write();
    }

    /** Make `item` the selected item and the tree's tab stop; `focus` moves focus to it. */
    function select(item, focus) {
      active = item;
      items.forEach((it) => {
        it.li.tabIndex = it === item ? 0 : -1;
        if (it === item) it.li.setAttribute("aria-selected", "true");
        else it.li.removeAttribute("aria-selected");
      });
      if (focus && document.activeElement !== item.li) item.li.focus();
    }

    /** Show the code the hash names. Focus moves only when `focus` is set (a hashchange). */
    function showHash(focus) {
      const item = byCode.get(hashCode());
      if (!item) return;
      clearFilter();
      const before = open.size;
      openAncestors(item);
      if (open.size !== before) depthShown = null;
      render();
      select(item, focus);
      item.li.scrollIntoView({ block: "center" });
    }

    tree.addEventListener("click", (e) => {
      const item = itemOf(e.target);
      if (!item) return;
      if (e.target.closest(".xm-toggle") && item.sub) {
        if (open.has(item)) open.delete(item);
        else open.add(item);
        depthShown = null;
        render();
        select(item, true);
      } else {
        select(item, false);
      }
      writeHash(item, 0); // keep the code in the hash, so Back returns to it
    });

    tree.addEventListener("focusin", (e) => {
      const item = itemOf(e.target);
      if (item && item !== active) {
        select(item, false);
        writeHash(item, HASH_DELAY);
      }
    });

    // ── keyboard ────────────────────────────────────────────────────────────
    tree.addEventListener("keydown", (e) => {
      if (e.altKey || e.ctrlKey || e.metaKey) return;
      const item = itemOf(e.target);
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
            depthShown = null;
            render();
          } else if (item.sub) {
            next = item.kids.find(isShown);
          }
          break;
        case "ArrowLeft":
          if (item.sub && open.has(item)) {
            open.delete(item);
            depthShown = null;
            render();
          } else {
            next = item.parent;
          }
          break;
        case "Enter":
          writeHash(item, 0);
          if (item.link) item.link.click();
          break;
        default:
          return;
      }
      e.preventDefault();
      if (next) {
        select(next, true);
        writeHash(next, HASH_DELAY);
      }
    });

    window.addEventListener("hashchange", () => showHash(true), { signal });

    openToDepth(OPEN_DEPTH);
    render();
    if (byCode.has(hashCode())) showHash(false); // on load: open, select, scroll; keep focus
  }

  let current = null; // {root, controller} for the map on the page now

  function init() {
    const root = document.getElementById("explorer-map");
    if (current && current.root !== root) {
      current.controller.abort(); // a new page: drop the old map's window listeners and timers
      current = null;
    }
    if (!root || root.dataset.xmReady) return; // document$ can fire again for the same page
    const controller = new AbortController();
    current = { root, controller };
    initMap(root, controller.signal);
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
