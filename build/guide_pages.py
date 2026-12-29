#!/usr/bin/env python3
"""The guide's pages (docs/, written by the code repository's site_build.py) get what the site's own pages have from build.py: their own
canonical address and link preview, and a place for "Skip to the text". The two lists beside a chapter can be folded: closed on a
narrow screen, always open on a wide one (assets/site.css, .toc details). Run by deploy.sh after site_build.py."""
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
n = 0
for p in sorted((SITE / "docs").glob("*.html")):
    s = p.read_text(encoding="utf-8")
    if '<div class="content prose guide">' not in s:
        continue
    url = "https://numericalsolution.com/docs/" + p.name
    title, said = re.search(r"(?s)<title>(.*?)</title>", s)[1], re.search(r'<meta name="description" content="([^"]*)"', s)[1]
    s = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m[1] + url, s)
    for a, b in (("title", title), ("description", said), ("url", url)):
        s = re.sub(rf'(<meta property="og:{a}" content=")[^"]*', lambda m: m[1] + b, s)
    s = s.replace('<div class="content prose guide">', '<div class="content prose guide"><a id="text" tabindex="-1"></a>', 1)
    s, k = re.subn(r'(?s)<aside class="toc"><strong>User guide</strong>(<ol>.*?</ol>)', r'<aside class="toc"><details><summary>Chapters</summary>\1</details>', s, count=1)
    assert k == 1, p.name
    s = re.sub(r'(?s)<strong class="toc-sub">On this page</strong>(<ol>.*?</ol>)', r'<details class="toc-sub"><summary>On this page</summary>\1</details>', s, count=1)
    p.write_text(s, encoding="utf-8")
    n += 1
print(f"{n} pages of the guide: folded lists, addresses")
