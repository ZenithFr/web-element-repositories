#!/usr/bin/env python3
"""Self-check assertions for data/catalog.json, data/catalog.js, README.md, llms.txt, and per-site agentic READMEs."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
catalog = json.loads((ROOT / "data" / "catalog.json").read_text(encoding="utf-8"))
readme = (ROOT / "README.md").read_text(encoding="utf-8")
catalog_js = (ROOT / "data" / "catalog.js").read_text(encoding="utf-8")
llms_txt = (ROOT / "llms.txt").read_text(encoding="utf-8")
sites_index = (ROOT / "sites" / "README.md").read_text(encoding="utf-8")

VALID_PRICING = {
    "Fully free",
    "Mostly free with few paid",
    "Paid with free",
    "Fully paid or mostly paid",
}

assert len(catalog["categories"]) == 23, f"Expected 23 categories, got {len(catalog['categories'])}"

total_items = 0
featured_total = 0
seen_urls = set()
seen_parts = set()

for cat in catalog["categories"]:
    items = cat["items"]
    assert items, f"Empty category: {cat['name']}"
    featured_cnt = sum(1 for x in items if x["featured"])
    assert featured_cnt == 5, f"Category {cat['code']} has {featured_cnt} featured items (expected 5)"
    featured_total += featured_cnt
    for idx, it in enumerate(items, 1):
        assert it["rank"] == idx
        assert it["partId"] == f"{cat['code']}-{idx:02d}"
        assert it["pricing"] in VALID_PRICING, f"Invalid pricing tier: {it}"
        assert it["url"].startswith(("http://", "https://")) and " " not in it["url"], f"Malformed URL: {it}"
        u_norm = it["url"].rstrip("/").lower()
        assert u_norm not in seen_urls, f"Duplicate URL: {it['url']}"
        assert it["partId"] not in seen_parts, f"Duplicate partId: {it['partId']}"
        seen_urls.add(u_norm)
        seen_parts.add(it["partId"])
        assert f"[{it['name']}]({it['url']})" in readme, f"Missing from README.md: {it['name']}"

        # Verify per-site agentic README exists and contains structured frontmatter + sections
        rel_readme = it["readmePath"]
        site_readme_path = ROOT / rel_readme
        assert site_readme_path.is_file(), f"Missing per-site README: {rel_readme}"
        site_md = site_readme_path.read_text(encoding="utf-8")
        assert site_md.startswith("---\n"), f"Missing YAML frontmatter in {rel_readme}"
        assert f'part_id: "{it["partId"]}"' in site_md, f"Missing part_id in {rel_readme}"
        assert f'url: "{it["url"]}"' in site_md, f"Missing url in {rel_readme}"
        assert "## What This Website Is Used For" in site_md, f"Missing usage section in {rel_readme}"
        assert "## When an AI Agent Should Recommend or Use This Site" in site_md, f"Missing agent section in {rel_readme}"
        assert rel_readme in readme, f"Missing README link in main README.md: {rel_readme}"
        assert rel_readme in llms_txt, f"Missing entry in llms.txt: {rel_readme}"
        assert f"{cat['slug']}/{it['slug']}/README.md" in sites_index, f"Missing entry in sites/README.md: {rel_readme}"
    total_items += len(items)

assert f"Sites-{total_items}-blue" in readme, "README Sites badge count out of sync"
assert f"Categories-{len(catalog['categories'])}-green" in readme, "README Categories badge count out of sync"
assert catalog_js.startswith("// Auto-generated") and f'"revision": "{catalog["meta"]["revision"]}"' in catalog_js

# Verify index.html static counts and Prime-Number Visit GitHub Star Popup presence
index_html = (ROOT / "index.html").read_text(encoding="utf-8")
app_js = (ROOT / "app.js").read_text(encoding="utf-8")
styles_css = (ROOT / "styles.css").read_text(encoding="utf-8")
total_cats = len(catalog["categories"])
last_updated = catalog["meta"]["lastUpdated"]
assert f"{total_items} SITES · {total_cats} CRAFTS" in index_html, "index.html audit stamp out of sync"
assert f'id="count-all">{total_items}</span>' in index_html, "index.html count-all out of sync"
assert f'id="count-featured">{featured_total}</span>' in index_html, "index.html count-featured out of sync"
assert f"Showing {total_items} of {total_items} repositories" in index_html, "index.html result-summary out of sync"
assert f"{total_cats}-CRAFT INDEX" in index_html, "index.html telemetry-label out of sync"
assert f"{total_cats} CH" in index_html, "index.html rail-total-count out of sync"
assert f'<time datetime="{last_updated}">{last_updated}</time>' in index_html, "index.html last audit date out of sync"
assert f"of {total_items} websites" in index_html and f"across {total_cats} frontend disciplines" in index_html, "index.html meta description out of sync"
assert 'id="star-modal"' in index_html, "Missing #star-modal in index.html"
assert "shouldShowStarPopup" in app_js and "isPrime" in app_js, "Missing prime-visit star popup logic in app.js"
assert ".star-modal" in styles_css, "Missing .star-modal styles in styles.css"

# Ensure no direction contract terms leaked into shipping HTML/CSS/JS
for fname in ("index.html", "styles.css", "app.js", "404.html"):
    txt = (ROOT / fname).read_text(encoding="utf-8")
    for forbidden in ("DIRECTION CONTRACT", "OWN-WORLD", "FIRST VIEWPORT", "seed:3327af90daeb0af0"):
        assert forbidden not in txt, f"Direction contract term {forbidden} leaked into {fname}"

print(f"OK: {total_items} verified sites, {len(catalog['categories'])} categories, llms.txt, {total_items} agentic READMEs, and prime-visit star popup verified cleanly.")
