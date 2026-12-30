#!/usr/bin/env python3
"""Synchronize README.md, data/catalog.js, llms.txt, and per-site agentic READMEs from data/catalog.json."""
import json
import re
import shutil
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "data" / "catalog.json"
README_PATH = ROOT / "README.md"
SITES_DIR = ROOT / "sites"
INDEX_HTML_PATH = ROOT / "index.html"
LLMS_TXT_PATH = ROOT / "llms.txt"

CATEGORY_AGENT_GUIDANCE = {
    "components": "building full pages, dashboards, or interactive product UIs with ready-made components",
    "gallery": "finding visual design references, layout patterns, micro-interactions, and UI inspiration",
    "buttons": "sourcing styled, animated, or copy-paste CSS/HTML button components",
    "icons": "adding consistent SVG, vector, or animated icon sets to a web interface",
    "colors": "generating accessible color palettes, gradients, contrast checks, and theme tokens",
    "spinners": "adding lightweight CSS loading indicators, skeleton states, and micro-animations",
    "tailwind": "copying Tailwind CSS utility-styled components, blocks, and page sections",
    "snippets": "grabbing standalone HTML/CSS/JS code snippets, tricks, and small UI patterns",
    "layout": "constructing CSS Grid, Flexbox, clip-path, wave, and responsive layout structures",
    "forms": "implementing accessible form inputs, date pickers, selects, sliders, and validation UI",
    "typography": "selecting web fonts, font pairings, fluid type scales, and typographic tooling",
    "a11y": "auditing WCAG compliance, keyboard navigation, ARIA patterns, and color contrast",
    "templates": "starting from complete landing page templates, UI kits, or dashboard layouts",
    "generators": "generating custom CSS/SVG effects like shadows, blobs, glassmorphism, or backgrounds",
    "media": "building image galleries, lightboxes, carousels, media players, and placeholders",
    "webcomponents": "using framework-agnostic Custom Elements / Web Components across any stack",
    "animations": "adding motion libraries, scroll choreography, spring physics, or interactive transitions",
    "charts": "visualizing datasets with interactive charts, graphs, maps, and dashboard widgets",
    "minimalcss": "styling semantic HTML rapidly with classless or ultra-lightweight CSS frameworks",
    "aggregators": "discovering curated directories and multi-category frontend resource collections",
    "webgl3d": "building interactive 3D scenes, Three.js components, GLSL shaders, and WebGL backgrounds",
    "agentic-ui": "building AI chat, reasoning traces, voice agents, generative UIs, or using MCP/llms.txt-ready component registries",
    "ai-web-builders": "building websites with AI site builders, installing agent skills, wiring MCP servers for web/CMS workflows, or using coding agents",
}

TECH_KEYWORD_MAP = [
    ("react", "react"),
    ("next.js", "nextjs"),
    ("nextjs", "nextjs"),
    ("vue", "vue"),
    ("nuxt", "nuxt"),
    ("svelte", "svelte"),
    ("angular", "angular"),
    ("solid", "solidjs"),
    ("tailwind", "tailwind"),
    ("shadcn", "shadcn-ui"),
    ("radix", "radix-ui"),
    ("base ui", "base-ui"),
    ("three.js", "threejs"),
    ("threejs", "threejs"),
    ("webgl", "webgl"),
    ("glsl", "glsl-shaders"),
    ("shader", "shaders"),
    ("3d", "3d"),
    ("svg", "svg"),
    ("css", "css"),
    ("html", "html"),
    ("typescript", "typescript"),
    ("javascript", "javascript"),
    ("mcp", "mcp"),
    ("llms.txt", "llms-txt"),
    ("ai ", "ai-ui"),
    ("agent", "agentic-ai"),
    ("voice", "voice-ai"),
    ("generative ui", "generative-ui"),
    ("wcag", "wcag"),
    ("aria", "aria"),
    ("figma", "figma"),
    ("framer", "framer-motion"),
    ("motion", "motion"),
    ("chart", "data-viz"),
    ("web component", "web-components"),
    ("classless", "classless-css"),
]

