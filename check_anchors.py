#!/usr/bin/env python3
import json, re, urllib.request

with open('/home/brain/web-element-repositories/README.md', 'r') as f:
    text = f.read()

data = json.dumps({'text': text, 'mode': 'gfm'}).encode()
req = urllib.request.Request(
    'https://api.github.com/markdown',
    data=data,
    headers={
        'Content-Type': 'application/json',
        'Accept': 'application/vnd.github.v3+json',
        'User-Agent': 'hermes-agent'
    },
    method='POST'
)

try:
    resp = urllib.request.urlopen(req, timeout=15)
    html = resp.read().decode()
    print(f'STATUS: {resp.status}, LENGTH: {len(html)}')
    # Find all h2s
    count = 0
    for m in re.finditer(r'<h2[^>]*id="([^"]+)"[^>]*>(.*?)</h2>', html, re.DOTALL):
        anchor = m.group(1)
        inner = re.sub(r'<[^>]+>', '', m.group(2)).strip()
        print(f'#{anchor}  ←  {inner}')
        count += 1
    # Also search for the id attribute pattern directly
    for m in re.finditer(r'id="([^"]+)".*?>(.*?)</h2>', html, re.DOTALL):
        print(f'ALT MATCH: #{m.group(1)} → {m.group(2)[:50]}')
    print(f'--- TOTAL H2 FOUND: {count} ---')
    if count == 0:
        print('First 10000 chars of body:')
        # search for h2 in raw
        idx = html.find('<h2')
        print(f'First <h2 at index: {idx}')
        if idx >= 0:
            print(html[idx:idx+500])
except urllib.error.HTTPError as e:
    print(f'HTTP ERROR: {e.code} - {e.reason}')
    print(e.read().decode()[:500])
except Exception as e:
    print(f'FAILED: {type(e).__name__}: {e}')
