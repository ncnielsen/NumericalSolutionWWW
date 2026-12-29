#!/usr/bin/env python3
"""Sentences that grow old. Reads what people write (the pages outside the generated parts, and data/*.json) and changes nothing.

    python3 -I build/old_sentences.py [--list]      (exit 1 when something is planned for a version that is already out)

Stops the build: "planned for 0.17", "comes with 0.17" and the like once 0.17 is out, and an entry of data/versions.json or of the plans in
data/studies.json that is still planned or in progress for such a version.
With --list (a dry run gives it) also prints what may be old, to be read once at a release: "not yet", "under way", "is being computed". Left out are sentences whose verdict the build
compares with the data (data-check, see build.py), news and released versions (they carry their date), and the legal pages."""
import glob, html, json, os, re, sys

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
load = lambda name: json.load(open(f"data/{name}.json", encoding="utf-8"))
number = lambda v: tuple(int(x) for x in v.split("."))
NOW = number(load("facts")["version"])
out = lambda v: number(v) <= NOW[:len(number(v))]      # "0.17" is out with 0.17.0, "0.17.1" is not

PLAN = re.compile(r"(?:(?:planned|due|scheduled|meant|expected|promised) (?:for|in|with)|(?:comes?|to come|will come|follows?) (?:with|in)|to be \w+(?: again)? (?:for|in|with)|"
                  r"waits? for|will (?:be|follow)[^.;]{0,40} (?:for|in|with)|the next (?:release|version),?) (?:release |version |Roemer )?(\d+\.\d+(?:\.\d+)?)\b(?!\s*(?:%|M\b|ms\b|GB\b|s\b|h\b))", re.I)
PAST = re.compile(r"\b(?:was|were|has been|have been|had been|since|until)\b", re.I)
OPEN = re.compile(r"(?<!but )\bnot (?:yet|been (?:made|judged|computed|run|tried|repeated))\b|\bno \w+ yet\b|(?<!what )(?:is|are) under way|still (?:open|to be|running|being)|(?:is|are) being \w+ed\b|"
                  r"(?:is|are) planned|(?:is|are) to (?:show whether|follow|decide)|will (?:come|follow|decide)|has not run|not repaired|no repair|at the moment|for now\b", re.I)


def written(path):
    """(line, sentence, compared with the data) of what people write in a page or a data file."""
    raw = open(path, encoding="utf-8").read()
    blank = lambda m: "\n" * m[0].count("\n")
    if path.endswith(".html"):
        raw = re.sub(r"<!-- gen:(\S+) -->.*?<!-- /gen:\1 -->", blank, raw, flags=re.S)
        raw = re.sub(r"<(script|style|pre)\b.*?</\1>", blank, raw, flags=re.S)
    for i, line in enumerate(raw.split("\n"), 1):
        if line.lstrip().startswith('"_about"'):
            continue
        for s in re.split(r"(?<=[.!?;])\s+", " ".join(html.unescape(re.sub(r"<[^>]+>", " ", line)).split())):
            yield i, s, "data-check=" in line


made = re.compile(r"(docs/|verification/(check|area|list)-|verification/releases/|error\.html|404\.html|terms\.html|privacy\.html)")
files = [p for p in sorted(glob.glob("**/*.html", recursive=True)) if not made.match(p)] + [p for p in sorted(glob.glob("data/*.json")) if p not in ("data/news.json", "data/versions.json")]
old, read = [], []
for path in files:
    for line, s, compared in written(path):
        if any(out(m[1]) and not PAST.search(s[:m.end()]) for m in PLAN.finditer(s)):
            old.append(f"{path}:{line}: {s[:300]}")
        elif (m := OPEN.search(s)) and not compared and "had not" not in s:
            read.append(f"{path}:{line}: {s[max(0, m.start() - 70):m.end() + 60]}")
for v in load("versions"):
    if re.fullmatch(r"\d+(\.\d+)+", v["version"]) and out(v["version"]) and not v["status"].startswith("Released"):
        old.append(f'data/versions.json: {v["version"]} is out, its status says "{v["status"]}"')
for s in load("studies")["planned"]:
    if re.fullmatch(r"\d+(\.\d+)+", s["version"]) and out(s["version"]):
        old.append(f'data/studies.json: "{s["title"]}" is planned for {s["version"]}, which is out')
if "--list" in sys.argv:
    print("\n".join(f"may be old: {x}" for x in read))
for x in old:
    print("OLD:", x)
print(f"{len(files)} files: {len(old)} plans for a version that is out, {len(read)} sentences that can grow old")
sys.exit(1 if old else 0)