PRICING_GUIDANCE = {
    "Fully free": "Free and open to use with no paywall—safe default for open-source, personal, and commercial projects (verify individual license).",
    "Mostly free with few paid": "Core components or features are free; optional paid tiers add pro blocks, themes, or cloud features.",
    "Paid with free": "Freemium model with usable free components/tiers alongside paid Pro plans or premium templates.",
    "Fully paid or mostly paid": "Commercial or mostly paid product; confirm user budget or existing license before recommending as the primary dependency.",
}


def slugify(text: str) -> str:
    """Produce a deterministic, URL- and filesystem-safe ASCII slug."""
    norm = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", norm.lower()).strip("-")
    return slug or "site"


def extract_tags(item: dict, cat: dict) -> list[str]:
    hay = f" {item['name']} {item['description']} {cat['shortName']} ".lower()
    tags = [cat["slug"]]
    for needle, tag in TECH_KEYWORD_MAP:
        if needle in hay and tag not in tags:
            tags.append(tag)
    if item.get("featured") and "top-pick" not in tags:
        tags.append("top-pick")
    return tags


def is_agent_native(item: dict, cat: dict) -> bool:
    if cat["slug"] == "agentic-ui":
        return True
    hay = f"{item['name']} {item['description']}".lower()
    return any(tok in hay for tok in ("mcp", "llms.txt", "shadcn", "registry", "agent", "copyable prompt", "ai "))


def yaml_escape(value: str) -> str:
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def build_site_readme(item: dict, cat: dict, meta: dict, siblings: list[dict], site_slug: str) -> str:
    tags = extract_tags(item, cat)
    agent_native = is_agent_native(item, cat)
    cat_use_case = CATEGORY_AGENT_GUIDANCE.get(cat["slug"], cat["summary"].lower().rstrip("."))
    pricing_note = PRICING_GUIDANCE.get(item["pricing"], f"Pricing tier: {item['pricing']}.")
    tags_yaml = ", ".join(yaml_escape(t) for t in tags)

    use_when_bullets = [
        f"- The user needs a resource for **{cat_use_case}**.",
        f"- Specifically relevant when looking for: {item['description']}",
    ]
    if item.get("featured"):
        use_when_bullets.append(
            f"- **Top-5 curated pick** in `{cat['shortName']}` (rank #{item['rank']}), making it a strong default recommendation."
        )
    if agent_native:
        use_when_bullets.append(
            "- **Agent-friendly workflow:** supports copy-paste code, open registries, `llms.txt`, or MCP-assisted integration for AI coding agents."
        )

    related_lines = []
    for sib in siblings:
        if sib["partId"] == item["partId"]:
            continue
        sib_slug = sib["slug"]
        star = " ⭐" if sib.get("featured") else ""
        related_lines.append(
            f"- [{sib['name']}](../{sib_slug}/README.md){star} — {sib['description']} (`{sib['pricing']}`)"
        )
        if len(related_lines) >= 5:
            break

    lines = [
        "---",
        f"name: {yaml_escape(item['name'])}",
        f"part_id: {yaml_escape(item['partId'])}",
        f"slug: {yaml_escape(site_slug)}",
        f"url: {yaml_escape(item['url'])}",
        f"host: {yaml_escape(item['host'])}",
        f"category: {yaml_escape(cat['name'])}",
        f"category_slug: {yaml_escape(cat['slug'])}",
        f"category_code: {yaml_escape(cat['code'])}",
        f"pricing: {yaml_escape(item['pricing'])}",
        f"featured: {'true' if item.get('featured') else 'false'}",
        f"rank_in_category: {item['rank']}",
        f"agent_friendly: {'true' if agent_native else 'false'}",
        f"tags: [{tags_yaml}]",
        f"last_verified: {yaml_escape(meta['lastUpdated'])}",
        "---",
        "",
        f"# {item['name']}",
        "",
        f"> {item['description']}",
        "",
        "## Quick Facts",
        "",
        f"- **Official URL:** {item['url']}",
        f"- **Host:** `{item['host']}`",
        f"- **Catalog ID:** `PART {item['partId']}`",
        f"- **Category:** {cat['emoji']} {cat['name']} (`{cat['slug']}`)",
        f"- **Pricing Tier:** `{item['pricing']}`",
        f"- **Featured Top Pick:** {'Yes (⭐ Top 5 in category)' if item.get('featured') else 'No'}",
        f"- **Last Verified:** `{meta['lastUpdated']}`",
        "",
        "## What This Website Is Used For",
        "",
        f"**{item['name']}** is a curated frontend resource in the **{cat['name']}** discipline ({cat['summary']}).",
        "",
        f"Primary purpose: {item['description']}",
        "",
        "## When an AI Agent Should Recommend or Use This Site",
        "",
        *use_when_bullets,
        "",
        "## Technical & Pricing Signals",
        "",
        f"- **Pricing guidance:** {pricing_note}",
        f"- **Detected keywords / tags:** {', '.join(f'`{t}`' for t in tags)}",
        f"- **Source catalog:** [`data/catalog.json`](../../../data/catalog.json) · [Main README](../../../README.md#{cat['anchor']})",
        "",
    ]

    if related_lines:
        lines.extend([
            f"## Related Resources in {cat['shortName']}",
            "",
            *related_lines,
            "",
        ])

    return "\n".join(lines)


