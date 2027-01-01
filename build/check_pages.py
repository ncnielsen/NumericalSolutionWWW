#!/usr/bin/env python3
"""One page per verification check, and lists of them: verification/check-ID.html and list-KIND[-VERDICT].html.

Run by deploy.sh after build.py: reads the pages of verification/ just built, data/verification.json (which area a check belongs to), and the texts written for
the check pages: data/check_explanations.json (every check must have one) and data/check_depth.json (comparisons with papers). Its style is in assets/site.css (.cp).
An area's page shows each result in one sentence (short_result of build.py); the full account is here: "The full story" where check_depth.json has one, else the whole "result"."""
import html
import json
import os
import re
import subprocess
import sys
from functools import cache
from pathlib import Path

LIVE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LIVE / "build"))
sys.dont_write_bytecode = True
import build as site  # noqa: E402  (its functions that read the data)

KINDS = {"paper": "Published papers", "exact": "Exact solutions", "code": "Other codes", "self": "Regression and release tests"}
PAGES = {"code": ("other-codes", "Other codes"), "exact": ("exact-solutions", "Exact solutions"), "paper": ("published-papers", "Published papers"),
         "regression": ("regression-tests", "Regression tests"), "equivalence": ("computational-equivalence", "Computational equivalence"), "checkpoints": ("checkpoints", "Checkpoints")}      # the ways, and the pages of the kind "self"
# sections, of an area's page or of a reproduction's own page, that belong to one check: their tables go on the check's page
STUDY = {"blackholes-8": ("orbiting-binary/results", "summary"), "blackholes-5": ("papers-black-holes", "head-on"), "stars-2": ("papers-neutron-stars", "star-at-rest"),
         "stars-6": ("unstable-star-collapse/results", "summary"), "stars-7": ("neutron-star-merger/index", "results"), "stars-8": ("frontier-bns/index", "rerun"),
         "stars-11": ("exact-neutron-stars", "magnetised-star"), "waves-2": ("papers-waves", "infinity"), "waves-5": ("papers-waves", "cce"), "waves-6": ("papers-waves", "memory"), "cosmology-3": ("scalar-induced-gw/index", "blind")}
VERDICT = {"Passed": ("pass", "Passed", "✔"), "Passed with this option": ("pass", "Passed with this option", "✔"), "Failed": ("fail", "Failed", "✘"), "Under way": ("progress", "In progress", "⌛"), "Not tested": ("untested", "Not tested", "–"), "In progress": ("progress", "In progress", "⌛")}

UP = str.maketrans("0123456789−-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁻")


def text(x):
    x = re.sub(r"<sup>(.*?)</sup>", lambda m: html.unescape(m[1]).translate(UP), x)
    return html.unescape(re.sub(r"<[^>]+>", "", x)).strip()


esc = html.escape


def plain(x):
    """Escaped text; a number and its % stay on one line."""
    return esc(x).replace(" %", "\u00a0%")


def formula(x):
    """Escaped text with x^(y) and x^P raised and ω_I lowered."""
    x = re.sub(r"\^\(([^()]*)\)|\^(\w)", lambda m: f"<sup>{m[1] or m[2]}</sup>", plain(x))
    return re.sub(r"(?<=ω)_([IR])", r"<sub>\1</sub>", x)


