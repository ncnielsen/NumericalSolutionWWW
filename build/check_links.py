#!/usr/bin/env python3
"""Every href/src of every page must resolve to an existing file and, for #anchors, an existing id.
Every link to a file or folder of the code repository must exist in the version it names (git ls-tree of ../tensor, no network);
links to working branches are listed, since they break when the branch goes.
    python3 -I build/check_links.py      (exit 1 on any problem)"""
import glob, html, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
pages = glob.glob("*.html") + glob.glob("docs/*.html") + glob.glob("research/*/*.html") + glob.glob("studies/*/*.html") + glob.glob("verification/*.html") + glob.glob("verification/*/*.html") + glob.glob("scalability/*.html") + glob.glob("performance/*.html") + glob.glob("performance/*/*.html")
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
CODE = os.path.join(os.path.dirname(ROOT), "tensor")
git = lambda *a: subprocess.run(["git", "-C", CODE, *a], capture_output=True, text=True)
trees, branches, n = {}, set(), set()
for p in pages:
    for path in re.findall(r'href="https://github\.com/ncnielsen/roemer/(?:blob|tree)/([^"#?]+)', open(p, encoding="utf-8").read()):
        ref, _, f = html.unescape(path).partition("/")
        if not re.fullmatch(r"main|v\d+\.\d+\.\d+|[0-9a-f]{7,40}", ref):
            branches.add((p, path))
            continue
        if ref not in trees:
            out = git("ls-tree", "-r", "-t", "-z", "--name-only", ref)
            trees[ref] = set(out.stdout.split("\0")) if out.returncode == 0 else None
        n.add(path)
        if trees[ref] is None:
            bad.add((p, path, "no such version in the code repository"))
        elif f.rstrip("/") and f.rstrip("/") not in trees[ref]:
            bad.add((p, path, "not in that version of the code repository"))
print(f"{len(n)} different links into the code repository")
for b in sorted(branches):
    print("link to a working branch:", *b)
for b in sorted(bad):
    print(*b)
print(f"{len(bad)} problems in {len(pages)} pages")
sys.exit(1 if bad else 0)