def build_sites_index(catalog: dict) -> str:
    total_sites = sum(len(c["items"]) for c in catalog["categories"])
    lines = [
        "# Per-Website Agentic README Directory",
        "",
        f"> Machine-readable and LLM-friendly documentation for all **{total_sites} websites** across **{len(catalog['categories'])} categories**.",
        "> Every file includes YAML frontmatter (`name`, `url`, `category`, `pricing`, `featured`, `tags`, `agent_friendly`) plus structured guidance on what the website is used for.",
        "",
        "For a single-file manifest, see [`llms.txt`](../llms.txt) or [`data/catalog.json`](../data/catalog.json).",
        "",
    ]
    for cat in catalog["categories"]:
        lines.append(f"## {cat['code']} — {cat['emoji']} {cat['name']}")
        lines.append("")
        lines.append(f"_{cat['summary']}_")
        lines.append("")
        for item in cat["items"]:
            star = "⭐ " if item.get("featured") else ""
            lines.append(
                f"- `{item['partId']}` {star}[**{item['name']}**]({cat['slug']}/{item['slug']}/README.md) "
                f"([site]({item['url']})) — {item['description']} (`{item['pricing']}`)"
            )
        lines.append("")
    return "\n".join(lines)


def build_llms_txt(catalog: dict) -> str:
    meta = catalog["meta"]
    categories = catalog["categories"]
    total_sites = sum(len(c["items"]) for c in categories)
    lines = [
        f"# {meta['title']}",
        "",
        f"> {meta['tagline']} {meta['subtitle']}",
        "",
        "## Overview for AI Agents & Bots",
        "",
        f"- Interactive catalog: {meta['pagesUrl']}",
        f"- Repository: {meta['repository']}",
        f"- Canonical JSON dataset: {meta['repository']}/blob/main/data/catalog.json",
        f"- Per-website agentic README directory: {meta['repository']}/blob/main/sites/README.md",
        f"- Total verified websites: {total_sites} across {len(categories)} categories (last verified {meta['lastUpdated']})",
        "",
        "Each website in this repository has its own dedicated `README.md` at `sites/<category-slug>/<site-slug>/README.md` with YAML frontmatter and structured use-case guidance.",
        "",
        "## Categories & Per-Website READMEs",
        "",
    ]
    for cat in categories:
        lines.append(f"### {cat['code']}. {cat['name']} (`{cat['slug']}`)")
        lines.append(f"> {cat['summary']}")
        lines.append("")
        for item in cat["items"]:
            rel_path = f"sites/{cat['slug']}/{item['slug']}/README.md"
            star = " [Top Pick]" if item.get("featured") else ""
            lines.append(
                f"- [{item['name']}]({rel_path}){star}: {item['description']} | URL: {item['url']} | Pricing: {item['pricing']}"
            )
        lines.append("")
    return "\n".join(lines)