QUOTED = json.loads((LIVE / "data/facts.json").read_text())["quoted"]
filled = lambda name: re.sub(r"\{\{quoted_(\w+)\}\}", lambda m: QUOTED[m[1]]["value"], (LIVE / "data" / name).read_text())      # numbers quoted in several places
EXPLAIN = json.loads(filled("check_explanations.json"))
DEPTH = {k: v for k, v in json.loads(filled("check_depth.json")).items() if not k.startswith("_")}
SOURCES = "https://github.com/ncnielsen/roemer/blob/d9e78ffe5f94bc12fdb16527984020ea74549e73/"      # release 0.17.0; check_links.py tests that every linked file is there
DATA = json.loads((LIVE / "data/verification.json").read_text())
NAMES = {r["key"]: text(r["piece"]) for r in DATA["physics"]}
AREA_OF = {}      # id of a check's row: its area
TESTS = {}      # id of a check's row: the tests of the code repository that assert it ("path:function"), and a note on them
CRITERIA = {}      # id of a check's row: its criteria one by one, where the data have them
ITEMS = {}      # id of a check's row: its entry in the data
for a in DATA["areas"]:
    n = 0
    for it in a["items"]:
        n = it.get("no", n + 1)
        AREA_OF[f'{a["id"]}-{n}'] = NAMES[it["piece"]]
        ITEMS[f'{a["id"]}-{n}'] = it
        if "criteria" in it:
            CRITERIA[f'{a["id"]}-{n}'] = it["criteria"]
        if "tests" in it:
            TESTS[f'{a["id"]}-{n}'] = (it["tests"], it.get("tests_note", ""))


CODE = Path(os.environ.get("CODE_REPO", LIVE.parent / "tensor"))      # the code repository, as in build.py
RELEASE = "v" + json.loads((LIVE / "data/facts.json").read_text())["version"]


@cache
def source(path, at):
    """A file of the code repository as it was at a tag or branch; None when it is not there."""
    out = subprocess.run(["git", "-C", str(CODE), "show", f"{at}:{path}"], capture_output=True, text=True)
    return out.stdout.split("\n") if out.returncode == 0 else None


def find_test(name):
    """(address, function, how it is run) of a test "path:function": in the latest release, else on the main branch. A test that does not exist stops the build."""
    path, fn = name.split(":")
    for at, ref in ((RELEASE, RELEASE), ("HEAD", "main")):
        lines = source(path, at) or []
        for k, line in enumerate(lines):
            if re.match(rf"\s*(pub )?fn {fn}\b", line):
                above = []
                while (j := k - len(above) - 1) >= 0 and re.match(r"\s*(#\[|///)", lines[j]):
                    above.append(lines[j])
                assert any("#[test]" in x for x in above), f"{name} is no test in {at}"
                if fn == "release_regression":
                    how = "whole simulations, run before every release"
                elif path.startswith("gpu/"):
                    how = "runs on a graphics card"
                elif any("#[ignore" in x for x in above):
                    how = "slow: not part of the regular tests, not repeated before a release"
                else:
                    how = ""
                return f"https://github.com/ncnielsen/roemer/blob/{ref}/{path}#L{k + 1}", fn, how
    raise SystemExit(f"data/verification.json names a test that is neither in {RELEASE} nor on the main branch: {name}")


FORMATS = {"2": "read by 0.16", "3": "read by 0.16", "4": "read by 0.17 and later"}      # a run file's `format` and the versions that read it


def source_links(title, path):
    """A source of a check as a list entry. A run file is linked as it was run and, if its format has changed since, as it is on the main branch, each with the version that reads it."""
    url = path if path.startswith("https:") else SOURCES + path
    link = f'<a href="{url}">{esc(title)}</a>'
    m = re.fullmatch(r"https://github.com/ncnielsen/roemer/blob/(\w+)/(.+\.toml)", url)
    if not m or not CODE.is_dir():
        return f"<li>{link}</li>"
    was, now = source(m[2], m[1]), source(m[2], "HEAD")
    assert was, f"{url}: no such file at that commit"
    form = lambda lines: next(x[1] for x in (re.match(r"format = (\d)", line) for line in lines) if x)
    if now is None or form(now) == form(was):
        return f"<li>{link} ({FORMATS[form(was)]})</li>"
    return f'<li>{link}, as it was run ({FORMATS[form(was)]}); <a href="https://github.com/ncnielsen/roemer/blob/main/{m[2]}">the same file</a>, {FORMATS[form(now)]}</li>'


def cells(row):
    return re.findall(r"(?s)<t[dh][^>]*>(.*?)</t[dh]>", row)


def bare(t):
    """A row's title without the verdict some of them carry after a colon."""
    return re.sub(r":\s*(judgement still running|failed|fails|passed[^<]*|experimental|the collapse passes, the migration fails|half the published resolution[^<]*)$", "", t)


