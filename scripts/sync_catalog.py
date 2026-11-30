#!/usr/bin/env python3
"""Synchronize README.md from data/catalog.json as a single source of truth."""
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "data" / "catalog.json"
README_PATH = ROOT / "README.md"


def github_heading_slug(heading: str) -> str:
    """Compute GitHub-flavored Markdown anchor slug matching GitHub heading IDs."""
    # Strip characters outside letters, digits, spaces, hyphens (matching GitHub's behavior for emoji + punctuation)
    text = heading.lower().strip()
    cleaned = []
    for ch in text:
        if ch in (" ", "-"):
            cleaned.append("-")
        elif ch.isalnum() or unicodedata.category(ch).startswith(("L", "N")):
            cleaned.append(ch)
    slug = "".join(cleaned)
    # Remove variation selectors if any leaked
    slug = slug.replace("\ufe0f", "")
    # Note: GitHub preserves double hyphens when " — " becomes "---" or "- -" -> "--"
    return slug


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
        '  <img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge&logo=opensource&logoColor=white" alt="MIT License">',
        "</p>",
        "",
        f"> **{meta['tagline']}**",
        f"> {meta['subtitle']}",
        f">",
        f"> **Interactive Browser:** [{meta['pagesUrl']}]({meta['pagesUrl']}) (powered by `data/catalog.json`)",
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
            "| # | Site | Description | Pricing |",
            "|---|------|-------------|---------|",
        ])
        for idx, item in enumerate(cat["items"], 1):
            rank_cell = f"⭐ {idx}" if item.get("featured") else str(idx)
            desc = item["description"].replace("|", "\\|")
            pricing = item["pricing"]
            lines.append(f"| {rank_cell} | [{item['name']}]({item['url']}) | {desc} | {pricing} |")
        lines.extend(["", "---", ""])

    lines.extend([
        "## Contributing",
        "",
        "Know a great site that's missing, or spotted a dead link or rebrand? Edit `data/catalog.json`, run `python3 scripts/sync_catalog.py`, and open a pull request.",
        "",
        "---",
        "",
        f"*Live-verified catalog synced from `data/catalog.json`. Last updated: {meta['lastUpdated']}*",
        "",
    ])

    return "\n".join(lines)


def validate(catalog: dict) -> None:
    urls = []
    part_ids = []
    for cat in catalog["categories"]:
        assert cat["items"], f"Empty category: {cat['name']}"
        for item in cat["items"]:
            assert item["url"].startswith(("http://", "https://")), f"Bad URL: {item}"
            assert " " not in item["url"], f"Whitespace in URL: {item}"
            urls.append(item["url"].rstrip("/").lower())
            part_ids.append(item["partId"])
    dup_urls = [u for u, c in Counter(urls).items() if c > 1]
    assert not dup_urls, f"Duplicate URLs found: {dup_urls}"
    dup_parts = [p for p, c in Counter(part_ids).items() if c > 1]
    assert not dup_parts, f"Duplicate partIds found: {dup_parts}"


def main() -> None:
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    validate(catalog)
    readme_text = build_readme(catalog)
    README_PATH.write_text(readme_text, encoding="utf-8")
    js_path = ROOT / "data" / "catalog.js"
    js_path.write_text(
        "// Auto-generated from data/catalog.json by scripts/sync_catalog.py\n"
        f"window.__WER_CATALOG__ = {json.dumps(catalog, ensure_ascii=False)};\n",
        encoding="utf-8",
    )
    total_sites = sum(len(c["items"]) for c in catalog["categories"])
    print(f"Synced README.md and data/catalog.js: {total_sites} sites across {len(catalog['categories'])} categories.")


if __name__ == "__main__":
    main()