def build_readme(catalog: dict) -> str:
    meta = catalog["meta"]
    categories = catalog["categories"]
    total_sites = sum(len(c["items"]) for c in categories)
    total_cats = len(categories)

    lines = [
        f"# {meta['title']}",
        "",
        '<p align="center">',
        f'  <img src="https://img.shields.io/badge/Sites-{total_sites}-blue?style=for-the-badge&logo=web&logoColor=white" alt="{total_sites} Sites">',
        f'  <img src="https://img.shields.io/badge/Categories-{total_cats}-green?style=for-the-badge&logo=grid&logoColor=white" alt="{total_cats} Categories">',
        '  <img src="https://img.shields.io/badge/Agentic_READMEs-llms.txt-purple?style=for-the-badge&logo=robot&logoColor=white" alt="Agentic AI Friendly">',
        '  <img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge&logo=opensource&logoColor=white" alt="MIT License">',
        "</p>",
        "",
        f"> **{meta['tagline']}**",
        f"> {meta['subtitle']}",
        ">",
        f"> **Interactive Browser:** [{meta['pagesUrl']}]({meta['pagesUrl']}) (powered by `data/catalog.json`)",
        "> **For AI Agents & Bots:** Read [`llms.txt`](llms.txt), browse [`sites/README.md`](sites/README.md) for per-website agentic READMEs, or parse [`data/catalog.json`](data/catalog.json).",
        "",
        "---",
        "## Table of Contents",
        "",
    ]

    for cat in categories:
        heading = f"{cat['emoji']} {cat['name']}"
        slug = cat["anchor"]
        lines.append(f"- [{heading}](#{slug})")

    lines.extend(["", "---", ""])

    for cat in categories:
        heading = f"{cat['emoji']} {cat['name']}"
        lines.extend([
            f"## {heading}",
            "",
            "| # | Site | Description | Pricing | Agent README |",
            "|---|------|-------------|---------|--------------|",
        ])
        for idx, item in enumerate(cat["items"], 1):
            rank_cell = f"⭐ {idx}" if item.get("featured") else str(idx)
            desc = item["description"].replace("|", "\\|")
            pricing = item["pricing"]
            readme_rel = item["readmePath"]
            lines.append(
                f"| {rank_cell} | [{item['name']}]({item['url']}) | {desc} | {pricing} | [README]({readme_rel}) |"
            )
        lines.extend(["", "---", ""])

    lines.extend([
        "## Contributing",
        "",
        "Know a great site that's missing, or spotted a dead link or rebrand? Edit `data/catalog.json`, run `python3 scripts/sync_catalog.py` (which regenerates `README.md`, `data/catalog.js`, `llms.txt`, and all per-site `sites/*/README.md` files), and open a pull request.",
        "",
        "---",
        "",
        f"*Live-verified catalog synced from `data/catalog.json`. Last updated: {meta['lastUpdated']}*",
        "",
    ])

    return "\n".join(lines)


def attach_slugs_and_validate(catalog: dict) -> None:
    urls = []
    part_ids = []
    for cat in catalog["categories"]:
        assert cat["items"], f"Empty category: {cat['name']}"
        seen_slugs = set()
        for item in cat["items"]:
            assert item["url"].startswith(("http://", "https://")), f"Bad URL: {item}"
            assert " " not in item["url"], f"Whitespace in URL: {item}"
            urls.append(item["url"].rstrip("/").lower())
            part_ids.append(item["partId"])
            base_slug = slugify(item["name"])
            site_slug = base_slug
            suffix = 2
            while site_slug in seen_slugs:
                site_slug = f"{base_slug}-{suffix}"
                suffix += 1
            seen_slugs.add(site_slug)
            item["slug"] = site_slug
            item["readmePath"] = f"sites/{cat['slug']}/{site_slug}/README.md"

    dup_urls = [u for u, c in Counter(urls).items() if c > 1]
    assert not dup_urls, f"Duplicate URLs found: {dup_urls}"
    dup_parts = [p for p, c in Counter(part_ids).items() if c > 1]
    assert not dup_parts, f"Duplicate partIds found: {dup_parts}"


def write_per_site_readmes(catalog: dict) -> int:
    if SITES_DIR.exists():
        shutil.rmtree(SITES_DIR)
    SITES_DIR.mkdir(parents=True, exist_ok=True)

    meta = catalog["meta"]
    written = 0
    for cat in catalog["categories"]:
        cat_dir = SITES_DIR / cat["slug"]
        cat_dir.mkdir(parents=True, exist_ok=True)
        for item in cat["items"]:
            site_dir = cat_dir / item["slug"]
            site_dir.mkdir(parents=True, exist_ok=True)
            content = build_site_readme(item, cat, meta, cat["items"], item["slug"])
            (site_dir / "README.md").write_text(content, encoding="utf-8")
            written += 1

    (SITES_DIR / "README.md").write_text(build_sites_index(catalog), encoding="utf-8")
    return written


