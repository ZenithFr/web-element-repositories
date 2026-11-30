#!/usr/bin/env python3
"""Self-check assertions for data/catalog.json, data/catalog.js, and README.md sync."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
catalog = json.loads((ROOT / "data" / "catalog.json").read_text(encoding="utf-8"))
readme = (ROOT / "README.md").read_text(encoding="utf-8")
catalog_js = (ROOT / "data" / "catalog.js").read_text(encoding="utf-8")

assert len(catalog["categories"]) == 20, f"Expected 20 categories, got {len(catalog['categories'])}"

total_items = 0
seen_urls = set()
seen_parts = set()

for cat in catalog["categories"]:
    items = cat["items"]
    assert items, f"Empty category: {cat['name']}"
    featured_cnt = sum(1 for x in items if x["featured"])
    assert featured_cnt == 5, f"Category {cat['code']} has {featured_cnt} featured items (expected 5)"
    for idx, it in enumerate(items, 1):
        assert it["rank"] == idx
        assert it["partId"] == f"{cat['code']}-{idx:02d}"
        assert it["url"].startswith(("http://", "https://")) and " " not in it["url"], f"Malformed URL: {it}"
        u_norm = it["url"].rstrip("/").lower()
        assert u_norm not in seen_urls, f"Duplicate URL: {it['url']}"
        assert it["partId"] not in seen_parts, f"Duplicate partId: {it['partId']}"
        seen_urls.add(u_norm)
        seen_parts.add(it["partId"])
        assert f"[{it['name']}]({it['url']})" in readme, f"Missing from README.md: {it['name']}"
    total_items += len(items)

assert f"Sites-{total_items}-blue" in readme, "README Sites badge count out of sync"
assert f"Categories-{len(catalog['categories'])}-green" in readme, "README Categories badge count out of sync"
assert catalog_js.startswith("// Auto-generated") and f'"revision": "{catalog["meta"]["revision"]}"' in catalog_js

# Ensure no direction contract terms leaked into shipping HTML/CSS/JS
for fname in ("index.html", "styles.css", "app.js", "404.html"):
    txt = (ROOT / fname).read_text(encoding="utf-8")
    for forbidden in ("DIRECTION CONTRACT", "OWN-WORLD", "FIRST VIEWPORT", "seed:3327af90daeb0af0"):
        assert forbidden not in txt, f"Direction contract term {forbidden} leaked into {fname}"

print(f"OK: {total_items} verified sites across {len(catalog['categories'])} categories synced cleanly.")