FACTS = site.all_facts()


def written(x):
    """A text of the data as it stands on an area's page: numbers filled in, links seen from verification/."""
    x = re.sub(r"\{\{(\w+)\}\}", lambda m: str(FACTS[m[1]]), x)
    return re.sub(r'href="(?!https?:|mailto:|#|\.\./)([^"]+)"', r'href="../\1"', x)


checks, sections = {}, {}
ORDER = {"fail": 0, "progress": 1, "untested": 2, "pass": 3}      # failed checks first, in every list
for page, name in STUDY.values():
    s = (LIVE / f"verification/{page}.html").read_text()
    part = next(p for p in re.split(r"(?=<h2 id=)", s) if p.startswith(f'<h2 id="{name}">'))
    sections[page, name] = (text(re.match(r"(?s)<h2[^>]*>(.*?)</h2>", part)[1]), part)
AREA_PAGE = {a["id"]: (site.area_slug(a["page"]), text(a["title"])) for a in DATA["areas"]}      # area of the data: its name in addresses, its title


def home(i):
    """(page, title) on which the check stands in a table: a sub page of its way, or the way's one page."""
    it, area = ITEMS[i], i.rsplit("-", 1)[0]
    if it["kind"] in site.SUB:
        return site.SUB[it["kind"]] + AREA_PAGE[area][0], AREA_PAGE[area][1]
    return PAGES[it.get("place", it["kind"])]


for page, _ in dict.fromkeys(home(i) for i in ITEMS):
    s = (LIVE / f"verification/{page}.html").read_text()
    for i, row in re.findall(r'(?s)<tr id="([^"]+)">(.*?)</tr>', s):
        if i in ITEMS:
            kind = ITEMS[i]["kind"]
            c, it = cells(row), ITEMS[i]
            pill = re.search(r'class="pill \w+">([^<]*)<', c[3])[1].strip()
            area = AREA_OF[i]
            checks[i] = dict(id=i, kind=kind, page=page, area=area, title=bare(text(c[0])), short=c[1], expected=c[2], verdict=VERDICT[pill],
                             marks=re.sub(r'(?s)^\s*<span class="pill.*?</span>\s*(<br>)?', "", c[3]), since=text(c[4]), register=None)
            if it.get("paper"):      # what is compared, with which paper, when the criteria were set and how it was judged
                checks[i]["register"] = {k: written(v) for k, v in (("paper", it["paper"]), ("quantity", it["quantity"]), ("fixed", it["fixed"]), ("judged", site.judged_cell(it)))}


def split_marks(x):
    """The criteria one by one: split at semicolons outside brackets; '(met)' and '(missed)' count for the marks since the last such word."""
    x = re.sub(r"</?small>", "", x)
    x = x.replace("&nbsp;", "\u00a0")
    x = re.sub(r"&(?!amp;|lt;|gt;)(\w+);", lambda m: html.unescape(m[0]), x)
    out, depth, cur = [], 0, ""
    for ch in x:
        depth += (ch == "(") - (ch == ")")
        if ch == ";" and depth == 0 and not re.search(r"&\w+$", cur):
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
    out.append(cur.strip())
    res = []
    for m in filter(None, out):
        t = text(m).lower()
        res.append([m, None if "met by" in t or ("missed" in t and re.search(r"\bmet\b", t)) else "missed" if "missed)" in t or "(failed" in t else "met" if re.search(r"\bmet\)", t) else None])
    for k in range(len(res) - 1, 0, -1):      # "a; b (both met)" speaks of two
        if res[k][1] and "both " in text(res[k][0]).lower() and " and " not in text(res[k][0]) and res[k - 1][1] is None:
            res[k - 1][1] = res[k][1]
    return res