def sync_index_html(catalog: dict) -> None:
    meta = catalog["meta"]
    categories = catalog["categories"]
    total_sites = sum(len(c["items"]) for c in categories)
    total_cats = len(categories)
    featured_total = sum(1 for c in categories for it in c["items"] if it.get("featured"))
    last_updated = meta["lastUpdated"]
    revision = meta["revision"]

    html = INDEX_HTML_PATH.read_text(encoding="utf-8")
    replacements = [
        (
            r'(<meta name="description" content="[^"]*?\bof )\d+( websites\b[^"]*?\bacross )\d+( frontend disciplines)',
            rf"\g<1>{total_sites}\g<2>{total_cats}\g<3>",
        ),
        (
            r'(<meta property="og:description" content=")\d+( live-verified [^"]*?\bacross )\d+( disciplines)',
            rf"\g<1>{total_sites}\g<2>{total_cats}\g<3>",
        ),
        (
            r'(<span id="audit-stamp-text">)[^<]+(</span>)',
            rf"\g<1>{revision} · {total_sites} SITES · {total_cats} CRAFTS\g<2>",
        ),
        (
            r'(placeholder="Search )\d+( sites, hosts, or crafts\.\.\.")',
            rf"\g<1>{total_sites}\g<2>",
        ),
        (r'(<span class="pill-count" id="count-all">)\d+(</span>)', rf"\g<1>{total_sites}\g<2>"),
        (r'(<span class="pill-count" id="count-featured">)\d+(</span>)', rf"\g<1>{featured_total}\g<2>"),
        (
            r'(<span class="result-summary" id="result-summary" aria-live="polite">Showing )\d+( of )\d+( repositories</span>)',
            rf"\g<1>{total_sites}\g<2>{total_sites}\g<3>",
        ),
        (r'(<span class="telemetry-label">)\d+(-CRAFT INDEX</span>)', rf"\g<1>{total_cats}\g<2>"),
        (
            r'(<button id="reset-filters-btn" class="reset-btn" type="button">Show all )\d+( disciplines</button>)',
            rf"\g<1>{total_cats}\g<2>",
        ),
        (r'(aria-label=")\d+(-Channel Discipline Index")', rf"\g<1>{total_cats}\g<2>"),
        (r'(<span class="rail-count" id="rail-total-count">)\d+( CH</span>)', rf"\g<1>{total_cats}\g<2>"),
        (r'(<time datetime=")[^"]+?(">)[^<]+?(</time>)', rf"\g<1>{last_updated}\g<2>{last_updated}\g<3>"),
    ]
    for pattern, repl in replacements:
        html, count = re.subn(pattern, repl, html, count=1)
        assert count == 1, f"Failed to sync index.html pattern: {pattern}"
    INDEX_HTML_PATH.write_text(html, encoding="utf-8")


def main() -> None:
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    attach_slugs_and_validate(catalog)

    # Persist canonical slugs and readmePath into data/catalog.json for single source of truth
    CATALOG_PATH.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    readme_text = build_readme(catalog)
    README_PATH.write_text(readme_text, encoding="utf-8")

    js_path = ROOT / "data" / "catalog.js"
    js_path.write_text(
        "// Auto-generated from data/catalog.json by scripts/sync_catalog.py\n"
        f"window.__WER_CATALOG__ = {json.dumps(catalog, ensure_ascii=False)};\n",
        encoding="utf-8",
    )

    written = write_per_site_readmes(catalog)
    LLMS_TXT_PATH.write_text(build_llms_txt(catalog), encoding="utf-8")
    sync_index_html(catalog)

    total_sites = sum(len(c["items"]) for c in catalog["categories"])
    print(
        f"Synced README.md, data/catalog.js, llms.txt, index.html, and {written} per-site agentic READMEs "
        f"across {len(catalog['categories'])} categories."
    )


if __name__ == "__main__":
    main()
