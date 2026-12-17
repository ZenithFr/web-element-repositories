(function () {
  "use strict";

  const PRICING_META = {
    "Fully free": { label: "Fully free", cls: "free" },
    "Mostly free with few paid": { label: "Mostly free", cls: "mostly" },
    "Paid with free": { label: "Freemium", cls: "freemium" },
    "Fully paid or mostly paid": { label: "Paid", cls: "paid" }
  };

  const CATEGORY_PATHS = {
    components: '<rect x="2.5" y="2.5" width="4.5" height="4.5" rx="0.8"/><rect x="9" y="2.5" width="4.5" height="4.5" rx="0.8"/><rect x="2.5" y="9" width="4.5" height="4.5" rx="0.8"/><rect x="9" y="9" width="4.5" height="4.5" rx="0.8"/>',
    gallery: '<rect x="2" y="3" width="12" height="10" rx="1.2"/><circle cx="5.8" cy="6.6" r="1.1"/><path d="m3.5 11.5 3.3-3.2 2.4 2.2 1.8-1.6 2 2.6"/>',
    buttons: '<rect x="2" y="5" width="12" height="6" rx="3"/><path d="M5.5 8h5"/>',
    icons: '<path d="M8 2 10 5.8l4 .6-2.9 2.8.7 4-3.8-2-3.8 2 .7-4L2 6.4l4-.6L8 2Z"/>',
    colors: '<circle cx="8" cy="8" r="5.5"/><circle cx="6.2" cy="6.5" r="1"/><circle cx="9.8" cy="6.5" r="1"/><circle cx="8" cy="9.8" r="1"/>',
    spinners: '<path d="M8 2.2a5.8 5.8 0 1 1-4.1 1.7"/><path d="M8 2.2v2.4"/>',
    tailwind: '<path d="M3 6.5c1-2 2.4-2.8 4.2-2.2 1.2.4 1.8 1.5 2.8 2 1.2.5 2.2 0 3-1.3-.9 2-2.3 2.8-4.1 2.2-1.2-.4-1.8-1.5-2.8-2-1.2-.5-2.3 0-3.1 1.3Zm0 4.2c1-2 2.4-2.8 4.2-2.2 1.2.4 1.8 1.5 2.8 2 1.2.5 2.2 0 3-1.3-.9 2-2.3 2.8-4.1 2.2-1.2-.4-1.8-1.5-2.8-2-1.2-.5-2.3 0-3.1 1.3Z"/>',
    snippets: '<path d="M5.5 4.5 2.2 8l3.3 3.5M10.5 4.5 13.8 8l-3.3 3.5M8.8 3.5 7.2 12.5"/>',
    layout: '<rect x="2.2" y="2.5" width="11.6" height="11" rx="1"/><path d="M2.2 6.2h11.6M6.5 6.2v7.3"/>',
    forms: '<rect x="2.2" y="3.2" width="11.6" height="3.6" rx="0.9"/><rect x="2.2" y="9.2" width="11.6" height="3.6" rx="0.9"/><path d="M4.5 5h3M4.5 11h5"/>',
    typography: '<path d="M3.2 4h9.6M8 4v8.5M5.5 12.5h5"/>',
    a11y: '<circle cx="8" cy="3.5" r="1.2"/><path d="M3 6.5h10M8 6.5v3.5l-2.2 3.5M8 10l2.2 3.5"/>',
    templates: '<rect x="2.2" y="2.5" width="11.6" height="11" rx="1"/><path d="M2.2 5.8h11.6M6 5.8v7.7M6 9.5h7.8"/>',
    generators: '<path d="M8 2v2.4M8 11.6V14M2 8h2.4M11.6 8H14M3.8 3.8l1.7 1.7M10.5 10.5l1.7 1.7M12.2 3.8l-1.7 1.7M5.5 10.5l-1.7 1.7"/>',
    media: '<rect x="2" y="3" width="12" height="10" rx="1.2"/><path d="M5 10.5 7.2 8l2 2 1.8-2.2 2 2.7"/>',
    webcomponents: '<path d="M8 2 13 4.8v6.4L8 14 3 11.2V4.8L8 2Z"/><path d="M8 8v6M8 8l5-3.2M8 8 3 4.8"/>',
    animations: '<path d="M3 11.5C5.2 4.5 7.2 4.5 8 8s2.8 3.5 5-3.5"/>',
    charts: '<path d="M2.5 13.5h11M4.5 13.5V9M8 13.5V5.5M11.5 13.5V3.5"/>',
    minimalcss: '<path d="M5.5 2.5v3.2L3 11.2a1.6 1.6 0 0 0 1.4 2.3h7.2a1.6 1.6 0 0 0 1.4-2.3l-2.5-5.5V2.5M4.5 2.5h7"/>',
    aggregators: '<rect x="2.5" y="2.8" width="11" height="3" rx="0.7"/><rect x="2.5" y="6.8" width="11" height="3" rx="0.7"/><rect x="2.5" y="10.8" width="11" height="2.6" rx="0.7"/>',
    webgl3d: '<path d="M8 1.8 13.5 5v6L8 14.2 2.5 11V5L8 1.8Z"/><path d="M8 8v6.2M8 8l5.5-3M8 8 2.5 5"/>',
    "agentic-ui": '<rect x="2.5" y="3.5" width="11" height="8.5" rx="2"/><path d="M8 1.8v1.7M5.5 7.5h.01M10.5 7.5h.01M5.5 10h5"/>'
  };

  const state = {
    catalog: null,
    query: "",
    pricing: "all",
    featuredOnly: false,
    activeCategory: "all",
    drawerOpen: false
  };

  const els = {
    auditStampText: document.getElementById("audit-stamp-text"),
    themeToggle: document.getElementById("theme-toggle"),
    themeColorMeta: document.getElementById("theme-color-meta"),
    searchInput: document.getElementById("search-input"),
    searchClear: document.getElementById("search-clear"),
    filterPills: Array.from(document.querySelectorAll(".filter-pill[data-pricing]")),
    featuredToggle: document.getElementById("featured-toggle"),
    countAll: document.getElementById("count-all"),
    countFree: document.getElementById("count-free"),
    countMostly: document.getElementById("count-mostly"),
    countFreemium: document.getElementById("count-freemium"),
    countPaid: document.getElementById("count-paid"),
    countFeatured: document.getElementById("count-featured"),
    resultSummary: document.getElementById("result-summary"),
    summaryBand: document.getElementById("summary-band"),
    foldoutToggle: document.getElementById("foldout-toggle"),
    foldoutHint: document.getElementById("foldout-hint"),
    quickJumpDrawer: document.getElementById("quick-jump-drawer"),
    quickJumpGrid: document.getElementById("quick-jump-grid"),
    segFree: document.getElementById("seg-free"),
    segMostly: document.getElementById("seg-mostly"),
    segFreemium: document.getElementById("seg-freemium"),
    segPaid: document.getElementById("seg-paid"),
    mobileRail: document.getElementById("mobile-rail"),
    schematicRail: document.getElementById("schematic-rail"),
    railPin: document.getElementById("rail-pin-indicator"),
    activeFilterBar: document.getElementById("active-filter-bar"),
    activeFilterLabel: document.getElementById("active-filter-label"),
    resetFiltersBtn: document.getElementById("reset-filters-btn"),
    catalogLedger: document.getElementById("catalog-ledger"),
    ledgerContent: document.getElementById("ledger-content"),
    emptyState: document.getElementById("empty-state"),
    emptyResetBtn: document.getElementById("empty-reset-btn"),
    railTotalCount: document.getElementById("rail-total-count"),
    starModal: document.getElementById("star-modal"),
    starModalBadge: document.getElementById("star-modal-badge"),
    starModalCta: document.getElementById("star-modal-cta"),
    starModalAlready: document.getElementById("star-modal-already"),
    starModalClose: document.getElementById("star-modal-close")
  };

  function makeSvg(pathsMarkup, size, cls) {
    const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    svg.setAttribute("viewBox", "0 0 16 16");
    svg.setAttribute("width", String(size));
    svg.setAttribute("height", String(size));
    svg.setAttribute("fill", "none");
    svg.setAttribute("stroke", "currentColor");
    svg.setAttribute("stroke-width", "1.5");
    svg.setAttribute("stroke-linecap", "round");
    svg.setAttribute("stroke-linejoin", "round");
    svg.setAttribute("aria-hidden", "true");
    if (cls) svg.classList.add(cls);
    svg.innerHTML = pathsMarkup;
    return svg;
  }

  function makeStarSvg() {
    const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    svg.setAttribute("viewBox", "0 0 16 16");
    svg.setAttribute("width", "12");
    svg.setAttribute("height", "12");
    svg.setAttribute("fill", "currentColor");
    svg.setAttribute("aria-hidden", "true");
    svg.innerHTML = '<path d="M8 1.25 10.1 5.5l4.7.68-3.4 3.32.8 4.68L8 11.97l-4.2 2.21.8-4.68-3.4-3.32 4.7-.68L8 1.25Z"/>';
    return svg;
  }

  async function loadCatalog() {
    if (window.location.protocol !== "file:") {
      try {
        const res = await fetch("data/catalog.json", { cache: "no-store" });
        if (res.ok) return await res.json();
      } catch (_) {
        /* fallback to embedded catalog.js */
      }
    }
    if (window.__WER_CATALOG__) return window.__WER_CATALOG__;
    throw new Error("Catalog data could not be loaded.");
  }

  function itemMatches(item, cat) {
    if (state.pricing !== "all" && item.pricing !== state.pricing) return false;
    if (state.featuredOnly && !item.featured) return false;
    if (state.query) {
      const q = state.query;
      const hay = (
        item.name + " " +
        item.host + " " +
        item.description + " " +
        item.partId + " " +
        cat.name + " " +
        cat.shortName
      ).toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  }

  function getSystemTheme() {
    return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }

  function getSavedTheme() {
    try {
      const saved = localStorage.getItem("wer-theme");
      return saved === "dark" || saved === "light" ? saved : null;
    } catch (_) {
      return null;
    }
  }

  function applyTheme(theme, persist) {
    const mode = theme === "dark" ? "dark" : "light";
    document.documentElement.dataset.theme = mode;
    if (els.themeToggle) {
      const isDark = mode === "dark";
      els.themeToggle.setAttribute("aria-pressed", String(isDark));
      els.themeToggle.setAttribute("aria-label", isDark ? "Switch to light mode" : "Switch to dark mode");
      els.themeToggle.setAttribute("title", isDark ? "Switch to light mode" : "Switch to dark mode");
    }
    if (els.themeColorMeta) {
      els.themeColorMeta.setAttribute("content", mode === "dark" ? "#0B111B" : "#F7F8FA");
    }
    if (persist) {
      try {
        localStorage.setItem("wer-theme", mode);
      } catch (_) {}
    }
  }

  function initTheme() {
    const initial = getSavedTheme() || document.documentElement.dataset.theme || getSystemTheme();
    applyTheme(initial, false);
    if (els.themeToggle) {
      els.themeToggle.addEventListener("click", function () {
        const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
        applyTheme(next, true);
      });
    }
    if (window.matchMedia) {
      const mq = window.matchMedia("(prefers-color-scheme: dark)");
      const onChange = function (ev) {
        if (!getSavedTheme()) applyTheme(ev.matches ? "dark" : "light", false);
      };
      if (mq.addEventListener) mq.addEventListener("change", onChange);
      else if (mq.addListener) mq.addListener(onChange);
    }
  }

  function setDrawerOpen(open) {
    state.drawerOpen = open;
    els.foldoutToggle.setAttribute("aria-expanded", String(open));
    els.quickJumpDrawer.classList.toggle("is-open", open);
    els.quickJumpDrawer.setAttribute("aria-hidden", String(!open));
    els.foldoutHint.textContent = open ? "Collapse index" : "Expand index";
  }

  function updateCounts() {
    const allItems = state.catalog.categories.flatMap(function (c) { return c.items; });
    const counts = {
      all: allItems.length,
      free: 0,
      mostly: 0,
      freemium: 0,
      paid: 0,
      featured: 0
    };
    allItems.forEach(function (it) {
      if (it.featured) counts.featured += 1;
      if (it.pricing === "Fully free") counts.free += 1;
      else if (it.pricing === "Mostly free with few paid") counts.mostly += 1;
      else if (it.pricing === "Paid with free") counts.freemium += 1;
      else counts.paid += 1;
    });
    els.countAll.textContent = String(counts.all);
    els.countFree.textContent = String(counts.free);
    els.countMostly.textContent = String(counts.mostly);
    els.countFreemium.textContent = String(counts.freemium);
    els.countPaid.textContent = String(counts.paid);
    els.countFeatured.textContent = String(counts.featured);
    els.auditStampText.textContent =
      state.catalog.meta.revision + " · " + counts.all + " SITES · " + state.catalog.categories.length + " CRAFTS";
    if (els.railTotalCount) els.railTotalCount.textContent = state.catalog.categories.length + " CH";
    if (els.searchInput) els.searchInput.placeholder = "Search " + counts.all + " sites, hosts, or crafts...";
  }

  function updateTelemetry(visibleItems) {
    const total = visibleItems.length;
    els.summaryBand.hidden = total === 0;
    const t = { free: 0, mostly: 0, freemium: 0, paid: 0 };
    visibleItems.forEach(function (it) {
      if (it.pricing === "Fully free") t.free += 1;
      else if (it.pricing === "Mostly free with few paid") t.mostly += 1;
      else if (it.pricing === "Paid with free") t.freemium += 1;
      else t.paid += 1;
    });

    const pct = function (n) { return total > 0 ? ((n / total) * 100).toFixed(2) + "%" : "0%"; };
    els.segFree.style.width = pct(t.free);
    els.segMostly.style.width = pct(t.mostly);
    els.segFreemium.style.width = pct(t.freemium);
    els.segPaid.style.width = pct(t.paid);
  }

  function positionRailPin() {
    const activeBtn = els.schematicRail.querySelector(".rail-btn.is-active");
    if (!activeBtn) {
      els.railPin.style.opacity = "0";
      return;
    }
    const y = activeBtn.offsetTop - els.schematicRail.scrollTop + (activeBtn.offsetHeight / 2) - 6;
    if (y < 0 || y > els.schematicRail.clientHeight) {
      els.railPin.style.opacity = "0";
      return;
    }
    els.railPin.style.opacity = "1";
    els.railPin.style.transform = "translateY(" + Math.round(y) + "px)";
  }

  function updateScrollSpy() {
    if (state.activeCategory !== "all") return;
    const sections = Array.from(els.ledgerContent.querySelectorAll(".spec-section"));
    if (sections.length === 0) return;
    let currentSlug = sections[0].id;
    const threshold = 165;
    for (let i = 0; i < sections.length; i++) {
      if (sections[i].getBoundingClientRect().top <= threshold) {
        currentSlug = sections[i].id;
      } else {
        break;
      }
    }
    els.schematicRail.querySelectorAll(".rail-btn").forEach(function (btn) {
      btn.classList.toggle("is-in-view", btn.dataset.slug === currentSlug);
    });
  }

  function selectCategory(slug, syncHash) {
    state.activeCategory = slug;
    if (state.drawerOpen) setDrawerOpen(false);
    if (syncHash) {
      const nextHash = slug === "all" ? "" : "#" + slug;
      if (window.location.hash !== nextHash) {
        history.replaceState(null, "", nextHash || window.location.pathname + window.location.search);
      }
    }
    render();
    if (slug !== "all" && els.catalogLedger) {
      els.catalogLedger.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }

  function buildQuickJump(catCounts) {
    els.quickJumpGrid.innerHTML = "";
    const allChip = document.createElement("button");
    allChip.type = "button";
    allChip.className = "quick-jump-chip" + (state.activeCategory === "all" ? " is-active" : "");
    allChip.addEventListener("click", function () { selectCategory("all", true); });
    const leftAll = document.createElement("span");
    leftAll.className = "quick-jump-chip__left";
    const codeAll = document.createElement("span");
    codeAll.className = "quick-jump-chip__code";
    codeAll.textContent = "00";
    const nameAll = document.createElement("span");
    nameAll.className = "quick-jump-chip__name";
    nameAll.textContent = "All Disciplines";
    leftAll.append(codeAll, nameAll);
    const cntAll = document.createElement("span");
    cntAll.className = "quick-jump-chip__count";
    cntAll.textContent = String(catCounts.totalMatched);
    allChip.append(leftAll, cntAll);
    els.quickJumpGrid.appendChild(allChip);

    state.catalog.categories.forEach(function (cat) {
      const matchedCount = catCounts.bySlug[cat.slug] || 0;
      const chip = document.createElement("button");
      chip.type = "button";
      chip.className = "quick-jump-chip" + (state.activeCategory === cat.slug ? " is-active" : "");
      chip.addEventListener("click", function () {
        selectCategory(state.activeCategory === cat.slug ? "all" : cat.slug, true);
      });
      const left = document.createElement("span");
      left.className = "quick-jump-chip__left";
      const code = document.createElement("span");
      code.className = "quick-jump-chip__code";
      code.textContent = cat.code;
      const name = document.createElement("span");
      name.className = "quick-jump-chip__name";
      name.textContent = cat.shortName;
      left.append(code, name);
      const cnt = document.createElement("span");
      cnt.className = "quick-jump-chip__count";
      cnt.textContent = String(matchedCount);
      chip.append(left, cnt);
      els.quickJumpGrid.appendChild(chip);
    });
  }

  function buildRails(catCounts) {
    els.schematicRail.innerHTML = "";
    els.mobileRail.innerHTML = "";

    const createRailItem = function (code, label, slug, count) {
      const li = document.createElement("li");
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "rail-btn";
      btn.dataset.slug = slug;
      if (state.activeCategory === slug) btn.classList.add("is-active");
      if (count === 0 && slug !== "all") btn.classList.add("is-dimmed");
      btn.addEventListener("click", function () {
        const target = slug === "all" || state.activeCategory === slug ? "all" : slug;
        selectCategory(target, true);
      });

      const left = document.createElement("span");
      left.className = "rail-btn__label";
      const cSpan = document.createElement("span");
      cSpan.className = "rail-btn__code";
      cSpan.textContent = code;
      const nSpan = document.createElement("span");
      nSpan.className = "rail-btn__name";
      nSpan.textContent = label;
      left.append(cSpan, nSpan);

      const cntSpan = document.createElement("span");
      cntSpan.className = "rail-btn__count";
      cntSpan.textContent = String(count);

      btn.append(left, cntSpan);
      li.appendChild(btn);
      els.schematicRail.appendChild(li);

      const mChip = document.createElement("button");
      mChip.type = "button";
      mChip.className = "mobile-rail-chip" + (state.activeCategory === slug ? " is-active" : "");
      mChip.addEventListener("click", function () {
        const target = slug === "all" || state.activeCategory === slug ? "all" : slug;
        selectCategory(target, true);
      });
      const mCode = document.createElement("span");
      mCode.className = "mobile-rail-chip__code";
      mCode.textContent = code;
      mChip.append(mCode, document.createTextNode(label + " (" + count + ")"));
      els.mobileRail.appendChild(mChip);
    };

    createRailItem("00", "All Disciplines", "all", catCounts.totalMatched);
    state.catalog.categories.forEach(function (cat) {
      createRailItem(cat.code, cat.shortName, cat.slug, catCounts.bySlug[cat.slug] || 0);
    });

    requestAnimationFrame(function () {
      positionRailPin();
      updateScrollSpy();
    });
  }

  function copyUrl(url, btn) {
    const markCopied = function () {
      btn.classList.add("is-copied");
      btn.setAttribute("aria-label", "Copied URL");
      btn.innerHTML = "";
      btn.appendChild(makeSvg('<path d="M3 8.5 6.3 11.8 13 4.8"/>', 13));
      const label = document.createElement("span");
      label.textContent = "OK";
      btn.appendChild(label);
      window.setTimeout(function () {
        btn.classList.remove("is-copied");
        btn.setAttribute("aria-label", "Copy URL");
        btn.innerHTML = "";
        btn.appendChild(makeSvg('<rect x="5" y="5" width="8.5" height="8.5" rx="1"/><path d="M3 10.5V3a1 1 0 0 1 1-1h7.5"/>', 13));
      }, 1400);
    };

    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(url).then(markCopied).catch(function () {
        fallbackCopy(url, markCopied);
      });
    } else {
      fallbackCopy(url, markCopied);
    }
  }

  function fallbackCopy(text, onDone) {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.left = "-9999px";
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand("copy");
      onDone();
    } catch (_) {
      /* ignore */
    }
    document.body.removeChild(ta);
  }

  function buildSection(cat, items) {
    const section = document.createElement("section");
    section.className = "spec-section";
    section.id = cat.slug;
    section.setAttribute("aria-labelledby", "heading-" + cat.slug);

    const header = document.createElement("div");
    header.className = "spec-section-header";

    const headerLeft = document.createElement("div");
    const titleRow = document.createElement("div");
    titleRow.className = "spec-section-title-row";

    const codeBadge = document.createElement("span");
    codeBadge.className = "spec-code-badge";
    codeBadge.textContent = cat.code;

    const iconWrap = document.createElement("span");
    iconWrap.className = "spec-cat-icon";
    iconWrap.appendChild(makeSvg(CATEGORY_PATHS[cat.slug] || CATEGORY_PATHS.components, 18));

    const h2 = document.createElement("h2");
    h2.className = "spec-section-title";
    h2.id = "heading-" + cat.slug;
    h2.textContent = cat.name;

    titleRow.append(codeBadge, iconWrap, h2);

    const summary = document.createElement("p");
    summary.className = "spec-section-summary";
    summary.textContent = cat.summary;

    headerLeft.append(titleRow, summary);

    const meta = document.createElement("span");
    meta.className = "spec-section-meta";
    meta.textContent = items.length + " VERIFIED";

    header.append(headerLeft, meta);
    section.appendChild(header);

    const colHead = document.createElement("div");
    colHead.className = "spec-table-head";
    colHead.setAttribute("aria-hidden", "true");
    ["PART ID", "REPOSITORY", "SPECIFICATION", "PRICING", "ACTION"].forEach(function (label, idx) {
      const span = document.createElement("span");
      span.textContent = label;
      if (idx === 4) span.style.textAlign = "right";
      colHead.appendChild(span);
    });
    section.appendChild(colHead);

    const list = document.createElement("ul");
    list.className = "spec-rows";

    items.forEach(function (item) {
      const li = document.createElement("li");
      li.className = "spec-row" + (item.featured ? " is-featured" : "");

      const partCell = document.createElement("div");
      partCell.className = "cell-part";
      const partTxt = document.createElement("span");
      partTxt.textContent = "PART " + item.partId;
      partCell.appendChild(partTxt);
      if (item.featured) {
        const star = document.createElement("span");
        star.className = "featured-star";
        star.title = "Top-5 pick in category";
        star.appendChild(makeStarSvg());
        partCell.appendChild(star);
      }

      const repoCell = document.createElement("div");
      repoCell.className = "cell-repo";
      const link = document.createElement("a");
      link.className = "repo-name-link";
      link.href = item.url;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      link.textContent = item.name;

      const host = document.createElement("span");
      host.className = "repo-host";
      host.textContent = item.host;
      repoCell.append(link, host);

      const desc = document.createElement("p");
      desc.className = "cell-desc";
      desc.textContent = item.description;

      const pricingCell = document.createElement("div");
      pricingCell.className = "cell-pricing";
      const pm = PRICING_META[item.pricing] || { label: item.pricing, cls: "mostly" };
      const badge = document.createElement("span");
      badge.className = "pricing-badge pricing-badge--" + pm.cls;
      const dot = document.createElement("span");
      dot.className = "tier-dot tier-dot--" + pm.cls;
      dot.setAttribute("aria-hidden", "true");
      badge.append(dot, document.createTextNode(pm.label));
      pricingCell.appendChild(badge);

      const actions = document.createElement("div");
      actions.className = "cell-actions";

      const copyBtn = document.createElement("button");
      copyBtn.type = "button";
      copyBtn.className = "action-btn";
      copyBtn.setAttribute("aria-label", "Copy URL for " + item.name);
      copyBtn.title = "Copy URL";
      copyBtn.appendChild(makeSvg('<rect x="5" y="5" width="8.5" height="8.5" rx="1"/><path d="M3 10.5V3a1 1 0 0 1 1-1h7.5"/>', 13));
      copyBtn.addEventListener("click", function () {
        copyUrl(item.url, copyBtn);
      });

      const visitLink = document.createElement("a");
      visitLink.className = "action-btn";
      visitLink.href = item.url;
      visitLink.target = "_blank";
      visitLink.rel = "noopener noreferrer";
      visitLink.setAttribute("aria-label", "Open " + item.name + " in new tab");
      visitLink.title = "Open site";
      visitLink.appendChild(makeSvg('<path d="M5.5 3.5h7v7M12.5 3.5l-8.5 8.5"/>', 13));

      if (item.readmePath && state.catalog && state.catalog.meta && state.catalog.meta.repository) {
        const readmeLink = document.createElement("a");
        readmeLink.className = "action-btn";
        readmeLink.href = state.catalog.meta.repository + "/blob/main/" + item.readmePath;
        readmeLink.target = "_blank";
        readmeLink.rel = "noopener noreferrer";
        readmeLink.setAttribute("aria-label", "Agent README for " + item.name);
        readmeLink.title = "Agent README";
        readmeLink.appendChild(makeSvg('<path d="M4 2.5h5.5L13 6v7.5a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1v-10a1 1 0 0 1 1-1Z"/><path d="M9.5 2.5V6H13M5.5 9h5M5.5 11.5h3.5"/>', 13));
        actions.append(readmeLink, copyBtn, visitLink);
      } else {
        actions.append(copyBtn, visitLink);
      }

      li.append(partCell, repoCell, desc, pricingCell, actions);
      list.appendChild(li);
    });

    section.appendChild(list);
    return section;
  }

  function render() {
    if (!state.catalog) return;

    const totalAll = state.catalog.categories.reduce(function (acc, c) { return acc + c.items.length; }, 0);
    const catCounts = { totalMatched: 0, bySlug: {} };
    const filteredCategories = [];

    state.catalog.categories.forEach(function (cat) {
      const matched = cat.items.filter(function (it) { return itemMatches(it, cat); });
      catCounts.bySlug[cat.slug] = matched.length;
      catCounts.totalMatched += matched.length;
      if (state.activeCategory === "all" || state.activeCategory === cat.slug) {
        if (matched.length > 0) {
          filteredCategories.push({ cat: cat, items: matched });
        }
      }
    });

    const visibleItems = filteredCategories.flatMap(function (g) { return g.items; });
    els.resultSummary.textContent = "Showing " + visibleItems.length + " of " + totalAll + " repositories";

    const hasNarrowing = state.activeCategory !== "all" || state.pricing !== "all" || state.featuredOnly || state.query !== "";
    if (visibleItems.length === 0) {
      els.activeFilterBar.hidden = true;
    } else if (state.activeCategory !== "all") {
      const activeCat = state.catalog.categories.find(function (c) { return c.slug === state.activeCategory; });
      els.activeFilterBar.hidden = false;
      els.activeFilterLabel.textContent = "Focused on Channel " + (activeCat ? activeCat.code + " — " + activeCat.name : state.activeCategory);
      els.resetFiltersBtn.textContent = "Show all " + state.catalog.categories.length + " disciplines";
    } else if (hasNarrowing) {
      els.activeFilterBar.hidden = false;
      els.activeFilterLabel.textContent = "Filtered ledger (" + visibleItems.length + " matching entries)";
      els.resetFiltersBtn.textContent = "Reset filters";
    } else {
      els.activeFilterBar.hidden = true;
    }

    updateTelemetry(visibleItems);
    buildQuickJump(catCounts);
    buildRails(catCounts);

    els.ledgerContent.innerHTML = "";
    if (filteredCategories.length === 0) {
      els.emptyState.hidden = false;
    } else {
      els.emptyState.hidden = true;
      const frag = document.createDocumentFragment();
      filteredCategories.forEach(function (entry) {
        frag.appendChild(buildSection(entry.cat, entry.items));
      });
      els.ledgerContent.appendChild(frag);
    }
  }

  function resetAllFilters() {
    state.query = "";
    state.pricing = "all";
    state.featuredOnly = false;
    state.activeCategory = "all";
    els.searchInput.value = "";
    els.searchClear.hidden = true;
    els.filterPills.forEach(function (b) {
      const active = b.dataset.pricing === "all";
      b.classList.toggle("is-active", active);
      b.setAttribute("aria-pressed", String(active));
    });
    els.featuredToggle.classList.remove("is-active");
    els.featuredToggle.setAttribute("aria-pressed", "false");
    history.replaceState(null, "", window.location.pathname + window.location.search);
    render();
    window.scrollTo({ top: 0, behavior: "auto" });
  }

  function bindEvents() {
    els.searchInput.addEventListener("input", function () {
      state.query = els.searchInput.value.trim().toLowerCase();
      els.searchClear.hidden = state.query.length === 0;
      render();
    });

    els.searchClear.addEventListener("click", function () {
      state.query = "";
      els.searchInput.value = "";
      els.searchClear.hidden = true;
      els.searchInput.focus();
      render();
    });

    els.filterPills.forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.pricing = btn.dataset.pricing;
        els.filterPills.forEach(function (b) {
          const on = b === btn;
          b.classList.toggle("is-active", on);
          b.setAttribute("aria-pressed", String(on));
        });
        render();
      });
    });

    els.featuredToggle.addEventListener("click", function () {
      state.featuredOnly = !state.featuredOnly;
      els.featuredToggle.classList.toggle("is-active", state.featuredOnly);
      els.featuredToggle.setAttribute("aria-pressed", String(state.featuredOnly));
      render();
    });

    els.foldoutToggle.addEventListener("click", function () {
      setDrawerOpen(!state.drawerOpen);
    });

    els.resetFiltersBtn.addEventListener("click", resetAllFilters);
    els.emptyResetBtn.addEventListener("click", resetAllFilters);

    els.schematicRail.addEventListener("scroll", positionRailPin);
    window.addEventListener("scroll", updateScrollSpy, { passive: true });
    window.addEventListener("resize", function () {
      requestAnimationFrame(positionRailPin);
    });

    document.addEventListener("keydown", function (ev) {
      const tag = document.activeElement ? document.activeElement.tagName : "";
      if (ev.key === "/" && tag !== "INPUT" && tag !== "TEXTAREA") {
        ev.preventDefault();
        els.searchInput.focus();
      } else if (ev.key === "Escape") {
        if (els.starModal && !els.starModal.hidden) {
          closeStarModal();
          return;
        }
        if (document.activeElement === els.searchInput && state.query) {
          state.query = "";
          els.searchInput.value = "";
          els.searchClear.hidden = true;
          render();
        } else if (state.drawerOpen) {
          setDrawerOpen(false);
        }
      }
    });
  }

  function isPrime(n) {
    if (n < 2) return false;
    if (n === 2) return true;
    if (n % 2 === 0) return false;
    for (let i = 3; i * i <= n; i += 2) {
      if (n % i === 0) return false;
    }
    return true;
  }

  function shouldShowStarPopup(visitCount) {
    // Show on 1st visit, 3rd visit, 5th visit, 7th, 11th, 13th, ... (1 and all odd prime visits)
    return visitCount === 1 || (visitCount > 2 && isPrime(visitCount));
  }

  function openStarModal(visitCount) {
    if (!els.starModal) return;
    if (els.starModalBadge) {
      els.starModalBadge.textContent = "VISIT #" + visitCount + " · PRIME PROMPT";
    }
    els.starModal.hidden = false;
    requestAnimationFrame(function () {
      els.starModal.classList.add("is-visible");
      if (els.starModalCta) els.starModalCta.focus();
    });
  }

  function closeStarModal() {
    if (!els.starModal || els.starModal.hidden) return;
    els.starModal.classList.remove("is-visible");
    window.setTimeout(function () {
      if (els.starModal) els.starModal.hidden = true;
    }, 220);
  }

  function markRepoStarred() {
    try {
      localStorage.setItem("wer-repo-starred", "1");
    } catch (_) {}
    closeStarModal();
  }

  function initStarPrompt() {
    if (!els.starModal) return;

    els.starModal.querySelectorAll("[data-star-dismiss]").forEach(function (node) {
      node.addEventListener("click", closeStarModal);
    });
    if (els.starModalCta) {
      els.starModalCta.addEventListener("click", markRepoStarred);
    }
    if (els.starModalAlready) {
      els.starModalAlready.addEventListener("click", markRepoStarred);
    }

    let visitCount = 1;
    let alreadyStarred = false;
    try {
      alreadyStarred = localStorage.getItem("wer-repo-starred") === "1";
      const prev = parseInt(localStorage.getItem("wer-visit-count") || "0", 10);
      visitCount = (Number.isFinite(prev) && prev > 0 ? prev : 0) + 1;
      localStorage.setItem("wer-visit-count", String(visitCount));
    } catch (_) {
      visitCount = 1;
    }

    if (!alreadyStarred && shouldShowStarPopup(visitCount)) {
      window.setTimeout(function () {
        openStarModal(visitCount);
      }, 1200);
    }
  }

  async function init() {
    initTheme();
    state.catalog = await loadCatalog();
    const hash = window.location.hash.replace(/^#/, "").trim();
    if (hash && state.catalog.categories.some(function (c) { return c.slug === hash; })) {
      state.activeCategory = hash;
    }
    updateCounts();
    bindEvents();
    render();
    initStarPrompt();
  }

  init().catch(function (err) {
    els.emptyState.hidden = false;
    const h2 = els.emptyState.querySelector("h2");
    const p = els.emptyState.querySelector("p");
    if (h2) h2.textContent = "Failed to load catalog";
    if (p) p.textContent = err.message;
  });
})();
