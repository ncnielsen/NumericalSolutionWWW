#!/usr/bin/env python3
"""Write robots.txt and sitemap.xml for every published HTML page, redirect stubs left out (run by deploy.sh before the upload)."""
import os, datetime, subprocess
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://numericalsolution.com/"
SKIP = {"error.html", "404.html", "print.html", "toc.html"}
pages = []
for root, dirs, files in os.walk(SITE):
    rel = os.path.relpath(root, SITE)
    if rel.split(os.sep)[0] in {".git", "build", "data", "node_modules", "partials", "zohoverify"} or "/." in root:
        dirs[:] = []
        continue
    for f in files:
        if f.endswith(".html") and f not in SKIP:
            path = f if rel == "." else os.path.join(rel, f)
            with open(os.path.join(SITE, path), encoding="utf-8") as fh:
                if 'http-equiv="refresh"' in fh.read():
                    continue  # pages that moved: their redirect stubs are not listed (noindex)
            pages.append(path.replace(os.sep, "/"))
pages.sort(key=lambda p: (p != "index.html", p.count("/"), p))
def lastmod(p):
    d = subprocess.run(["git", "-C", SITE, "log", "-1", "--format=%cs", "--", p], capture_output=True, text=True).stdout.strip()
    return d or datetime.date.today().isoformat()
with open(os.path.join(SITE, "sitemap.xml"), "w") as out:
    out.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in pages:
        loc = BASE if p == "index.html" else BASE + p
        out.write(f"  <url><loc>{loc}</loc><lastmod>{lastmod(p)}</lastmod></url>\n")
    out.write("</urlset>\n")
with open(os.path.join(SITE, "robots.txt"), "w") as out:
    out.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
print(f"sitemap: {len(pages)} pages")