class Site:
    """Builds the pages; `link` turns the name of a page into an address, `out` the rest of the site's links."""

    def __init__(self):
        self.pages = {}

    def link(self, name):
        return {"overview": "../verification.html"}.get(name, f"{name}.html")

    def fix(self, x):
        """Links inside text taken from an area's page (verification/PAGE.html), seen from the new page."""
        def f(m):
            u = m[1]
            if re.match(r"https?:|mailto:", u):
                return m[0]
            k = u.split("#")[-1]
            if "#" in u and k in checks:
                return f'href="{self.link("check-" + k)}"'
            return m[0]
        return re.sub(r'href="([^"]+)"', f, x)

    def crumbs(self, *steps):
        return '<nav class="crumbs" aria-label="Where you are">' + "".join(f'<a href="{self.link(n)}">{esc(t)}</a>' for n, t in steps[:-1]) + f'<span aria-current="page">{esc(steps[-1][1])}</span></nav>'

    def pill(self, c):
        return f'<span class="pill {"done" if c["verdict"][0] == "pass" else "fail" if c["verdict"][0] == "fail" else "todo" if c["verdict"][0] == "untested" else "wip"}">{c["verdict"][1]}</span>'

    def row(self, c, area):
        sub = f'<small>{esc(c["area"])} · {KINDS[c["kind"]]}</small>' if area else ""
        return f'<li><a href="{self.link("check-" + c["id"])}">{self.pill(c)}<span class="what"><strong>{esc(c["title"])}</strong>{sub}<span class="say">{esc(text(c["short"]))}</span></span><span class="go" aria-hidden="true">›</span></a></li>'

    def listing(self, name, title, lead, items, steps, area=False, more=""):
        order = ORDER
        items = sorted(items, key=lambda c: order[c["verdict"][0]])
        n = {v: sum(c["verdict"][0] == v for c in items) for v in order}
        count = ", ".join(f"{n[v]} {w}" for v, w in (("pass", "passed"), ("fail", "failed"), ("progress", "in progress"), ("untested", "not tested")) if n[v]) or "None yet: a gap we want to fill."
        self.pages[name] = (title, f'{self.crumbs(*steps)}<h1>{esc(title)}</h1><p class="lead">{lead}</p><p class="count">{count}</p><ul class="checks">' + "".join(self.row(c, area) for c in items) + f"</ul>{more}")

    def check(self, c, group):
        k = [x["id"] for x in group].index(c["id"])
        way = "release-tests" if c["kind"] == "self" and ITEMS[c["id"]]["place"] != "regression" else None
        steps = [("overview", "Verification")] + ([(way, "Release tests")] if way else [PAGES[c["kind"]]] if c["kind"] in site.SUB else []) + [home(c["id"])]
        b = self.crumbs(*steps, ("", c["title"]))
        b += f'<h1>{esc(c["title"])}</h1><p class="verdict">{self.pill(c)}<span>{KINDS[c["kind"]]}, {esc(c["since"]) if c["since"].startswith("on the main") else "in Roemer since " + esc(c["since"])}</span></p>'
        e, d = EXPLAIN["checks"][c["id"]], DEPTH.get(c["id"])
        if d:
            b += f'<p class="lead">{self.fix(c["short"])}</p>'
        b += f'<h2>The problem</h2><p class="tell">{plain(e["problem"])}</p>'
        if e["terms"]:
            b += '<h2>What the words and symbols mean</h2><dl class="words">' + "".join(f'<div><dt>{esc(EXPLAIN["words"][w][0])}</dt><dd>{plain(EXPLAIN["words"][w][1])}</dd></div>' for w in e["terms"]) + "</dl>"
        if d:
            if d["equations"]:
                b += '<h2>In formulas</h2><dl class="formulas">' + "".join(f"<div><dt>{formula(f)}</dt><dd>{formula(t)}</dd></div>" for f, t in d["equations"]) + "</dl>"
            b += '<h2>The set-up</h2><div class="table-responsive"><table class="data setup"><thead><tr><th>Parameter</th><th>Value</th><th>What it means</th></tr></thead><tbody>' + "".join(f'<tr><th scope="row">{esc(p)}</th><td>{formula(v)}</td><td>{formula(t)}</td></tr>' for p, v, t in d["setup"]) + "</tbody></table></div>"
            b += f'<h2>How the numbers are made</h2><p class="tell">{formula(d["how"])}</p>'
        b += f'<h2>What it had to meet</h2><p class="tell">{plain(e["criteria"])}</p><ul class="marks">'
        if listed := CRITERIA.get(c["id"]):      # written one by one in the data; else read out of the row's text
            assert all(m["verdict"] in ("met", "missed", "open") for m in listed["list"]), c["id"]
            b += "".join(f'<li class="{m["verdict"]}">{self.fix(m["criterion"])}<span class="got">Roemer: {self.fix(m["ours"])}</span></li>' for m in listed["list"]) + "</ul>"
            b += f'<p class="small">{self.fix(listed.get("note", ""))} The repository has <a href="{listed["source"]}">the criteria as they were committed</a>.</p>'
        else:
            b += "".join(f'<li class="{s or "plain"}">{self.fix(m)}</li>' for m, s in split_marks(c["marks"])) + "</ul>"
        why = {"pass": "Why it passed", "fail": "Why it failed", "progress": "Why it is still in progress", "untested": "Why it is not tested"}[c["verdict"][0]]
        b += f'<h2>{why}</h2><p class="tell">{plain(e["why"])}</p>'
        if d:
            b += "<h2>The full story</h2>" + "".join(f'<p class="tell">{formula(p)}</p>' for p in d["story"]) + "".join(f'<p class="tell">{self.fix(p).replace(" %", "&nbsp;%")}</p>' for p in d.get("more", [])) + f'<h2>What this does not show</h2><p class="tell">{plain(d["limits"])}</p>'
        if c["id"] in TESTS and CODE.is_dir():
            tests, note = TESTS[c["id"]]
            found = [find_test(t) for t in tests]
            b += f'<h2>The {"test" if len(found) == 1 else "tests"}</h2><p class="tell">'
            b += ("An automated test keeps part of this comparison" if c["kind"] == "paper" else "What this check rests on") + f', in {"release " + RELEASE[1:] if all(RELEASE in u for u, _, _ in found) else "the development version"}:</p>'
            b += '<ul class="sources">' + "".join(f'<li><a href="{u}"><code>{fn}</code></a>{", " + how if how else ""}</li>' for u, fn, how in found) + "</ul>"
            b += f'<p class="tell">{self.fix(note)}</p>' if note else ""
        if r := c["register"]:
            b += f'<dl class="facts"><div><dt>Compared</dt><dd>{self.fix(r["quantity"])}</dd></div><div><dt>With</dt><dd>{self.fix(r["paper"])}</dd></div><div><dt>Criteria set</dt><dd>{self.fix(r["fixed"])}</dd></div><div><dt>How judged</dt><dd>{self.fix(r["judged"])}</dd></div></dl>'
        told = "Published" if c["kind"] == "paper" else "Expected"
        if d:      # our side is told in the full story
            b += f'<h2>{told}</h2><p class="tell">{self.fix(c["expected"])}</p>'
        else:
            b += f'<h2>Comparison</h2><div class="sides"><section><h3>Roemer</h3><p>{self.fix(written(ITEMS[c["id"]]["result"]))}</p></section><section><h3>{told}</h3><p>{self.fix(c["expected"])}</p></section></div>'
        if c["id"] in STUDY:
            page, sec = STUDY[c["id"]]
            title, part = sections[page, sec]
            tables = re.findall(r'(?s)<table class="data">.*?</table>', part)
            url = f'{page}.html#{sec}'
            b += (f"<h2>The numbers: {esc(title[0].lower() + title[1:])}</h2>" if tables else "<h2>More</h2>") + "".join(f'<div class="table-responsive">{self.fix(t)}</div>' for t in tables) + f'<p><a href="{url}">The full account: {esc(title)}</a></p>'
        if d:
            b += '<h2>Sources</h2><ul class="sources">' + "".join(source_links(t, p) for t, p in d["sources"]) + "</ul>"
        prev, nxt = (group[k - 1] if k else None), (group[k + 1] if k + 1 < len(group) else None)
        b += '<nav class="pager" aria-label="Checks of this list">'
        b += f'<a class="prev" href="{self.link("check-" + prev["id"])}"><small>← Previous check</small>{esc(prev["title"])}</a>' if prev else "<span></span>"
        b += f'<a class="next" href="{self.link("check-" + nxt["id"])}"><small>Next check →</small>{esc(nxt["title"])}</a>' if nxt else "<span></span>"
        b += f'</nav><p class="up"><a href="{self.link("overview")}">Back to the overview</a></p>'
        self.pages["check-" + c["id"]] = (c["title"], b)

    def build(self):
        for k, kind in KINDS.items():
            mine = [c for c in checks.values() if c["kind"] == k]
            for v, w in ((None, "All"), ("pass", "Passed"), ("fail", "Failed"), ("progress", "In progress"), ("untested", "Not tested")):
                if items := [c for c in mine if v in (None, c["verdict"][0])]:
                    title = kind if v is None else f"{kind}: {w.lower()}"
                    steps = [("overview", "Verification")] + ([PAGES[k]] if k in PAGES else [])
                    self.listing(f"list-{k}" + (f"-{v}" if v else ""), title, "From all areas of physics.", items, [*steps, ("", "All checks" if v is None else w)], area=True)
        for page in dict.fromkeys(c["page"] for c in checks.values()):
            group = [c for c in checks.values() if c["page"] == page]
            for c in group:
                self.check(c, group)


