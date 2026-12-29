#!/usr/bin/env python3
"""Links that are no part of a sentence. Reads what people write (the pages outside the generated parts, data/*.json) and the generated
pages, and changes nothing.

    python3 -I build/bare_links.py [--list]      (exit 1 when a link stands alone on a page or in data written by hand)

Stops the build: a link that is a sentence by itself, or all that follows a colon ("The run fails. <a>The check</a>.", "Details: <a>the guide</a>.").
Put the link on the words of the sentence that name the thing, or write a sentence round it.
With --list (a dry run gives it) also prints the links alone in brackets whose word says nothing by itself: "(<a>details</a>)", "(<a>why</a>)".
Left out are tables, buttons and arrows, lists of links, the legal pages (contact lines) and the guide (docs/, written in the code repository)."""
import glob, html, os, re, sys

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LINK = re.compile(r"<a\b[^>]*\bhref=[^>]*>(.*?)</a>", re.S)
BLOCK = re.compile(r"</?(?:p|li|ul|ol|div|section|main|aside|figure|figcaption|h[1-6]|dl|dt|dd|details|summary|blockquote|br|hr|head|body|html|label|button|article|video|img)\b[^>]*>")
EMPTY = re.compile(r"(?:(?:the|all|more|our|its|full|a) )?(?:details?|why(?: not)?|(?:criteria,? (?:runs )?and )?(?:numbers|judgements?|results?)|(?:test )?records?|below|above|here|plan(?: and (?:results?|first look))?|"
                   r"(?:what )?failed|what was (?:measured|found)|what is wrong|what to (?:do|look for)|how(?: to see it)?|by how much|check|guide|source|data|log|page|table|speeds?|row above|next row|more|report|notes?|runs?/?)", re.I)
blank = lambda m: "\n" * m[0].count("\n")
plain = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s))


def blocks(path, written):
    """(line, block of running text); of a page only what is written by hand, or only what is generated."""
    raw = open(path, encoding="utf-8").read()
    if path.endswith(".json"):
        for i, line in enumerate(raw.split("\n"), 1):
            for s in re.findall(r'"((?:[^"\\]|\\.)*)"', line):
                if "<a " in s:
                    yield i, re.sub(r"<table\b.*?</table>", "", s.replace('\\"', '"'))
        return
    gen = r"<!-- gen:(\S+) -->.*?<!-- /gen:\1 -->"
    if written:
        raw = re.sub(gen, blank, raw, flags=re.S)
    raw = re.sub(r"<(script|style|pre|table|nav|header|footer)\b.*?</\1>|<!--.*?-->", blank, raw, flags=re.S)
    at = 0
    for m in [*BLOCK.finditer(raw), None]:
        text = raw[at:m.start() if m else len(raw)]
        if "<a " in text:
            yield raw.count("\n", 0, at) + 1 + len(re.match(r"\s*", text)[0].split("\n")) - 1, text
        at = m.end() if m else 0


def alone(path, written=True):
    """The links of a file that stand alone as a sentence, and those alone in brackets with an empty word."""
    one, two = [], []
    for line, s in blocks(path, written):
        for m in LINK.finditer(s):
            word, pre, post = " ".join(plain(m[1]).split()), plain(s[:m.start()]), plain(s[m.end():])
            show = f"{path}:{line}: {' '.join(pre.split())[-70:]} [{word}]{post[:1]}"
            if not word or re.search(r"[→←]", word):
                continue
            if re.search(r"[.!?:][\"”’)\]]*\s*$", pre) and re.match(r"\s*(?:[.;!?]|$)", post) and not re.fullmatch(r"[0-9a-f]{7,40}|[\d.]+", word):
                one.append(show)
            elif re.search(r"[(;:](?: ?see)?\s*$", pre) and re.match(r"\s*\)", post) and EMPTY.fullmatch(word):
                two.append(show)
    return one, two


if __name__ == "__main__":
    pages = [p for p in sorted(glob.glob("**/*.html", recursive=True)) if not re.match(r"docs/|error\.html|privacy\.html|terms\.html", p)]
    made = re.compile(r"verification/(?:check|area|list)-|verification/releases/")      # whole pages written by build.py
    hand = [p for p in pages if not made.match(p)] + sorted(glob.glob("data/*.json"))
    one, two = (sum(x, []) for x in zip(*(alone(p) for p in hand)))
    if "--list" in sys.argv:
        print("\n".join(f"empty word in brackets: {x}" for x in two))
        seen = {x.split(": ", 1)[1] for x in one + two}
        for p in pages:
            for x in sum(alone(p, written=False), []):
                if x.split(": ", 1)[1] not in seen:      # once, however many pages repeat it
                    seen.add(x.split(": ", 1)[1])
                    print("in a generated part:", x)
    for x in one:
        print("LINK ALONE:", x)
    print(f"{len(hand)} files: {len(one)} links that stand alone as a sentence, {len(two)} in brackets whose word says nothing")
    sys.exit(1 if one else 0)
