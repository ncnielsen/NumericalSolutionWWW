#!/usr/bin/env python3
"""Sentences of the website that say how things stand today, and so can grow old: "not yet", "under way", "planned for 0.18", "is being
computed", "the next release". Reads the texts that people write (the pages outside the generated blocks, and data/*.json) and prints
file, line and sentence. Changes nothing.

    python3 stale_states.py SITE [--all]

Without --all only what is certainly old: a plan for a version that is already released. Exit status 1 if there is any.
With --all also every sentence with a word of that kind, to be read once at each release."""
import glob, html, json, os, re, sys

site = sys.argv[1].rstrip("/") + "/"
every = "--all" in sys.argv
now = tuple(int(x) for x in json.load(open(site + "data/facts.json"))["version"].split(".")[:2])
OPEN = re.compile(r"not yet|under way|still (?:open|to be|running|under|being)|is (?:being|to be)|are (?:being|to be)|being (?:prepared|computed|run|made|written|measured)|"
                  r"to be (?:computed|written|measured|run|done|decided|judged)|(?:is|are) to (?:show|follow|decide|come)|(?:the|a) next (?:release|version|step)|"
                  r"will (?:be|come|follow|show|decide)|waits? for|has not run|not repaired|no repair|is meant for|soon|for now|at the moment", re.I)
PLAN = re.compile(r"(?:planned for|(?:is|are) meant for|expected (?:for|in|with)|comes? with|to come with|to be \w+(?: again)? (?:for|in|with)|is due (?:for|in|with)|promised for|"
                  r"waits? for|will (?:be|come|follow)[^.;]{0,40} (?:for|in|with)|the next (?:release|version),?) +(?:release |version |Roemer )?0\.(\d+)\b", re.I)
PAST = re.compile(r"\b(?:was|were|has been|have been|had been|since)\b", re.I)


def texts(path):
    """(line, text) of what people write in a page or a data file."""
    raw = open(site + path, encoding="utf-8").read()
    if path.endswith(".html"):
        raw = re.sub(r"<!-- gen:(\S+) -->.*?<!-- /gen:\1 -->", lambda m: "\n" * m[0].count("\n"), raw, flags=re.S)
        raw = re.sub(r"<(script|style|pre)\b.*?</\1>", lambda m: "\n" * m[0].count("\n"), raw, flags=re.S)
    for i, line in enumerate(raw.split("\n"), 1):
        yield i, " ".join(html.unescape(re.sub(r"<[^>]+>", " ", line)).split())


pages = sorted(os.path.relpath(p, site) for p in glob.glob(site + "**/*.html", recursive=True))
made = re.compile(r"^(docs/|verification/(check|area|list)-|verification/releases/)")
files = [p for p in pages if not made.match(p)] + sorted(os.path.relpath(p, site) for p in glob.glob(site + "data/*.json") if not p.endswith("news.json"))      # news items carry their date
old = seen = 0
for path in files:
    for line, text in texts(path):
        for s in re.split(r"(?<=[.!?;])\s+", text):
            plans = [int(m[1]) for m in PLAN.finditer(s) if (0, int(m[1])) <= now and not PAST.search(s[: m.end()])]
            if plans:
                old += 1
                print(f"OLD   {path}:{line}: {s[:300]}")
            elif OPEN.search(s):
                seen += 1
                if every:
                    print(f"read  {path}:{line}: {s[:300]}")
print(f"{len(files)} files; {old} sentences plan something for a version that is out; {seen} more say how things stand today")
sys.exit(1 if old else 0)