def main():
    live = (LIVE / "verification/other-codes.html").read_text()
    # the totals must be those the overview prints
    foot = re.search(r"(?s)<!-- gen:verification_overview -->.*?<tfoot>(.*?)</tfoot>", (LIVE / "verification.html").read_text())[1]
    words = {"pass": "passed", "fail": "failed", "progress": "in progress", "untested": "not tested"}
    for k, cell in zip(site.WAYS, re.findall(r"(?s)<td[^>]*>(.*?)</td>", foot), strict=True):
        want = {w: int(n) for n, w in re.findall(r'aria-label="(\d+) (passed|failed|in progress|not tested)"', cell)}
        got = {w: n for v, w in words.items() if (n := sum(c["kind"] == k and c["verdict"][0] == v for c in checks.values()))}
        assert want == got, f"{k}: the overview says {want}, found {got}"
    print(f"{len(checks)} checks; every count equals the overview's")
    assert set(checks) == set(AREA_OF), sorted(set(checks) ^ set(AREA_OF))
    told = EXPLAIN["checks"]
    if missing := sorted(set(checks) - set(told)):
        raise SystemExit(f"no explanation in data/check_explanations.json for: {', '.join(missing)}")
    if stray := sorted((set(told) | set(DEPTH)) - set(checks)):
        raise SystemExit(f"data/check_explanations.json or check_depth.json explain checks that do not exist: {', '.join(stray)}")
    if unknown := sorted({w for e in told.values() for w in e["terms"]} - set(EXPLAIN["words"])):
        raise SystemExit(f"words without a meaning in data/check_explanations.json: {', '.join(unknown)}")
    linked = lambda i: i in TESTS or i in DEPTH or i in CRITERIA or "github.com/ncnielsen/roemer/" in ITEMS[i].get("result", "") + checks[i]["expected"] + checks[i]["marks"]
    if nameless := sorted(i for i, c in checks.items() if c["kind"] in ("exact", "self") and c["verdict"][0] == "pass" and not linked(i)):
        raise SystemExit(f"data/verification.json: passed checks with neither a test nor a link into the code repository: {', '.join(nameless)}")
    for a in DATA["areas"]:      # every paper that decides a check is in its page's list "Papers used"
        lines = "".join(re.findall(r'(?s)<h2 id="papers">.*?(?=<h2)', (LIVE / f"verification/papers-{AREA_PAGE[a['id']][0]}.html").read_text() if a["id"] != "checkpoints" else ""))
        for paper in {u for it in a["items"] for u in re.findall(r'href="(https://arxiv[^"]+)"', it.get("paper", ""))}:
            assert paper in lines, f"papers-{AREA_PAGE[a['id']][0]}.html: {paper} decides a check and is not among the papers used"
    if untold := sorted(i for i in checks if (i in DEPTH) == ("result" in ITEMS[i])):
        raise SystemExit(f"the full account of a check stands once, in check_depth.json or as its \"result\": {', '.join(untold)}")
    s = Site()
    s.build()
    for old in LIVE.glob("verification/*.html"):
        if re.match(r"(check|area|list)-", old.name):
            old.unlink()
    head, foot = live[:live.index("<main>")], live[live.index("</main>"):]
    # the same title on two pages: a check gets its area (then its kind) with it, a list the word "all checks"
    others = [re.search(r"<title>(.*?) — Verification — ", p.read_text())[1] for p in LIVE.glob("verification/*.html") if "<title>" in p.read_text() and " — Verification — " in p.read_text()]
    titles = {n: t for n, (t, _) in s.pages.items()}
    same = lambda t: list(titles.values()).count(t) + [html.unescape(o) for o in others].count(t) > 1
    for n in [n for n, t in titles.items() if same(t)]:
        t, c = titles[n], checks.get(n.removeprefix("check-")) if n.startswith("check-") else None
        titles[n] = (f'{t}: {c["area"]}' if t != c["area"] else f"{t}: the check") if c else f"{t}: all checks"
    for n in [n for n, t in titles.items() if n.startswith("check-") and same(t)]:
        titles[n] += f', {KINDS[checks[n.removeprefix("check-")]["kind"]].lower()}'
    if twice := sorted({t for t in titles.values() if same(t)}):
        raise SystemExit(f"the same title on several pages: {twice}")
    for name, (_, body) in s.pages.items():
        title = titles[name]
        h = re.sub(r"(?s)<title>.*?</title>", lambda _: f"<title>{esc(title)} — Verification — Numerical Solution</title>", head)
        h = re.sub(r'<meta name="description"[^>]*>', lambda _: f'<meta name="description" content="{esc(title)}: {"a check" if name.startswith("check-") else "checks"} of Roemer, with the criteria, the results and the verdicts.">', h)
        full, said = f"{esc(title)} — Verification — Numerical Solution", re.search(r'<meta name="description" content="([^"]*)"', h)[1]
        for a, b in (("title", full), ("description", said), ("url", f"https://numericalsolution.com/verification/{name}.html")):
            h = re.sub(rf'(<meta property="og:{a}" content=")[^"]*', lambda m: m[1] + b, h)
        h = re.sub(r'(<link rel="canonical" href=")[^"]*', rf"\g<1>https://numericalsolution.com/verification/{name}.html", h)
        (LIVE / "verification" / f"{name}.html").write_text(h + f'<main><a id="text" tabindex="-1"></a><div class="cp">{body}</div>' + foot)
    # a check that was joined with another keeps its old address ("also" in the data): it forwards
    for a in DATA["areas"]:
        n = 0
        for it in a["items"]:
            n = it.get("no", n + 1)
            for k in it.get("also", []):
                to, old = f'check-{a["id"]}-{n}.html', LIVE / "verification" / f'check-{a["id"]}-{k}.html'
                assert not old.exists(), old
                old.write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
	<meta charset="utf-8">
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<title>{it["title"]} — Numerical Solution</title>
	<meta name="robots" content="noindex, follow">
	<link rel="canonical" href="https://numericalsolution.com/verification/{to}">
	<meta http-equiv="refresh" content="0; url={to}">
	<link rel="icon" href="../img/ns/ns-mark.ico" sizes="any">
	<link rel="stylesheet" href="../assets/site.css">
</head>
<body>
<main class="wrap prose" style="padding:3rem 1.5rem">
	<h1>This page has moved</h1>
	<p>This check and <a href="{to}">{it["title"]}</a> are now one.</p>
</main>
</body>
</html>
''')
    print(f"{len(s.pages)} pages of checks and lists")


main()
