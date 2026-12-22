#!/usr/bin/env python3
"""Every href/src of every page must resolve to an existing file and, for #anchors, an existing id.
    python3 -I build/check_links.py      (exit 1 on any problem)"""
import glob, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
pages = glob.glob("*.html") + glob.glob("docs/*.html") + glob.glob("research/*/*.html") + glob.glob("studies/*/*.html") + glob.glob("verification/*.html") + glob.glob("verification/*/*.html") + glob.glob("scalability/*.html") + glob.glob("scalability/*/*.html")
ids = {os.path.normpath(p): set(re.findall(r'id="([^"]+)"', open(p, encoding="utf-8").read())) for p in pages}
bad = set()
for p in pages:
    for _, url in re.findall(r'(href|src)="([^"]*)"', open(p, encoding="utf-8").read()):
        if not url or re.match(r"(https?:|mailto:|data:)", url):
            continue
        f, _, frag = url.partition("#")
        f = f.split("?", 1)[0]  # a query string (e.g. the stylesheet fingerprint) is not part of the file name
        target = os.path.normpath(os.path.join(os.path.dirname(p), f)) if f else os.path.normpath(p)
        if f and not os.path.exists(target):
            bad.add((p, url, "missing file"))
        elif frag and target in ids and frag not in ids[target]:
            bad.add((p, url, "missing anchor"))
for b in sorted(bad):
    print(*b)
print(f"{len(bad)} problems in {len(pages)} pages")
sys.exit(1 if bad else 0)
