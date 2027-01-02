#!/usr/bin/env python3
"""Build the site from single sources, so that no piece of information is kept in two places.

    python3 -I build/build.py [--check]

Single sources:
  partials/head.html, header.html, footer.html   the shared <head> links, navigation and footer
  data/facts.json      version and test counts (written by build/facts.py from the code repository), and the headline
                       results quoted on several pages (binary_*: kept by hand; facts.py leaves them alone);
                       used as {{key}} in data entries and <!-- gen:fact:key --> in pages
  data-check="ID:verdict"  on a typed sentence that states the verdict of a check: the build stops when data/verification.json says otherwise
                       "quoted": speeds and memory quoted in more than one place, once each with version, date and hardware ({{quoted_NAME}}, {{quoted_NAME_when}})
  data/verification.json   the Verification page's sections by area and the Overview's table by physics area
                           (each row: "kind" for the counts on Home, About and Verification; with a paper also "judged", see KIND and JUDGED)
  data/capabilities.json   what the software does: Features tab (table), Comparison (short), Home (cards)
  data/roadmap.json    the roadmap steps and their status (Roadmap table, Software status)
  data/news.json       news and history (Home: latest three; Roadmap: the history)
  ../tensor/CHANGELOG.md   releases (Software pages)
  ../tensor/benchmarks/release_records/<version>.json   the test record of each release: one page each, written whole to
                       verification/releases/<version>.html, and the overview on the Releases page. Another folder:
                       RELEASE_RECORDS=/path/to/release_records. Without the folder both stay as they are.
  ../tensor/gpu/devices.json   supported and tested GPUs (Software pages; every card's Z4c ns per point)
  ../tensor/context_ai_assisted_development/08_documentation/scaling_matrix.json   which evolver runs at which level of scaling
                       and the work that is still missing, by version (both Scalability overview). Another file: SCALING_MATRIX=/path/to/file.
                       Without the file both stay as they are.
  data/scaling_levels.json the five levels of scaling: definitions, status and the columns of scaling_matrix.json each one holds
  data/measurements.json   the Measurements pages: per-card numbers beyond devices.json, and one entry per run of the
                       problems Roemer was verified against (the overview's two tables are drawn from the same data)

In the pages, generated parts sit between <!-- gen:NAME --> and <!-- /gen:NAME --> and are
rewritten on every build; everything else is hand-written. --check rewrites nothing and exits 1
if a page is out of date. Standard library only.
"""
import html as htmlmod
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = os.environ.get("CODE_REPO") or os.path.join(os.path.dirname(ROOT), "tensor")  # CODE_REPO: a preview from another worktree (deploy.sh)
RECORDS = os.environ.get("RELEASE_RECORDS") or os.path.join(CODE, "benchmarks", "release_records")

MATRIX = os.environ.get("SCALING_MATRIX") or os.path.join(CODE, "context_ai_assisted_development", "08_documentation", "scaling_matrix.json")

NAV = {"index.html": "Home", "animations.html": "Home", "software.html": "Software", "get-started.html": "Software", "features.html": "Software", "comparison.html": "Software",
       "releases.html": "Software", "licence.html": "Software", "verification.html": "Verification", "scalability.html": "Scalability", "performance.html": "Performance",
       "research.html": "Research", "roadmap.html": "Roadmap", "about.html": "About"}
LABELS = ["Home", "Software", "GPUs", "Docs", "Verification", "Scalability", "Performance", "Research", "Roadmap", "About"]

# the sub-navigation of the Verification, Scalability and Performance sections (like the Software tab's)
SUBNAV = {
    "verification": ("Verification", [      # the overview and the five ways of verifying (decision D169)
        ("verification.html", "Overview"), ("verification/exact-solutions.html", "Exact solutions"), ("verification/published-papers.html", "Published papers"),
        ("verification/other-codes.html", "Other codes"), ("verification/regression-tests.html", "Regression tests"), ("verification/release-tests.html", "Release tests")]),
    "scalability": ("Scalability", [        # the five levels of scaling: how a run can grow
        ("scalability.html", "Overview"), ("scalability/processor.html", "CPU compute"), ("scalability/gpus.html", "Hardware acceleration"),
        ("scalability/ram-expansion.html", "RAM expansion"), ("scalability/cluster.html", "Distributed cluster"), ("scalability/multi-gpu.html", "Domain decomposition")]),
    "performance": ("Performance", [        # the same five levels, measured
        ("performance.html", "Overview"), ("performance/processor.html", "CPU compute"), ("performance/graphics-card.html", "Hardware acceleration"),
        ("performance/ram-expansion.html", "RAM expansion"), ("performance/cluster.html", "Distributed cluster"), ("performance/domain-decomposition.html", "Domain decomposition"),
        ("performance/measurements.html", "All recorded runs"), ("performance/black-holes-0.004.html", "Black holes at 0.004&nbsp;M")]),
}

# research projects and reproductions have names, not numbers (D48): wherever an old text still says "Study N", the build names it
STUDY_NAMES = {2: "the unstable-star collapse", 3: "the orbiting black-hole binary", 4: "the binary neutron-star merger",
               5: "the magnetised merger", 6: "the scalar-induced waves", 8: "moving excision"}
CURRENT = {"page": ""}

# the ways of verifying: the kind of a check (data/verification.json) and the page of the way; the sub pages of the first two are one per area of physics
WAYS = {"exact": "exact-solutions", "paper": "published-papers", "code": "other-codes"}
SUB = {"exact": "exact-", "paper": "papers-"}
# where a check of the kind "self" stands ("place" in the data): regression tests, and the pages of the release tests
PLACES = {"regression": "regression-tests", "equivalence": "computational-equivalence", "checkpoints": "checkpoints"}


def area_slug(page):
    """The name of an area in addresses, from the address of one of its pages: verification/papers-black-holes.html#head-on -> black-holes."""
    return re.sub(r"^(papers|exact)-", "", page.split("#")[0].rsplit("/", 1)[-1].removesuffix(".html"))


def way_tab(page):
    """The tab of the Verification section a sub page belongs to."""
    if not page.startswith("verification/") or page in (h for h, _ in SUBNAV["verification"][1]):
        return None
    name = page.removeprefix("verification/")
    for start, tab in (("exact-", "exact-solutions"), ("papers-", "published-papers"), ("computational-equivalence", "release-tests"), ("several-cards", "release-tests"), ("checkpoints", "release-tests"), ("releases/", "release-tests")):
        if name.startswith(start):
            return f"verification/{tab}.html"
    return "verification.html"


def section(p):
    """The top menu item a page belongs to."""
    if p in NAV:
        return NAV[p]
    if p.replace(os.sep, "/") == "scalability/gpus.html":  # it has a menu item of its own
        return "GPUs"
    for prefix, label in (("verification", "Verification"), ("scalability", "Scalability"), ("performance", "Performance"), ("research", "Research")):
        if p.startswith(prefix):
            return label
    return None


# the changelog of published releases keeps its words; the site says computationally equivalent for "bit for bit"
EQUIVALENT = [("is the same bit for bit", "gives computationally equivalent results"), ("are the same bit for bit", "give computationally equivalent results"),
              ("every result the same bit for bit", "every result computationally equivalent"), ("is bit for bit 0.8.1's", "is computationally equivalent to 0.8.1's"),
              ("with the same results bit for bit", "with computationally equivalent results"), ("equal to the processor bit for bit", "computationally equivalent to the processor"),
              ("tested bit for bit", "tested for computational equivalence"), ("bit for bit", "with computationally equivalent results")]


def unnumber(s):
    for old, new in EQUIVALENT:
        s = s.replace(old, new)
    s = re.sub(r" \(Study \d\)", "", s)
    return re.sub(r"Study (\d)", lambda m: STUDY_NAMES[int(m.group(1))], s)


def load(name):
    with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
        return json.load(f)


def partial(name):
    with open(os.path.join(ROOT, "partials", name), encoding="utf-8") as f:
        return f.read().rstrip("\n")


def pages():
    out = []
    for d, _, files in os.walk(ROOT):
        rel = os.path.relpath(d, ROOT)
        if rel.split(os.sep)[0] in (".git", "docs", "build", "partials", "data", "papers", "img", "assets", "key", "logo", "zohoverify"):
            continue
        for f in files:
            if f.endswith(".html") and f != "error.html":      # (a copy of 404.html, made by deploy.sh)
                p = os.path.normpath(os.path.join(rel, f))
                with open(os.path.join(ROOT, p), encoding="utf-8") as fh:
                    if 'http-equiv="refresh"' in fh.read():
                        continue  # redirect stubs have no header or footer
                out.append(p)
    return sorted(out)


def md_inline(s):
    s = htmlmod.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"(?<![*\w])\*([^*\s][^*]*)\*(?![*\w])", r"<em>\1</em>", s)


def releases(limit=3):
    """From CHANGELOG.md: the latest `limit` released versions ('## [x] — date') with their first paragraph
    (the summary; a section starting with a heading has none and is skipped)."""
    text = open(os.path.join(CODE, "CHANGELOG.md"), encoding="utf-8").read()
    items = []
    for m in re.finditer(r"^## \[([^\]]+)\](?: — (\S+))?\n\n(?!#)(.+?)\n\n", text, re.M | re.S):
        # the summary ends where a list starts, even without a blank line before it
        ver, date, para = m.group(1), m.group(2), " ".join(re.split(r"\n\s*[-*] ", m.group(3))[0].split())
        if ver == "Unreleased" or not date or para.startswith("#"):
            continue
        items.append(f"<li><strong>{ver}, {date}:</strong> {unnumber(md_inline(para))}</li>")
    return "<ul>\n" + "\n".join(items if limit is None else items[:limit]) + "\n</ul>"


def gpu_models_tested():
    rows = json.load(open(os.path.join(CODE, "gpu", "devices.json"), encoding="utf-8"))["devices"]
    return sum(1 for d in rows if d["status"] == "tested")


def research_short(short):
    """The four lines that open a research project: on its page and on its card."""
    return '<dl class="four">' + "".join(f"<dt>{name}</dt><dd>{short[key]}</dd>" for key, name in (
        ("question", "Question"), ("answer", "Answer today"), ("sure", "How sure"), ("next", "Next"))) + "</dl>"


def research_summary(folder):
    return research_short(next(st for st in load("studies.json")["studies"] if st["href"] == f"research/{folder}/index.html")["short"])


def research_cards():
    """From data/studies.json: one card per research project with its tags, and filter buttons per tag group (a small script
    shows the projects carrying every selected tag; without JavaScript all cards show). The filter, its explanation
    and its script appear only from FILTER_FROM projects on: with a handful of projects the tags on the cards suffice."""
    FILTER_FROM = 12
    d = load("studies.json")
    used = {t for st in d["studies"] for t in st["tags"]}
    slug = lambda t: re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    groups = ""
    for g in d["tag_groups"]:
        tags = [t for t in g["tags"] if t in used]
        if tags:
            groups += f'<div class="tag-group" data-group="{slug(g["group"])}"><span class="tag-group-name">{g["group"]}</span>' + "".join(
                f'<button type="button" class="tag" data-tag="{slug(t)}" aria-pressed="false">{t}</button>' for t in tags) + "</div>\n"
    filt = ('<p class="section-intro">Each research project carries tags for its field, matter, methods, hardware and status. Choose tags to narrow the list: '
            'several tags in one group show projects with any of them, tags in different groups those with all.</p>\n'
            '<div class="tag-filter" hidden>\n<div class="tag-filter-head"><strong>Filter by tag</strong>'
            '<button type="button" class="tag-clear" hidden>Clear</button><span id="tag-count"></span></div>\n' + groups + '</div>\n')
    cards = ""
    for st in d["studies"]:
        tl = " ".join(slug(t) for t in st["tags"])
        chips = '<span class="chips-label">Tags</span>' + "".join(f'<span class="chip">{t}</span>' for t in st["tags"])
        cards += (f'\t<a class="card" href="{st["href"]}" data-tags="{tl}"><span class="kicker">{st["field"][0].upper() + st["field"][1:]}</span>'
                  f'<h3>{st["title"]}</h3>{research_short(st["short"])}'
                  f'<p class="chips">{chips}</p><span class="more">Read about the project &rarr;</span></a>\n')
    script = """<script>
(function () {
  var box = document.querySelector('.tag-filter'); if (!box) return; box.hidden = false;
  var cards = Array.prototype.slice.call(document.querySelectorAll('.cards.research a.card'));
  var count = document.getElementById('tag-count');
  var clear = box.querySelector('.tag-clear');
  // within a group any selected tag matches (OR), across groups every group must match (AND)
  function apply() {
    var groups = Array.prototype.slice.call(box.querySelectorAll('.tag-group')).map(function (g) {
      return Array.prototype.slice.call(g.querySelectorAll('button[aria-pressed="true"]')).map(function (b) { return b.dataset.tag; });
    }).filter(function (sel) { return sel.length; });
    var shown = 0;
    cards.forEach(function (c) {
      var tags = c.dataset.tags.split(' ');
      var ok = groups.every(function (sel) { return sel.some(function (t) { return tags.indexOf(t) >= 0; }); });
      c.hidden = !ok; if (ok) shown++;
    });
    count.textContent = groups.length ? shown + ' of ' + cards.length + ' research projects' : '';
    clear.hidden = !groups.length;
  }
  box.addEventListener('click', function (e) {
    if (e.target.closest('.tag-clear')) {
      box.querySelectorAll('button.tag').forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
      apply(); return;
    }
    var b = e.target.closest('button.tag'); if (!b) return;
    b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') === 'true' ? 'false' : 'true'); apply();
  });
})();
</script>"""
    if len(d["studies"]) < FILTER_FROM:
        return '<div class="cards two research">\n' + cards + "</div>"
    return filt + '<div class="cards two research">\n' + cards + "</div>\n" + script


def animations():
    """The gallery behind the front page: one still per animation, linked to its place on the study's page (data/animations.json)."""
    groups, listed = load("animations.json"), set()
    out = []
    for g in groups:
        out.append(f'<h2>{g["heading"]}</h2>\n<div class="gallery">')
        for f in g["films"]:
            page = open(os.path.join(ROOT, f["page"]), encoding="utf-8").read()
            fig = re.search(rf'<figure class="film" id="{f["id"]}">.*?</figure>', page, flags=re.S)
            assert fig and f'/{f["film"]}"' in fig.group(0), f'{f["page"]}#{f["id"]} does not show {f["film"]}'
            assert os.path.exists(os.path.join(ROOT, f["still"])), f["still"]
            listed.add(f["film"])
            out.append(f'<a class="still" href="{f["page"]}#{f["id"]}"><img src="{f["still"]}" alt="" loading="lazy"><span class="name">{f["title"]}</span>'
                       f'<span class="what">{f["text"]}</span><span class="study">Watch it: {f["study"]} &rarr;</span></a>')
        out.append("</div>")
    shown = set()  # an animation on any page must be in the gallery
    for p in pages():
        shown |= {os.path.basename(x) for x in re.findall(r'<source src="([^"]+\.mp4)"', open(os.path.join(ROOT, p), encoding="utf-8").read())}
    assert shown == listed, f"data/animations.json and the pages differ: {sorted(shown ^ listed)}"
    return "\n".join(out)


def limits(c):
    """What an area cannot do yet: after what it can, in smaller print (decision D168)."""
    return f'<p class="limits">{c["limits"]}</p>' if c.get("limits") else ""


def capabilities():
    """From data/capabilities.json: what the software does, by area, since which version, and what is next."""
    caps = load("capabilities.json")
    rows = "".join(f'<tr><td><strong>{c["area"]}</strong></td><td>{c["now"]}{limits(c)}</td><td>{c["since"]}</td><td>{c["next"]}</td></tr>\n' for c in caps)
    return ('<div class="table-responsive">\n<table class="data caps">\n<thead><tr><th style="width:120px">Area</th><th>What it does</th>'
            '<th style="width:110px">Since</th><th style="width:220px">Next (<a href="roadmap.html">roadmap</a>)</th></tr></thead>\n<tbody>\n' + rows + "</tbody>\n</table>\n</div>")


def comparison():
    """From data/comparison.json, this software's cells from data/capabilities.json ("cap:<area>")."""
    caps = {c["area"]: c["short"] for c in load("capabilities.json")}
    cmp = load("comparison.json")
    head = "<thead><tr><th></th><th style=\"min-width:11.5rem\">This software</th>" + "".join(f"<th>{c}</th>" for c in cmp["codes"]) + "</tr></thead>"
    body = ""
    for r in cmp["rows"]:
        ours = caps[r["ours"][4:]] if r["ours"].startswith("cap:") else r["ours"].replace("{{gpu_models_tested}}", str(gpu_models_tested()))
        body += f'<tr><td>{r["row"]}</td><td>{ours}</td>' + "".join(f"<td>{o}</td>" for o in r["others"]) + "</tr>\n"
    return '<div class="table-responsive">\n<table class="data">\n' + head + "\n<tbody>\n" + body + "</tbody>\n</table>\n</div>"


def devices():
    """From gpu/devices.json in the code repository: the GPU support tables, one per category; which version's tests each
    tested card ran, and when, from data/measurements.json ("tested")."""
    rows = json.load(open(os.path.join(CODE, "gpu", "devices.json"), encoding="utf-8"))["devices"]
    cards = {c["devices"]: c for c in measured_cards()}
    pill = {"expected": ("todo", "Expected to work"), "planned": ("todo", "Planned"), "no": ("todo", "Not supported")}
    cats = [("consumer", "Consumer cards"), ("workstation", "Workstation cards"), ("datacentre", "Data-centre cards"), ("unsupported", "Not supported")]
    current = [c for c in cards.values() if c["x"]["tested"].get("current")]
    survey = [c for c in cards.values() if c["x"]["tested"].get("survey")]
    labels = ['<div class="callout" id="labels">\n<p><strong>What the labels mean.</strong> Every card listed as tested gave results computationally equivalent to the processor&rsquo;s in every test it ran. '
           'The note below the label says whether that was the full suite or the basic tests:</p>\n<ul>\n'
           + "".join(f'<li><strong>{c["devices"]}:</strong> the full suite of {c["x"]["tested"]["code"]}, {c["x"]["tested"]["tests"]} tests{f", and {c['x']['tested']['golden']} <a href=\"verification/regression-tests.html#regression\">regression tests</a>" if "golden" in c["x"]["tested"] else ""} ({c["x"]["tested"]["date"]}).'
                     + (' The only card that has run a current suite.' if len(current) == 1 else '') + '</li>\n' for c in current)
           + (f'<li><strong>Basic tests of 0.17.1 ({len(survey)} rented cards, 29 December 2026):</strong> 30 tests chosen from the full suite, which cover black holes, stars with magnetic fields and neutrinos, cosmology and the other '
              'theories of gravity, and all 23 <a href="verification/regression-tests.html#regression">regression tests</a>. The 30 tests passed on every card. On the AMD Instinct MI350X all 23 regression tests gave exactly the values that our own computer had stored. On the NVIDIA cards 18 did, and in the other five each card gave exactly the values of '
              f'the processor in one of the rented computers. The cause is the system&rsquo;s mathematics library, which is older on those computers: with that version our own processor gives the same values too. <a href="{GH}benchmarks/results/gpu_devices/survey_0.17.1_20261229/README.md">The record of the survey</a> has each card&rsquo;s results.</li>\n' if survey else '')
           + '<li><strong>Basic tests of earlier versions (the NVIDIA cards that were not for rent on 29 December):</strong> the 13 to 20 tests that existed on 12 and 13 December 2026. They cover the equations on one grid; '
           'from 15 tests also a star on one grid; from 19 also refined grids for black holes. The RTX 4090 runs today&rsquo;s whole suite through the same compiler, so the newer parts are expected to work on them too.</li>\n'
           '<li><strong>Basic tests of an earlier version (AMD Instinct MI300X):</strong> last run on 12 December 2026. The Radeon RX 9070 XT runs today&rsquo;s whole suite through the same compiler, but for another architecture, '
           'so run the tests on your card first.</li>\n</ul>\n</div>']
    # the cards that the warning below the table is about say so in their row, as long as that warning stands on the page
    warned = 'id="rtx-50"' in open(os.path.join(ROOT, "scalability", "gpus.html"), encoding="utf-8").read()
    out, body, jumps = [], "", []
    for key, title in cats:
        rs = sorted((d for d in rows if d.get("category") == key), key=lambda d: d.get("z4c_ns", 1e9))  # the tested ones first, fastest first
        if rs:
            n = sum(d["status"] == "tested" for d in rs)
            body += f'<tr class="group" id="{key}"><td colspan="5">{title}{f" <small>{n} models tested</small>" if n else ""}</td></tr>\n'
            jumps.append(f'<a href="#{key}">{title}</a>')
        for d in rs:
            more = [("Architecture", d["arch"]), ("Backend", d["backend"]), ("System", d["os"])]
            if d["status"] == "tested":
                c = cards[d["devices"]]
                x, t = c["x"], c["x"]["tested"]
                # green for every card that passed its tests; the note below it says whether these were the full suite or the basic tests (the Author, 29 December 2026)
                code = t["code"].replace("Roemer ", "")
                status = (f'<span class="pill done">Tested {"" if code.startswith("between") else "with "}{code}</span>'
                          f'<br><small>{"Full suite" if t.get("current") else "Basic tests"}</small>')
                if warned and "sm_120" in d["arch"]:
                    status += '<br><small><a href="#rtx-50">Not for neutron stars</a></small>'
                version = (f'Roemer {t["code"]}, {t["tests"]}&nbsp;tests{f" and {t['golden']}&nbsp;regression tests" if "golden" in t else ""}, {t.get("date", c["date"]).replace(" ", "&nbsp;")}')
                note = c["rest"][:1].upper() + c["rest"][1:] + "." if c["rest"] else ""
                if t.get("current") and "Windows" in d["os"]:
                    note += " Under Windows 11: the tests of 11 December 2026."
                more += [("Wave equation", f'{x["gp2_ns"]:.2f}&nbsp;ns per point' if "gp2_ns" in x else "not recorded"),
                         ("Speed measured", c["date"]), ("Own or rented", ("rented" if c["rented"] else "own") + (f', {x["price"]}' if x.get("price") else "")),
                         *([] if t.get("survey") else [("GPU tests, time", x.get("suite", "not recorded"))]), ("Note", note),
                         *([("A whole step", f'{x["whole_step_s"]:.2f}&nbsp;s for two black holes on four levels of 65&sup3; points')] if "whole_step_s" in x else []),
                         *([("Measured before", f'{x["december"]["z4c_ns"]:.1f}&nbsp;ns per point, Roemer {x["december"]["code"]}{f", {x['december']['tests']}&nbsp;tests" if x["december"].get("tests") else ""} ({src_link(x["december"]["source"], "record")})')] if "december" in x else []),
                         ("Other", "".join(f'<li>{o["text"]} ({src_link(o["source"], "source")})</li>' for o in x.get("other", []))),
                         ("Record", src_link(x["source"]) if "source" in x else "")]
                speed, memory = f'{d["z4c_ns"]:.1f}<span class="u">&nbsp;ns</span>' + (f'<br><small>0.17:&nbsp;{x["z4c_ns_017"]:.1f}</small>' if "z4c_ns_017" in x else f'<br><small>before:&nbsp;{x["december"]["z4c_ns"]:.1f}</small>' if "december" in x else ""), x.get("memory", "not recorded")
            else:
                status, version, speed, memory = f'<span class="pill {pill[d["status"]][0]}">{pill[d["status"]][1]}</span>', *['<span class="wide">&mdash;</span>'] * 3
                if d["status"] == "no":
                    version = d["note"]  # the reason stands in the open table (the Author, 29 December 2026)
                else:
                    more.append(("Note", d["note"]))
            body += line(f'<strong>{d["vendor"]} {d["devices"]}</strong>', more, status, version, speed, memory)
    # the cards first, what the labels mean after them (the Author, 31 December 2026)
    out.append(f'<p>{len(cards)} card models are tested. Each gave results computationally equivalent to the processor&rsquo;s in every test it ran. <a href="#labels">What the labels mean</a> is explained below the table.</p>')
    out.append(f'<p class="jumps">{"".join(jumps)}</p>')
    out.append(lines_table(("Card", "Status", "Tested with", "Z4c, ns per point", "Memory"), body, "gpu-list"))
    out += labels
    out.append(f'<p class="small">{len(cards)} models tested: {len(current)} with a full suite, {len(survey)} with the basic tests of release 0.17.1 and {len(cards) - len(current) - len(survey)} with those of December 2026; within each category the fastest first. A card&rsquo;s name opens its other numbers and their record. '
               '&ldquo;Z4c, ns per point&rdquo; is the Einstein right-hand side on a 149&sup3; grid (test GP4), in nanoseconds per grid point and right-hand side: lower is faster. The RTX 4090 and the cards labelled with 0.17.1 were measured on 29 December 2026 with that release, the others from 11 to 13 December with versions 0.2 to 0.6, so compare only cards measured with the same version. &ldquo;Before&rdquo; is the same card in the measurements of 11 to 13 December. '
               f'&ldquo;0.17&rdquo;, for the RX 9070 XT, is the same with the kernels of release 0.17, on 129&sup3; and 193&sup3; points, <a href="{GH}context_ai_assisted_development/08_documentation/rebuild_equations_card.md">measured on 27 December 2026</a>. '
               'The wave equation is the scalar one on a 256&sup3; grid (GP2). &ldquo;GPU tests, time&rdquo; is the whole GPU test suite of that day, with its number of tests. '
               'What sets the speed on an RTX 4090 is its throughput in double precision, not its memory (same record). Most consumer and workstation cards compute much slower in double than in single precision, so look at that number first; on data-centre cards with full double precision the speed of the memory matters more. &ldquo;Expected to work&rdquo;: the same backend and architecture as tested cards. '
               f'Sources: {src_link("gpu/devices.json", "gpu/devices.json")} in the repository, <a href="{GH}benchmarks/results/gpu_devices/survey_0.17.1_20261229/README.md">the survey of 29 December 2026</a>, <a href="{GH}benchmarks/results/gpu_devices/runpod_survey_20261212.md">that of 12 December</a> and each card&rsquo;s record.</p>')
    return "\n".join(out)


GH = "https://github.com/ncnielsen/roemer/blob/main/"
DEVICE = {"gpu": "GPU", "cpu": "CPU", "both": "CPU and GPU"}


def measured_cards():
    """The tested cards of gpu/devices.json joined with data/measurements.json "gpus" (keyed by the same names; a key
    that names no tested card is an error, so the two sources cannot drift apart unnoticed)."""
    rows = [d for d in json.load(open(os.path.join(CODE, "gpu", "devices.json"), encoding="utf-8"))["devices"] if d["status"] == "tested"]
    extra = load("measurements.json")["gpus"]
    names = {d["devices"] for d in rows}
    assert set(extra) <= names, f"measurements.json gpus: not a tested card in gpu/devices.json: {sorted(set(extra) - names)}"
    out = []
    for d in rows:
        note = d["note"]
        m = re.match(r"(\d+ \w+ \d{4})[,;]?\s*(.*)", note)
        date, rest = (m.group(1), m.group(2)) if m else ("not recorded", note)
        rented = rest.startswith("rented")
        rest = re.sub(r"^rented( \(RunPod\))?[;,]?\s*", "", rest)
        out.append(dict(d, date=date, rented=rented, rest=rest, x=extra.get(d["devices"], {})))
    return out


def line(name, more, *cells):
    """One row of a five-column table: the name opens the row's other numbers (more: label, text; empty ones are left out)."""
    dl = "".join(f"<dt>{k}</dt><dd>{'<ul>' + v + '</ul>' if v.startswith('<li>') else v}</dd>" for k, v in more if v)
    r = [""] * (len(cells) - 2) + [' class="r"'] * 2
    return (f"<tr><td><details><summary>{name}</summary><dl>{dl}</dl></details></td>"
            + "".join(f"<td{c}>{x}</td>" for c, x in zip(r, cells)) + "</tr>\n")


def lines_table(heads, body, cls):
    """A five-column table that a narrow screen shows as three short lines per row (assets/site.css, table.lines)."""
    return (f'<table class="data compact lines {cls}">\n<thead><tr>'
            + "".join(f'<th scope="col"{" class=\"r\"" if i > 2 else ""}>{h}</th>' for i, h in enumerate(heads)) + "</tr></thead>\n<tbody>\n" + body + "</tbody>\n</table>")


def src_link(path, label=None):
    return f'<a href="{GH}{path}">{label or path.rsplit("/", 1)[-1]}</a>'


def seconds(s, approx=False):
    """A wall time as hours, minutes and seconds ('2 h 05 min 03 s'); 'about' when the record gives it only to the minute
    or the tenth of an hour (then without seconds)."""
    t = round(s / 60) * 60 if approx else round(s)
    h, m, sec = t // 3600, t % 3600 // 60, t % 60
    parts = ([f"{h}&nbsp;h"] if h else []) + ([f"{m:02d}&nbsp;min" if h else f"{m}&nbsp;min"] if h or m else []) + \
            ([] if approx else [f"{sec:02d}&nbsp;s" if (h or m) else f"{sec}&nbsp;s"])
    return ("about " if approx else "") + "&nbsp;".join(parts)


def run_cells(r):
    """Simulated time, wall time and seconds per unit of simulated time of one run of data/measurements.json."""
    unit = f'&nbsp;{r["t_unit"]}' if r.get("t_unit") else ""
    sim = r.get("sim_text") or (f't = {r["t_sim"]:g}{unit}' if r.get("t_sim") is not None else "not recorded")
    if r.get("wall_text"):
        wall = r["wall_text"] if "under way" in r["wall_text"] else r["wall_text"].replace(" ", "&nbsp;")
    else:
        wall = seconds(r["wall_s"], r.get("wall_approx", False)) if r.get("wall_s") is not None else "not recorded"
    per = (f'{r["wall_s"] / r["t_sim"]:.3g}&nbsp;s' if r.get("wall_s") and r.get("t_sim") and "under way" not in r.get("wall_text", "")
           else "&mdash;")
    return sim, wall, per


def measurement_runs(d):
    """The runs of data/measurements.json, and after them the release integration test's of every release from 0.13 on, from its test
    record (the case's time, with its measurements); the newest one's R1 binary is then the run the overview shows."""
    names = {v["name"] for v in scaling_levels()}
    assert {r["level"] for r in d["runs"]} <= names, "measurements.json: a scaling level that data/scaling_levels.json does not name"
    runs, new = list(d["runs"]), []
    for v, rec in sorted((release_records() or {}).items(), key=lambda x: [int(n) for n in x[0].split(".")]):
        if [int(n) for n in v.split(".")] < [0, 13]:
            continue
        test = next((s for s in rec["suites"] if s.get("cases")), None)
        for c in test["cases"] if test else []:
            name, grid, t, unit = CASE_RUNS[c["name"]]
            new.append({"problem": "release", "run": f"{v}: {name}", "hardware": test["hardware"].get("card", "card not named in the log").replace("NVIDIA GeForce ", "") + " (own)",
                        "device": "gpu", "level": "Hardware acceleration", "grid": grid, "t_sim": t, "t_unit": unit, **({"sim_text": "to t = 2&pi;"} if c["name"] == "sigw" else {}),
                        "wall_s": c["wall_time_s"], "cost": "none (own card)", "date": "release of " + re.sub(r"(\w{3})\w*( \d{4})", r"\1\2", day(rec["released"])),
                        "source": f"benchmarks/release_records/{v}.json", "where": f"test record {v}", "note": "with the measurements on its output"})
    if new:
        runs = [{k: x for k, x in r.items() if k != "main"} if r["problem"] == "release" else r for r in runs]
        next(r for r in reversed(new) if "R1 binary" in r["run"])["main"] = True
    return runs + new


def run_row(r, name=None):
    sim, wall, per = run_cells(r)
    note = f'<br><small>{r["note"]}</small>' if r.get("note") else ""
    more = [("Scaling level", r["level"]), ("Simulated time", sim), ("Per unit of simulated time", per), ("Date", r["date"]), ("Source", src_link(r["source"], r.get("where")))]
    return line((name or r["run"]) + note, more, f'<strong>{DEVICE[r["device"]]}:</strong> {r["hardware"]}', r.get("grid") or "not recorded", wall, r["cost"])


RUN_HEADS = ("Run", "Hardware", "Grid", "Wall time", "Cost")
RUN_NOTE = ('<p class="small">A run&rsquo;s name opens its other numbers. Every number is copied from the record named there (in the code repository on GitHub); nothing is estimated, and a figure no record '
            'gives is marked &ldquo;not recorded&rdquo;. The time per unit of simulated time is the wall time divided by the simulated time. Units of simulated time: M, the total mass of the black holes; '
            'M&#8857;, the solar mass in geometric units (1&nbsp;M&#8857; = 4.93&nbsp;&micro;s); no unit, the code&rsquo;s own. Scaling level: one of the '
            '<a href="{{root}}scalability.html#levels">five levels of scaling</a>.</p>')


def run_release(r):
    """The release a run of the release integration test belongs to: its name begins with the version."""
    return r["run"].split(":", 1)[0]


def measured_areas(d):
    """The pages of measured runs, one per area of Verification that has any: (area, its problems, address)."""
    out = []
    for a in load("verification.json")["areas"]:
        ps = [p for p in d["problems"] if area_slug(p["page"]) == area_slug(a["page"])]
        if ps:
            out.append((a, ps, f"performance/measurements/{area_slug(a['page'])}.html"))
    placed = [p["id"] for _, ps, _ in out for p in ps]
    assert sorted(placed + ["release"]) == sorted(p["id"] for p in d["problems"]), "measurements.json: a problem without a page"
    return out


def run_places(d, runs):
    """Where each problem's runs are: problem id -> address. The release integration test's are on each release's test record (the newest is given)."""
    places = {p["id"]: f"{path}#run-{p['id']}" for _, ps, path in measured_areas(d) for p in ps}
    newest = next(run_release(r) for r in reversed(runs) if r["problem"] == "release")
    return dict(places, release=f"verification/releases/{newest}.html#runs")


def runs_table(rs):
    """The runs of one problem. The benchmarks' names end in the resolution (", &rho; = 4 (whose settings)"): those are grouped by test."""
    split = [re.fullmatch(r"(.*), (&rho; = \d+) (\(.*\))", r["run"]) for r in rs]
    if not all(split):
        return lines_table(RUN_HEADS, "".join(run_row(r) for r in rs), "runs")
    groups = {}
    for r, m in zip(rs, split):
        groups.setdefault(f"{m[1]} <small>{m[3]}</small>", []).append((m[2], r))
    body = "".join(f'<tr class="group"><td colspan="5">{g}</td></tr>\n' + "".join(run_row(r, rho) for rho, r in sorted(x, key=lambda y: y[0])) for g, x in groups.items())
    return lines_table(RUN_HEADS, body, "runs")


def runs_of(n):
    return f"{n}&nbsp;run" + ("" if n == 1 else "s")


def measurements_area(i):
    """The body of one page of measured runs: a table per problem."""
    d = load("measurements.json")
    runs = measurement_runs(d)
    a, ps, _ = measured_areas(d)[i]
    n = sum(r["problem"] in [p["id"] for p in ps] for r in runs)
    out = [f'<div class="prose">\n<p>{runs_of(n)}. The Verification page on {a["title"][0].lower() + a["title"][1:]} tells <a href="{a["page"]}">what was compared, and how it came out</a>. '
           'Another page shows <a href="performance/measurements.html">all problems at a glance</a>.</p>'
           + ("\n<p><strong>On this page:</strong> " + " &middot; ".join(f'<a href="#run-{p["id"]}">{p["name"]}</a>' for p in ps) + "</p>" if len(ps) > 1 else "") + "\n</div>"]
    for p in ps:
        rs = [r for r in runs if r["problem"] == p["id"]]
        assert rs, p["id"]
        out.append(f'<h2 id="run-{p["id"]}">{p["name"]}</h2>\n<p class="small">{p["paper"]} &middot; {runs_of(len(rs))} &middot; <a href="{p["page"]}">the comparison</a></p>\n' + runs_table(rs))
    return "\n".join(out) + "\n" + RUN_NOTE.replace("{{root}}", "")


def release_runs(version):
    """The runs of one release's integration test, for its test record's page; empty when none was recorded."""
    rs = [dict(r, run=r["run"].split(": ", 1)[1]) for r in measurement_runs(load("measurements.json")) if r["problem"] == "release" and run_release(r) == version]
    if not rs:
        return ""
    alone = "" if any("release_records" in r["source"] for r in rs) else "<p>The time of each run alone; the times beside the quantities above also count the test&rsquo;s own work around the run.</p>\n"
    return ('\n<h3 id="runs">The runs and their times</h3>\n' + alone + lines_table(RUN_HEADS, "".join(run_row(r) for r in rs), "runs") + "\n"
            + RUN_NOTE.replace("{{root}}", "../../") + '\n<p><a href="../../performance/measurements.html">The other runs on record</a> are on a page of their own.</p>')


def measurements_pages():
    """Path and text of the pages of measured runs, one per area of physics; the shared parts are filled in by build()."""
    areas, out = measured_areas(load("measurements.json")), {}
    for i, (a, ps, path) in enumerate(areas):
        link = lambda k, cls, word: f'<a class="{cls}" href="{areas[k][2].rsplit("/", 1)[-1]}"><small>{word}</small>{areas[k][0]["title"]}</a>'
        prev = link(i - 1, "prev", "&larr; Previous") if i else '<a class="prev" href="../measurements.html"><small>&larr; Back</small>All recorded runs</a>'
        nxt = link(i + 1, "next", "Next &rarr;") if i + 1 < len(areas) else '<a class="next" href="../measurements.html"><small>Back &rarr;</small>All recorded runs</a>'
        out[path.replace("/", os.sep)] = f"""<!DOCTYPE html>
<html lang="en">
<head>
	<meta charset="utf-8">
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<title>{a["title"]}: measured runs — Performance — Numerical Solution</title>
	<meta name="description" content="The recorded runs of Roemer for {a["title"][0].lower() + a["title"][1:]}: hardware, grid, wall time and cost of each, with the record it comes from.">
	<meta name="robots" content="index, follow">
	<!-- gen:head --><!-- /gen:head -->
</head>
<body>
<header class="site-header"></header>
<main>
<section class="page-head">
	<div class="wrap">
		<div class="kicker">Performance</div>
		<h1>{a["title"]}</h1>
		<p class="lead">Every recorded run: on what hardware, how long it took and what it cost.</p>
	</div>
</section>
<!-- gen:subnav:performance --><!-- /gen:subnav:performance -->
<div class="wrap page-body">
	<div class="content">
<!-- gen:measurements_area:{i} --><!-- /gen:measurements_area:{i} -->
	</div>
</div>
<nav class="pager wrap" aria-label="Recorded runs by area">
	{prev}
	{nxt}
</nav>
</main>

<footer class="site-footer"></footer>

</body>
</html>
"""
    return out


def measurements_runs():
    """Measured performance: one line per problem, its main run, the number of its runs and the page that lists them. The ids
    run-<problem> are old addresses of the runs themselves: keep them."""
    d = load("measurements.json")
    runs = measurement_runs(d)
    places, body = run_places(d, runs), ""
    for p in d["problems"]:
        rs = [r for r in runs if r["problem"] == p["id"]]
        r = next(r for r in rs if r.get("main"))
        body += (f'<tr id="run-{p["id"]}"><td><a href="{places[p["id"]]}"><strong>{p["name"]}</strong></a></td><td>{DEVICE[r["device"]]}, {r["hardware"]}</td>'
                 f'<td>{r["run"]}</td><td class="r">{run_cells(r)[1]}</td><td class="r"><a href="{places[p["id"]]}">{runs_of(len(rs))}</a></td></tr>\n')
    versions = dict.fromkeys(run_release(r) for r in reversed(runs) if r["problem"] == "release")
    return (lines_table(("Problem", "Hardware", "Run shown", "Wall time", "Runs"), body, "problems") + "\n"
            f'<p class="small">{len(runs)} runs in all; the line shows each problem&rsquo;s finest or main timed run. The release integration test&rsquo;s runs are on each release&rsquo;s test record: '
            + ", ".join(f'<a href="verification/releases/{v}.html#runs">{v}</a>' for v in versions) + ".</p>")


def bh0004(part):
    """The tables of performance/black-holes-0.004.html, all from data/black_holes_0004.json: a new measurement is one edit there.
    Worked out here: seconds per M, ns per point and stage (four stages a step), the whole run (each phase's seconds per M times its
    length, only if every phase that lasts was measured) and its price."""
    d = load("black_holes_0004.json")
    layouts, rent = d["layouts"], d["rent"]["per_card_hour_usd"]
    usd = lambda x: f"${x:,.2f}" if x < 10 else f"${x:,.0f}"
    sig = lambda x: f"{x:.0f}" if x >= 100 else f"{x:.1f}"
    million = lambda n: f"{n / 1e6:.0f}" if n >= 1e7 else f"{n / 1e6:.1f}"
    table = lambda heads, rows: ('<div class="table-responsive">\n<table class="data">\n<thead><tr>' + "".join(f"<th>{h}</th>" for h in heads) + "</tr></thead>\n<tbody>\n"
                                 + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>\n" for r in rows) + "</tbody>\n</table>\n</div>")

    def per_m(lay, steps):
        assert len(steps) == len(lay["phases"]), "black_holes_0004.json: one time per phase (null if not measured)"
        return [None if s is None else s / lay["coarse_step_M"] for s in steps]

    def whole(lay, steps):
        """Seconds of 250 M, or None if a phase that lasts has no time (or the layout has no whole run)."""
        lasts = [p["lasts_M"] for p in lay["phases"]]
        if None in lasts or any(l and t is None for l, t in zip(lasts, per_m(lay, steps))):
            return None
        return sum(l * t for l, t in zip(lasts, per_m(lay, steps)) if l)

    def span(values, unit):
        v = [x for x in values if x is not None]
        lo, hi = sig(min(v)), sig(max(v))
        return (lo if lo == hi else f"{lo} to {hi}") + "&nbsp;" + unit

    if part == "layouts":
        rows = []
        for lay in layouts.values():
            n = [p["points"] for p in lay["phases"]]
            points = million(n[0]) if len(n) == 1 else f"{million(n[0])} to {million(n[-1])}"
            rows.append(f'<h3>{lay["name"]}</h3>\n<p>{lay["what"]}</p>\n<ul>\n<li><strong>What has 0.0039&nbsp;M:</strong> {lay["where"][0].lower() + lay["where"][1:]}</li>\n'
                        f'<li><strong>Points across a horizon:</strong> {lay["across"]}.</li>\n<li><strong>Points in all:</strong> {points}&nbsp;million.</li>\n'
                        f'<li><strong>Memory on the cards:</strong> {lay["memory"]}.</li>\n</ul>')
        return '<div class="prose">\n' + "\n".join(rows) + "\n</div>"
    if part == "covered":
        rows = []
        for r in d["covered"]["rows"]:
            m = [s / d["covered"]["coarse_step_M"] for s in r["step_s"]]
            price = lambda s: usd(s / 3600 * rent * r["n"])
            lo, hi = price(min(m)), price(max(m))
            if r["lasts_M"]:
                t = sum(a * b for a, b in zip(m, r["lasts_M"]))
                cost = f'{sum(r["lasts_M"])}&nbsp;M: about {t / 3600:.0f}&nbsp;h, {price(t)}'
            else:
                cost = "about " + (lo if lo == hi else f"{lo} to {hi}") + " per&nbsp;M"
            rows.append(f'<tr><td>{r["name"]}</td><td>{r["points"]} points</td><td>{r["cards"]}</td><td class="r">{span(m, "s per&nbsp;M")}</td><td class="r">{cost}</td></tr>\n')
        return lines_table(("Grid", "Points", "Cards", "Calculated time", "Calculated price"), "".join(rows), "bh0004")
    if part == "setups":
        body = ""
        for key, lay in layouts.items():
            body += f'<tr class="group"><td colspan="5"><strong>{lay["name"]}</strong></td></tr>\n'
            for r in (r for r in d["setups"] if r["layout"] == key):
                rented, steps, more = r["where"] == "rented", r["step_s"], []
                price = f'{usd(rent * r["n"])} an hour' if rented else "own card" + ("s" if r["n"] > 1 else "")
                if steps:
                    full = whole(lay, steps) if r.get("whole", True) else None  # "whole": false: single steps did not predict a known run there
                    ns = [None if s is None else s * 1e9 / 4 / p["point_steps"] for s, p in zip(steps, lay["phases"])]
                    more = [("Time per coarse step", span(steps, "s") + f' (a step is {lay["coarse_step_M"]:g}&nbsp;M)'), ("Time per point and stage", span(ns, "ns")),
                            ("Memory on each card", span(r["memory_gb"], "GB") if r.get("memory_gb") else "not recorded"), ("Date", r["date"]), ("Version", r["version"]),
                            ("Commit", f'<a href="https://github.com/ncnielsen/roemer/commit/{r["commit"]}">{r["commit"]}</a>'), ("Source", src_link(r["source"], "record of the runs"))]
                    pace, total = span(per_m(lay, steps), "s per&nbsp;M"), seconds(full, True) if full else r.get("full", "&mdash;")
                    if rented and full:
                        price = f'{usd(full / 3600 * rent * r["n"])} a run'
                    elif rented and lay["phases"][0]["lasts_M"] is None:
                        price = f'{usd(per_m(lay, steps)[0] / 3600 * rent * r["n"])} per&nbsp;M'
                elif r.get("status") == "no-fit":
                    pace, total, price = "&mdash;", "does not fit", "&mdash;"
                else:
                    pace, total = '<span class="wide">not measured yet</span>', "not measured yet"
                name = r["cards"] + (f'<br><small>{r["way"]}</small>' if r.get("way") else "")
                more.append(("Note", r.get("note")))
                if any(v for _, v in more):
                    body += line(name, more, r["where"], pace, total, price)
                else:
                    body += f'<tr><td>{name}</td><td>{r["where"]}</td><td>{pace}</td><td class="r">{total}</td><td class="r">{price}</td></tr>\n'
        return (lines_table(("Cards", "Own or rented", "Time per M", "Whole run, 250&nbsp;M (estimated)", "Price"), body, "bh0004") + "\n"
                f'<p class="small">Open a line for its time per step and per point, memory, date, version and commit. A step gets slower from the first phase to the last, hence two numbers. '
                f'Price: {d["rent"]["what"]}, ${rent:.2f} per card and hour, read on {d["rent"]["read"]}.</p>')
    if part == "phases":
        out = ""
        for key, lay in layouts.items():
            rs = [r for r in d["setups"] if r["layout"] == key and r["step_s"]]
            if rs:
                rows = [("none: one hole" if p["lasts_M"] is None else f'{p["merged"]} of {lay.get("levels_that_merge", len(lay["phases"]) - 1)}', "no fixed length" if p["lasts_M"] is None else f'{p["lasts_M"]}&nbsp;M' if p["lasts_M"] else "under 1&nbsp;M, not counted", million(p["points"]) + "&nbsp;million",
                         *(f'{sig(per_m(lay, r["step_s"])[i])}&nbsp;s' if r["step_s"][i] is not None else "does not fit" if r.get("full", "").endswith("does not fit") else "not measured yet" for r in rs))
                        for i, p in enumerate(lay["phases"])]
                out += f'<h3>{lay["name"]}: seconds per M{", phase by phase" if len(lay["phases"]) > 1 else ""}</h3>\n' + table(("Levels merged", "Lasts", "Points", *(r["cards"] + (f', {r["way"]}' if r.get("way") else "") for r in rs)), rows) + "\n"
        return out.rstrip("\n")
    if part == "two_computers":
        t = d["two_computers"]
        ns = lambda s, r: f'{sig(s)}&nbsp;s<br><small>{s * 1e9 / 4 / r["point_steps"]:.1f}&nbsp;ns per point and stage</small>'
        rows = [(r["name"], ns(r["alone_s"], r) if r["alone_s"] else r["alone_text"], ns(r["both_s"], r)) for r in t["runs"]]
        return (table(("Grid", "RTX 4090 alone, per step", "Both computers, per step"), rows) + "\n"
                f'<p class="small">{t["date"]}, version {t["version"]}, commit <a href="https://github.com/ncnielsen/roemer/commit/{t["commit"]}">{t["commit"]}</a>; {src_link(t["source"], "record")}. '
                "The first computer&rsquo;s processor was busy with other work, so the times are rough.</p>")
    if part == "predictions":
        rows = []
        for r in d["predictions"]["rows"]:
            lay = layouts[r["layout"]]
            full, m = whole(lay, r["step_s"]), per_m(lay, r["step_s"])
            cost = lambda s: usd(s / 3600 * rent * r["n"]) if r["rented"] else "own cards"
            real = next((x for x in d["setups"] if x["layout"] == r["layout"] and x["where"].startswith("own, two") and x["step_s"]), None)
            both = real and whole(lay, real["step_s"])
            rows.append((r["layout"], r["cards"], f"{full / 3600:.1f}&nbsp;h" if full else cost(m[0]) + " per&nbsp;M", f"{both / 3600:.1f}&nbsp;h" if both else "not measured yet"))
        return table(("Grid", "Cards", "Whole run, calculated before", "Whole run, from measured steps"), rows)
    raise KeyError(part)


def measurements_overview_problems():
    """Performance: the main runs of three telling problems (data/measurements.json, "main": true); the whole list is on performance/measurements.html."""
    d = load("measurements.json")
    runs = measurement_runs(d)
    places, body = run_places(d, runs), ""
    for key in ("r1", "bns", "sigw"):
        p = next(p for p in d["problems"] if p["id"] == key)
        r = next(r for r in runs if r["problem"] == key and r.get("main"))
        body += f'<li><a href="{places[key]}">{p["name"]}</a>: <strong>{run_cells(r)[1]}</strong> on {"" if r["hardware"][0].isdigit() else "one "}{r["hardware"]}; {r["grid"]}.</li>\n'
    return ("<ul>\n" + body + "</ul>\n"
            f'<p>There is a page with <a href="performance/measurements.html">all {len(d["problems"])} problems and their {len(runs)} runs</a>, with hardware, grid, wall time and cost.</p>')


def measurements_overview_gpus():
    """Performance: the range of the tested cards' Z4c speeds (gpu/devices.json); the cards' one table is on scalability/gpus.html."""
    cards = sorted(measured_cards(), key=lambda c: c["z4c_ns"])
    own = next(c for c in cards if c["x"]["tested"].get("current"))
    say = lambda c: f'{c["z4c_ns"]:.1f}&nbsp;ns on the {c["vendor"]} {c["devices"]}'
    new = [c for c in cards if "z4c_ns_017" in c["x"]]
    return (f'<p>One evaluation of Einstein&rsquo;s equations takes, per grid point, from {say(cards[0])} to {say(cards[-1])}; {say(own)}. Most cards were measured with release 0.17.1 on 29 December 2026, the others from 11 to 13 December with versions 0.2 to 0.6. '
            'With the kernels of release 0.17 it takes ' + " and ".join(f'{c["x"]["z4c_ns_017"]:.1f}&nbsp;ns on the {c["devices"]}' for c in new) + '. '
            f'The table of supported GPUs has <a href="scalability/gpus.html#devices">all {len(cards)} tested models</a>, with their speed, memory and the version tested.</p>')


PILL = {"Validated": "done", "Passed": "done", "Pass": "done", "Agrees": "done", "Tested": "wip", "Experimental": "wip", "Not judged": "todo",
        "Failed": "fail", "Partially passed": "plaus", "Not tested": "todo", "Planned": "planned", "Stage B": "wip", "Plausibility check": "plaus", "Tested, no mark": "tested"}


def on_main(since, facts):
    """True when `since` is a version newer than the released one (data/facts.json)."""
    released = tuple(int(x) for x in facts["version"].split("."))
    return tuple(int(x) for x in since.split(".")) > released


def not_released(version):
    """The mark of a result found with a version that is not released yet; it leads to the version's row on the roadmap."""
    return f'<span class="pill wip">found with <a href="roadmap.html#v{version}">{version}, not released yet</a></span>'


def since_cell(since, facts):
    return not_released(since) if on_main(since, facts) else since


def pending(place, facts):
    """'Results that wait for a release' (data/pending.json): the rows of versions newer than the released one."""
    rows = [r for r in load("pending.json")[place] if on_main(r["version"], facts)]
    if not rows:
        return "<p>None at the moment: every result here was found with a released version.</p>"
    return ('<div class="table-responsive">\n<table class="data">\n<thead><tr><th style="width:190px">What</th><th>Result</th><th style="width:120px">State</th><th style="width:110px">Waits for</th></tr></thead>\n<tbody>\n'
            + "".join(f'<tr><td><strong>{r["what"]}</strong></td><td>{r["result"]}</td><td><span class="pill {PENDING_PILL[r["state"]]}">{r["state"]}</span></td>'
                      f'<td>{r.get("waits") or f"""<a href="roadmap.html#v{r["version"]}">Release {r["version"]}</a>"""}</td></tr>\n' for r in rows)
            + "</tbody>\n</table>\n</div>")


PENDING_PILL = {"Passed": "done", "Failed": "fail", "Tested": "todo", "Measured": "done", "In progress": "wip"}


# data/verification.json: each row's verdict, its pill (class, label) and how the area's summary counts it
VERDICT = {"pass": ("done", "Passed", "passed"), "pass with option": ("done", "Passed with this option", "passed"), "fail": ("fail", "Failed", "failed"), "experimental": ("exp", "Experimental", "experimental"),
           "not tested": ("todo", "Not tested", "not tested"), "plausibility": ("plaus", "Plausibility check", "plausibility checks"),
           "tested": ("tested", "Tested, no criterion", "tested without a criterion"), "under way": ("wip", "In progress", "in progress"), "not judged": ("wip", "In progress", "in progress")}


# every verdict counts as passed, failed, in progress or not tested (the overview and the summaries have no other bucket)
BUCKET = {"pass": "pass", "pass with option": "pass", "tested": "pass", "plausibility": "pass", "fail": "fail", "experimental": "fail",
          "not tested": "untested", "under way": "progress", "not judged": "progress"}


def buckets(items):
    n = {"pass": 0, "fail": 0, "progress": 0, "untested": 0}
    for it in items:
        n[BUCKET[it["verdict"]]] += 1
    return n


def count_words(n):
    """'7 passed, 1 failed, 1 in progress': counts of buckets(); the last two only where there are any."""
    return ", ".join([f'{n["pass"]} passed', f'{n["fail"]} failed'] + [f"{n[k]} {w}" for k, w in (("progress", "in progress"), ("untested", "not tested")) if n[k]])


def numbered(items):
    """(number, item): a row's number is its anchor. It stays when an earlier row was joined with it: 'no' gives it, 'also' the old numbers that lead here."""
    n = 0
    for it in items:
        n = it.get("no", n + 1)
        yield n, it


def short_result(it):
    """A check's result in one sentence, for the tables of the areas and the lists of checks; the full account is on the check's own page (check_pages.py).
    "short" where it is written; else the outcome of a comparison with a paper; else the bold words with which the result begins, or its first sentence."""
    if said := it.get("short") or it.get("outcome"):
        return said
    lead = re.match(r"\s*<strong>(.*?)</strong>", it["result"], flags=re.S)
    return lead[1] if lead else re.split(r"(?<=[a-z0-9)%;>])\. (?=[A-Z<])", it["result"])[0].rstrip(".")


def check_row(a, i, it, facts):
    """One check as a table row: test (leads to the check's own page) | our result in one sentence | expected or published | verdict and criteria | since."""
    assert it.get("verdict") in VERDICT, f'{a["id"]}: {it["title"]}: verdict {it.get("verdict")!r}'
    cls, label, _ = VERDICT[it["verdict"]]
    mark = f'<br><small>{it["mark"]}</small>' if it.get("mark") else ""
    also = "".join(f'<a id="{a["id"]}-{k}"></a>' for k in it.get("also", []))
    return (f'<tr id="{a["id"]}-{i}"><td>{also}<a href="verification/check-{a["id"]}-{i}.html"><strong>{it["title"]}</strong></a></td><td>{short_result(it)}</td><td>{it["expected"]}</td>'
            f'<td><span class="pill {cls}">{label}</span>{mark}</td><td>{since_cell(it["since"], facts)}</td></tr>\n')


def check_table(rows, expected):
    return ('<div class="table-responsive">\n<table class="data verify">\n'
            f'<thead><tr><th style="width:150px">Test</th><th>Our result</th><th style="width:200px">{expected}</th>'
            f'<th style="width:170px">Verdict and criteria</th><th style="width:70px">Since</th></tr></thead>\n<tbody>\n{rows}</tbody>\n</table>\n</div>\n')


def group_row(label, anchor=""):
    return f'<tr class="group"><td colspan="5"{f""" id="{anchor}" """.rstrip() if anchor else ""}>{label}</td></tr>\n'


def verification_table(a, kind, facts):
    """The checks of one area of data/verification.json against exact solutions or against papers: the count, what came out in words, and the table, one group of rows per area of physics."""
    pieces = [p for p in load("verification.json")["physics"] if any(it["piece"] == p["key"] for it in a["items"])]
    items = [it for it in a["items"] if it["kind"] == kind]
    out = f'<p class="verdicts"><strong>{len(items)} check{"" if len(items) == 1 else "s"}:</strong> {count_words(buckets(items))}.</p>\n' + area_notes(pieces, kind)
    out += ('<p id="comparisons">The name of each check leads to its own page, with the full account' + (" and the commit that set its criteria" if kind == "paper" else "") + ".</p>\n")
    rows = ""
    for p in pieces:
        mine = "".join(check_row(a, i, it, facts) for i, it in numbered(a["items"]) if it["kind"] == kind and it["piece"] == p["key"])
        rows += (group_row(p["piece"], f'area-{p["key"]}') + mine) if mine else ""
    out += check_table(rows, "Published" if kind == "paper" else "Expected") + verdict_key(items)
    if kind == "paper":
        out += next((f'\n<p>A page of its own tells <a href="{path}">on what hardware these runs ran, how long they took and what they cost</a>.</p>'
                     for x, _, path in measured_areas(load("measurements.json")) if x["id"] == a["id"]), "")
    return out


def other_table(facts, kind, place=None):
    """The checks of a kind that has one page for all areas: other codes, or the kind "self" at one of PLACES."""
    d, rows, items = load("verification.json"), "", []
    for p in d["physics"]:
        mine = [(a, i, it) for a in d["areas"] for i, it in numbered(a["items"]) if it["piece"] == p["key"] and it["kind"] == kind and it.get("place") == place]
        items += [it for _, _, it in mine]
        rows += (group_row(p["piece"]) if place != "checkpoints" else "") + "".join(check_row(a, i, it, facts) for a, i, it in mine) if mine else ""
    assert items, (kind, place)
    return f'<p class="verdicts"><strong>{len(items)} {"checks" if kind == "code" else "tests"}:</strong> {count_words(buckets(items))}.</p>\n' + check_table(rows, "The other code" if kind == "code" else "Expected") + verdict_key(items)


def way_areas(kind):
    """The sub pages of a way: each area with what it covers and how its checks came out."""
    d, out = load("verification.json"), ""
    for a in d["areas"]:
        its = [it for it in a["items"] if it["kind"] == kind]
        if its:
            to = f"verification/{SUB[kind]}{area_slug(a['page'])}.html"
            parts = [p["piece"] for p in d["physics"] if any(it["piece"] == p["key"] for it in its)]
            out += f'<tr><th scope="row"><a href="{to}">{a["title"]}</a></th><td>{"; ".join(parts)}</td>{area_cell(its, False, to)}</tr>\n'
    return ('<div class="table-responsive">\n<table class="data area-matrix">\n<thead><tr><th scope="col">Page</th><th scope="col">What it covers</th><th scope="col">Result</th></tr></thead>\n<tbody>\n'
            + out + "</tbody>\n</table>\n</div>\n" + SIGNS)


def way_count(kind):
    """How the checks of a way came out, in one line; each number leads to the list of those checks."""
    n = kind_counts()[kind]
    link = lambda x, words: f'<a href="verification/list-{kind}{x}.html">{words}</a>'
    left = [link(end, f"{n[x]} {word}") for x, end, word in (("fail", "-fail", "failed"), ("progress", "-progress", "in progress"), ("untested", "-untested", "not tested")) if n[x]]
    return f'Roemer has passed <strong>{link("-pass", f"""{n["pass"]} of {n["rows"]} checks""")}</strong>' + (f'; {", ".join(left)}' if left else "")


SIGNS = ('<p class="small"><span class="cc-pass">&#10004;</span> passed, <span class="cc-fail">&#10008;</span> failed, <span class="cc-untested">&#8987;</span> in progress, <span class="cc-untested">&ndash;</span> not tested.</p>\n')


def verdict_key(items):
    """What the verdicts other than passed and failed mean, for those the table has."""
    words = {"pass with option": "<strong>Passed with this option:</strong> with a setting that is off by default. Counted as passed; what happens without it is told in the same row.",
             "tested": "<strong>Tested, no criterion:</strong> compared with a known answer or a published result, but no criterion was fixed beforehand.",
             "plausibility": "<strong>Plausibility check:</strong> a comparison that cannot pass or fail, for example with a published run that starts differently.",
             "under way": "<strong>In progress:</strong> no verdict yet: runs, or a further test, are still to come.",
             "not tested": "<strong>Not tested:</strong> the comparison is described, but its run has not been made."}
    said = [w for k, w in words.items() if any(it["verdict"] == k for it in items)]
    return f'<p class="verdict-key"><small>{" ".join(said)}</small></p>' if said else ""


def pill(word, facts=None, since=None):
    extra = f'<br>{not_released(since)}' if since and facts and on_main(since, facts) else ""
    return f'<span class="pill {PILL.get(word, "todo")}">{word}</span>{extra}'


# what a check is compared with (data/verification.json "kind"), in the order in which the counts are shown
KIND = {"paper": "Compared with published results", "exact": "Tested against exact solutions", "code": "Compared with other codes on the same problem", "self": "Regression tests"}
# the same kinds as rows of the status table, under the heading "Compared with"
COMPARED_WITH = {"paper": "Published papers", "exact": "Exact solutions", "code": "Other codes", "self": "Regression and release tests"}
# the kinds that are counted: a regression test shows that nothing has changed, not that a result is right
COUNTED = ("paper", "exact", "code")
NOT_COUNTED = ('Not counted here are the <a href="verification/regression-tests.html">regression tests</a>, which compare Roemer with its own earlier results, and the <a href="verification/release-tests.html">release tests</a>.')


def verification_items():
    """Every check of every area; each has a kind, "paper" exactly when it names a paper."""
    items = [it for a in load("verification.json")["areas"] for it in a["items"]]
    for it in items:
        assert it.get("kind") in KIND and (it["kind"] == "paper") == bool(it.get("paper")), f'{it["title"]}: kind {it.get("kind")!r}'
    return items


def kind_counts():
    """{kind: passed, failed, in progress, and all rows} for the kinds that are counted: the one source of the counts on Home, About and Verification."""
    out = {}
    for k in COUNTED:
        its = [it for it in verification_items() if it["kind"] == k]
        out[k] = {**buckets(its), "rows": len(its)}
    return out


def verification_tally():
    """The counts, kept apart, on Home: what passed first, then in a note what did not (decision D168)."""
    passed, rest = "", []
    of = {"paper": "comparisons with papers", "exact": "checks against exact solutions", "code": "comparisons with other codes"}
    for k, n in kind_counts().items():
        if not n["rows"]:
            continue
        passed += f'<li><strong>{KIND[k]}:</strong> {n["pass"]} of {n["rows"]} passed.</li>\n'
        left = [f'{n[x]} {word}' for x, word in (("fail", "failed"), ("progress", "in progress"), ("untested", "not tested")) if n[x]]
        if left:
            rest.append(f'of the {of[k]} {" and ".join([", ".join(left[:-1]), left[-1]] if len(left) > 1 else left)}')
    note = ("; ".join(rest) + ".") if rest else ""
    return (f'<ul class="tally">\n{passed}</ul>\n<p class="small">The Verification page tells <a href="verification.html">how Roemer is verified</a> and has <a href="verification.html#verification">every check by area</a>.</p>\n'
            f'<p class="limits"><strong>Not there yet:</strong> Roemer is in development, before version 1.0. {note[:1].upper() + note[1:]} A comparison counts as failed when it misses one criterion, even narrowly, and stays on the list until a new simulation passes. '
            f'What fails, and what to look out for before you use a result, stands on <a href="verification/open-problems.html">Open problems</a>. {NOT_COUNTED}</p>')


# how a comparison with a paper was judged (data/verification.json "judged"); shown as it stands in the column "How judged"
JUDGED = ("criteria set before the result was known",
          "criteria set after an earlier result was known",
          "judged again after a failed first test, by the same criteria",
          "passed again on a new case, with the criteria set before it",
          "criteria changed after a first miss, before the runs judged",
          "not recorded when the criteria were set")


def judged_cell(it):
    return it["judged"][0].upper() + it["judged"][1:] + (f'<br><small>{it["judged_note"]}</small>' if it.get("judged_note") else "")


def area_cell(items, does_not_apply, href):
    """One area against one category: its counts as signs with numbers, "None yet" where a check is missing."""
    if does_not_apply:
        assert not items, "a category that does not apply has checks"
        return '<td class="none">Does not apply</td>'
    if not items:
        return '<td class="none">None yet</td>'
    n = buckets(items)
    signs = (("pass", "&#10004;", "passed"), ("fail", "&#10008;", "failed"), ("progress", "&#8987;", "in progress"), ("untested", "&ndash;", "not tested"))
    return f'<td><a href="{href}">' + " ".join(f'<span class="cc-{"untested" if x == "progress" else x}" role="img" aria-label="{n[x]} {word}"><span class="cc-icon">{sign}</span>&nbsp;{n[x]}</span>' for x, sign, word in signs if n[x]) + "</a></td>"


def area_notes(rows_data, kind):
    """What came out, in words, for the areas of one sub page: "notes" of each (data/verification.json "physics"), its strengths first and then what is missing. Plans stand on the roadmap only."""
    text = ""
    for r in rows_data:
        said, missing = r["notes"].get(kind, ["", ""])
        text += (f'<p><strong>{r["piece"]}:</strong> {said}</p>\n' if said else "") + (f'<p class="limits"><strong>Not there yet{"" if said else ", " + r["piece"][0].lower() + r["piece"][1:]}:</strong> {missing}</p>\n' if missing else "")
    return text


def verification_overview(facts):
    """Every area of physics (data/verification.json "physics") against the three ways that are counted. A cell leads to the area's group of rows on its sub page, or to the
    check itself where there is only one."""
    d = load("verification.json")
    keys = [r["key"] for r in d["physics"]]
    assert len(set(keys)) == len(keys), "physics: duplicate key"
    for a in d["areas"]:
        for it in a["items"]:
            assert it.get("piece") in keys, f'{a["id"]}: {it["title"]}: piece {it.get("piece")!r} is not a key of "physics"'
    grid, every = "", {k: [] for k in WAYS}
    for r in d["physics"]:
        if all(k in r.get("not_for", ()) for k in WAYS):      # checkpoints
            continue
        cells = ""
        for k in WAYS:
            mine = [(a, i, it) for a in d["areas"] for i, it in numbered(a["items"]) if it["piece"] == r["key"] and it["kind"] == k]
            assert len({a["id"] for a, _, _ in mine}) < 2, f'physics {r["key"]}: its checks are in several areas'
            to = "" if not mine else f'verification/check-{mine[0][0]["id"]}-{mine[0][1]}.html' if len(mine) == 1 else (
                "verification/other-codes.html#results" if k == "code" else f'verification/{SUB[k]}{area_slug(mine[0][0]["page"])}.html#area-{r["key"]}')
            cells += area_cell([it for _, _, it in mine], k in r.get("not_for", ()), to)
            every[k] += [it for _, _, it in mine]
        grid += f'<tr><th scope="row"><strong>{r["piece"]}</strong></th>{cells}</tr>\n'
    heads = "".join(f'<th scope="col"><a href="verification/{WAYS[k]}.html">{COMPARED_WITH[k]}</a></th>' for k in WAYS)
    foot = "".join(area_cell(its, False, f"verification/list-{k}.html") for k, its in every.items())
    return ('<div class="table-responsive">\n<table class="data area-matrix">\n'
            f'<thead><tr><th scope="col">Area of physics</th>{heads}</tr></thead>\n<tbody>\n{grid}</tbody>\n<tfoot><tr><th scope="row">Total</th>{foot}</tr></tfoot>\n</table>\n</div>\n'
            + SIGNS.replace("not tested.</p>", "not tested. &ldquo;None yet&rdquo; marks a gap we want to fill. "
            "Each check counts once, even where it belongs to two ways: the gauge waves, for example, have an exact solution but are counted under published papers, because the numbers come from papers.</p>"))


def scaling_matrix():
    """scaling_matrix.json of the code repository; None when it is not there."""
    if not os.path.exists(MATRIX):
        return None
    with open(MATRIX, encoding="utf-8") as f:
        return json.load(f)


# status in the file: (pill, icon, word); the icon is repeated in words, so it is hidden from screen readers
SCALE = {"works today": ("done", "&#10004;", "Works today"), "planned": ("wip", "&#9719;", "Planned"),
         "research": ("exp", "?", "Research"), "not useful": ("todo", "&ndash;", "Not useful")}


def scale_id(item):
    return "scale-" + re.sub(r"[^a-z0-9]+", "-", item.lower())


def scaling_levels():
    """data/scaling_levels.json: the levels of scaling, shared by the Scalability page, its table and the measured runs."""
    return load("scaling_levels.json")["levels"]


def performance_levels():
    """The top of the Performance page: each level of scaling with its measured figure and the number of its recorded runs."""
    runs, out = measurement_runs(load("measurements.json")), ""
    for v in scaling_levels():
        n = sum(r["level"] == v["name"] for r in runs)
        out += (f'<li id="level-{v["id"]}"><h3>{v["name"]}</h3>\n<p>{v["figure"]}</p>\n<p class="small">{runs_of(n) if n else "No whole run"} on record.</p>\n'
                f'<p class="more"><a href="{v["performance"]}">{v["name"]}, measured &rarr;</a></p></li>\n')
    return '<ol class="levels">\n' + out + "</ol>"


def performance_level(key):
    """A level's page under Performance: one line per problem that has runs on this level, its longest one, and where they all are."""
    v = next(v for v in scaling_levels() if v["id"] == key)
    d = load("measurements.json")
    runs = measurement_runs(d)
    places, body, total = run_places(d, runs), "", 0
    for p in d["problems"]:
        rs = [r for r in runs if r["problem"] == p["id"] and r["level"] == v["name"]]
        if rs:
            r, total = max(rs, key=lambda r: r.get("wall_s") or 0), total + len(rs)
            body += (f'<tr><td><a href="{places[p["id"]]}"><strong>{p["name"]}</strong></a></td><td>{DEVICE[r["device"]]}, {r["hardware"]}</td>'
                     f'<td>{r["run"]}</td><td class="r">{run_cells(r)[1]}</td><td class="r">{runs_of(len(rs))}</td></tr>\n')
    if not body:
        return "<p>No whole run on this level is on record yet.</p>"
    return (f"<p>{runs_of(total)} on this level. The table shows the longest one of each problem; a problem&rsquo;s name leads to all its runs.</p>\n"
            + lines_table(("Problem", "Hardware", "Longest run", "Wall time", "Runs"), body, "problems"))


def scaling_definitions():
    """The top of the Scalability page: each level with its definition, when to use it, its status and its measured figure."""
    out = ""
    for v in scaling_levels():
        status = f'<span class="pill {v["pill"]}">{v["status"]}</span>' + (" " + v["status_text"] if v["status_text"] else "")
        out += (f'<li id="level-{v["id"]}"><h3>{v["name"]}</h3>\n<p>{v["definition"]}</p>\n<dl>'
                + "".join(f"<dt>{k}</dt><dd>{x}</dd>" for k, x in (("When", v["when"]), ("Status", status), ("Measured", f'<a href="{v["performance"]}">{v["short"][0].upper() + v["short"][1:]}</a>.')))
                + f'</dl>\n<p class="more"><a href="{v["link"]}">{v["link_text"]} &rarr;</a></p></li>\n')
    return '<ol class="levels">\n' + out + "</ol>"


def scaling_table(m):
    """What scales how: one column per level (data/scaling_levels.json); a table on wide screens, one foldable card per
    computation everywhere. On a phone the card shows one line per status; the notes open on tap (details, no script)."""
    levels = scaling_levels()
    items = {i["item"]: i for i in m["roadmap"]}
    strategies = [k for v in levels for k in (*v["strategies"], *([v["second"]["key"]] if "second" in v else []), *v.get("not_shown", []))]
    assert sorted(strategies) == sorted(s["key"] for s in m["strategies"]), "scaling_levels.json and scaling_matrix.json name different strategies"
    esc = lambda t: htmlmod.escape(t, quote=False)
    def badge(st):
        c, icon, word = SCALE[st]
        return f'<span class="pill {c}"><span aria-hidden="true">{icon}</span> {word}</span>'
    when = lambda c: "version open" if c["version"] == "open" else c["version"]
    ref = lambda c: f'<a href="scalability.html#{scale_id(c["item"])}">{when(c).replace(" ", "&nbsp;")}</a>'
    tests = lambda c: ("tests, " if c["version"] == "open" else "tests ") + ("" if c["version"] == "open" or c["version"].startswith("after") else "in ") + ref(c)
    cap = lambda t: t[0].upper() + t[1:]
    def second_leads(r, v):
        """The second strategy works today and the first does not yet."""
        return "second" in v and r[v["second"]["key"]]["status"] == "works today" != r[v["strategies"][0]]["status"]
    first = lambda r, v: r[v["second"]["key"] if second_leads(r, v) else v["strategies"][0]]
    def detail(r, v):
        """What stands beside a level's status: in part, the version, and the second strategy when its status differs."""
        c = r[v["strategies"][0]]
        if second_leads(r, v):
            a = r[v["second"]["key"]]
            return f'{cap(v["second"]["name"])}{", in part" if a.get("partly") else ""}' + (f'; {v["first"][0].lower() + v["first"][1:]}: {ref(c)}' if "item" in c else "")
        if "second" in v and r[v["second"]["key"]]["status"] != c["status"]:
            a = r[v["second"]["key"]]
            assert a["status"] == "planned", (r["evolver"], v["name"])
            if c["status"] == "not useful":
                return f'{v["second"]["name"]}: {tests(a)}'
            return f'{v["first"]}{", in part" if c.get("partly") else ""}; {v["second"]["name"]}: {tests(a)}'
        return "in part" if c.get("partly") else ref(c) if "item" in c else ""
    body, cards = "", ""
    for r in m["rows"]:
        for k in strategies:
            c = r[k]
            assert c["status"] in SCALE, (r["evolver"], k)
            assert ("test" in c) == (c["status"] == "works today") and ("item" in c) == (c["status"] in ("planned", "research")), (r["evolver"], k)
            assert "item" not in c or items[c["item"]]["version"] == c["version"], (r["evolver"], k)
        body += f'<tr><th scope="row">{esc(r["evolver"])}</th>' + "".join(
            f'<td>{badge(first(r, v)["status"])}' + (f"<br><small>{detail(r, v)}</small>" if detail(r, v) else "") + "</td>" for v in levels) + "</tr>\n"
        lines = ""
        for st in SCALE:
            vs = [v for v in levels if first(r, v)["status"] == st]
            if vs:
                lines += (f'<span class="scale-line">{badge(st)} <span>' + "".join(
                    f'<span class="scale-level">{v["name"]}' + (f" ({detail(r, v)[0].lower() + detail(r, v)[1:]})" if detail(r, v) else "") + "</span>" for v in vs) + "</span></span>")
        def note(v):
            c = r[v["strategies"][0]]
            if "second" in v and r[v["second"]["key"]]["note"] != c["note"]:
                a = r[v["second"]["key"]]
                return f'{v["first"]}: ' + (f"{ref(c)}. " if "item" in c and a["status"] == "works today" else "") + f'{esc(c["note"])} {v["second"]["name"][0].upper() + v["second"]["name"][1:]}: ' + (f"{tests(a)}. " if "item" in a else "") + esc(a["note"])
            return esc(c["note"])
        notes = "".join(f'<li><strong>{v["name"]}.</strong> {note(v)}</li>\n' for v in levels)
        cards += (f'<details class="scale-card">\n<summary><span class="scale-name">{esc(r["evolver"])}</span>{lines}<span class="scale-more">Notes</span></summary>\n'
                  f'<ul>\n{notes}</ul>\n</details>\n')
    head = "".join(f'<th scope="col"><a href="scalability.html#level-{v["id"]}">{v["name"]}</a></th>' for v in levels)
    legend = ('<ul class="scale-legend">\n'
              f'<li>{badge("works today")} A test shows it.</li>\n<li>{badge("planned")} Work that is still missing; the link leads to it.</li>\n'
              f'<li>{badge("research")} A measurement decides first whether it pays.</li>\n<li>{badge("not useful")} It would gain nothing; the note says why.</li>\n</ul>\n')
    return (legend + '<table class="data scale-wide">\n<thead><tr><th scope="col">What is computed</th>' + head + "</tr></thead>\n<tbody>\n" + body + "</tbody>\n</table>\n"
            '<p class="scale-wide-only small">The notes on each row:</p>\n<div class="scale-cards">\n' + cards + "</div>\n"
            '<p class="small">Versions are preliminary. &ldquo;Works today&rdquo; under hardware acceleration means on an NVIDIA RTX 4090 and on a Radeon RX 9070 XT. '
            'On a Radeon RX 9070 XT all 410 GPU tests of Roemer 0.16 passed. Of a version shortly before 0.18.0, 476 tests passed there and 22 did not finish or did not run; none gave a wrong value.</p>')


def scaling_missing(m):
    """Scalability: the work that is still missing, by version, each item with its anchor. Work of a released version is left out."""
    esc = lambda t: htmlmod.escape(t, quote=False)
    out, seen = "", []
    for i in m["roadmap"]:
        if i["version"] not in seen and (not i["version"][0].isdigit() or on_main(i["version"], load("facts.json"))):
            seen.append(i["version"])
    order = lambda v: (0, [int(x) for x in v.split(".")]) if v[0].isdigit() else (1, []) if v.startswith("after") else (2, [])
    seen.sort(key=order)
    for v in seen:
        out += f'<h3>{"Version open" if v == "open" else v[0].upper() + v[1:]}</h3>\n<ul>\n' + "".join(
            f'<li id="{scale_id(i["item"])}"><strong>{esc(i["title"])}.</strong> {esc(i["roadmap"])}</li>\n' for i in m["roadmap"] if i["version"] == v) + "</ul>\n"
    return out.rstrip("\n")


# the suites every release record has (benchmarks/tools/release_record.py in the code repository)
SUITES = ["Processor suite", "GPU suite, emulated", "GPU suite on the card", "Golden runs on the card", "Release integration test",
          "Python packages"]
# suites shown under another name than the record's (the record keeps the name of the tests in the code)
SUITE_LABEL = {"Golden runs on the card": "Regression tests on the card"}
# the integration test's simulations and quantities in words (benchmarks/regression/reference.toml); a name not listed is shown as it is
CASES = {"r1": "Black-hole binary R1 through merger", "star": "Collapse of the unstable neutron star", "headon": "Head-on collision of two black holes",
         "sgb": "A black hole in scalar&ndash;Gauss&ndash;Bonnet gravity", "sigw": "Scalar-induced gravitational waves in an expanding universe"}
# the integration test's runs for the Measurements page, from 0.13 on taken from the release records (measurement_runs)
CASE_RUNS = {"r1": ("R1 binary with two worldtubes, binary_r1_cce_long.toml (M/32)", "7 levels, finest M/32; 2.67 M points", 320, "M"),
             "star": ("unstable star, collapse_vm001_h025_box12.toml", "97&sup3;, spacing 0.25", 80, "M&#8857;"),
             "headon": ("head-on, head_on_gpu.toml", "4 levels of 65&sup3;", 20, "M"),
             "sgb": ("scalar&ndash;Gauss&ndash;Bonnet hole, er2021_fig2_a0_h010.toml", "spacing 0.1M near the hole", 100, "M"),
             "sigw": ("scalar-induced waves, sigw_n256_a1e-3_seed2.toml", "256&sup3;, periodic", 6.283185307179586, ""),
             "headon_ringing": ("head-on, the ringing afterwards, head_on_waves_far.toml", "6 levels of 73&sup3;, finest 0.0625M", 100, "M"),
             "headon_12m": ("head-on from 12.74M apart, equal_coarse.toml", "8 levels of 109&sup3; and 45&sup3; points", 200, "M"),
             "hole_shape": ("one hole at rest, trumpet_low.toml", "8 levels of 65&sup3;, finest M/21.3", 100, "M")}
QUANTITIES = {
    "r1.chi": "Final black hole, dimensionless spin", "r1.M_H": "Final black hole, mass", "r1.J_akv": "Final black hole, angular momentum",
    "r1.psi4_22_peak_r40": "Time of the peak of &Psi;<sub>4</sub> (l = m = 2) at r = 40", "r1.E_rad": "Radiated energy",
    "r1.J_z_rad": "Radiated angular momentum", "r1.common_horizon_from": "Common horizon found from time",
    "star.horizon_from": "Horizon found from time", "star.M_irr_t61": "Horizon&rsquo;s irreducible mass at t = 61",
    "star.rest_mass_outside_t61": "Rest mass outside the horizon at t = 61", "star.rho_c_t20": "Central density at t = 20",
    "star.rho_c_t40": "Central density at t = 40", "star.rho_c_t50": "Central density at t = 50", "star.run_ends_at": "Time at which the run ends",
    "headon.common_horizon_from": "Common horizon found from time", "headon.M_irr_final": "Final black hole, irreducible mass",
    "headon.E_rad_r10": "Radiated energy at r = 10",
    **{f"r1.cce_r{r}_{k}": f"{t}, worldtube r = {r}" for r in (30, 50) for k, t in (
         ("news_vs_extcce0001", "News at null infinity: mismatch with the catalogue"), ("memory_vs_extcce0001", "Memory&rsquo;s growth, ours &divide; the catalogue&rsquo;s"),
         ("news22_peak", "Peak of the news (l = m = 2)"), ("news22_peak_time", "Time of the news&rsquo; peak"), ("dh20", "Growth of the memory mode h<sub>20</sub>"))},
    "sgb.phi_vs_er2021": "Scalar field on the horizon at t = 100, against the paper", "sgb.phi_t100": "Scalar field on the horizon at t = 100, our recorded value",
    "sgb.phi_peak": "Largest scalar field on the horizon", "sgb.mass_t100": "Horizon&rsquo;s mass at t = 100", "sgb.run_ends_at": "Last horizon measurement at time",
    "sigw.peak_shell_vs_ning2026": "Where the spectrum peaks (k/k<sub>&#8902;</sub>), against the paper", "sigw.peak_vs_ning2026": "Peak of the spectrum, against the paper",
    "sigw.peak": "Peak of the spectrum, our recorded value", "sigw.omega_k10": "Spectrum at long waves (shell 10)", "sigw.omega_k40": "Spectrum at short waves (shell 40)",
    "sigw.a_V_end": "Scale factor at the end",
    **{f"headon_ringing.{k}_r{r}_vs_leaver": f"{t} of the ringing at r = {r}, against theory" for r in (20, 25, 30) for k, t in (("frequency", "Frequency"), ("damping", "Damping"))},
    "headon_12m.energy_vs_sperhake2011": "Radiated energy, against the paper", "headon_12m.final_mass_vs_sperhake2011": "Final black hole, mass, against the paper",
    "hole_shape.throat_vs_hannam2008": "Radius of the throat, against the paper", "hole_shape.lapse_vs_hannam2008": "Lapse on the horizon, against the paper",
    "hole_shape.curvature_vs_hannam2008": "Curvature K on the horizon, against the paper"}


def released_versions():
    """(version, release date) of every release, newest first, from the headings of CHANGELOG.md."""
    text = open(os.path.join(CODE, "CHANGELOG.md"), encoding="utf-8").read()
    return re.findall(r"^## \[(\d+\.\d+\.\d+)\] — (\d{4}-\d\d-\d\d)$", text, re.M)


def release_records():
    """The test records of the published releases by version; None when there is no folder of records."""
    if not os.path.isdir(RECORDS):
        return None
    out = {}
    for version, date in released_versions():
        path = os.path.join(RECORDS, version + ".json")
        if os.path.exists(path):
            rec = json.load(open(path, encoding="utf-8"))
            assert rec["format"] == 1 and rec["version"] == version, path
            assert rec["released"] == date, f'{path}: released {rec["released"]}, the changelog says {date}'
            out[version] = rec
    return out


def day(iso):
    y, m, d = iso.split("-")
    months = "January February March April May June July August September October November December".split()
    return f"{int(d)} {months[int(m) - 1]} {y}"


def sci(x):
    """2.08e-10 as 2.1 x 10^-10; values from 0.001 on as they are."""
    if x == 0:
        return "0"
    if abs(x) >= 1e-3:
        return f"{x:.2g}".replace("-", "&minus;")
    m, e = f"{x:.1e}".split("e")
    m = m.removesuffix(".0").replace("-", "&minus;")
    return f"{m}&nbsp;&times;&nbsp;10<sup>&minus;{abs(int(e))}</sup>"


def not_recorded(rec):
    """(suite, why) of the suites without a result in the record."""
    have, why = {s["name"] for s in rec["suites"]}, {n["name"]: n["why"] for n in rec.get("not_recorded", [])}
    return [(n, why.get(n, "")) for n in SUITES + [n for n in why if n not in SUITES] if n not in have]


def suite_verdict(v):
    cls, label = {"passed": ("done", "Passed"), "failed": ("fail", "Failed"), "no reference": ("todo", "No reference yet")}[v]
    return f'<span class="pill {cls}">{label}</span>'


# pinned quantities known to be wrong, and what a pinned number is where it could be taken for another
PIN_WRONG = {"r1.E_rad": "Known to be inaccurate: values extrapolated to infinity from spheres this close fail their comparison with the paper",
             "r1.J_z_rad": "Known to be inaccurate: values extrapolated to infinity from spheres this close fail their comparison with the paper",
             "headon.E_rad_r10": "In records before 0.15 known to be wrong: &Psi;<sub>4</sub> on a sphere at r = 10 was too large, so this energy is 41&nbsp;% larger than the one 0.15 gives"}
PIN_LINK = {"r1.E_rad": "papers-waves.html#infinity", "r1.J_z_rad": "papers-waves.html#infinity", "headon.E_rad_r10": "open-problems.html#finite-radius"}
PIN_NOTE = {**dict.fromkeys(("sigw.peak_shell_vs_ning2026", "sigw.peak_vs_ning2026", *(f"r1.cce_r{r}_{k}_vs_extcce0001" for r in (30, 50) for k in ("news", "memory"))),
                                "Here the test only shows that the number has not moved: the comparison itself is judged in its own row of Verification."),
            "r1.M_H": "The coarse run (finest spacing M/32), in the code&rsquo;s units, where the two holes have M = 1.01 together: divided by it 0.9506. "
                      "The mass compared with the catalogue, 0.95128, is another run&rsquo;s (M/48), already divided"}


def quantity_verdict(q):
    """A comparison with a paper keeps its verdict; a pinned value of our own is unchanged or changed, which says nothing about right or wrong."""
    if q.get("paper") or q["verdict"] == "no reference":
        return suite_verdict(q["verdict"])
    cls, label = {"passed": ("tested", "Unchanged"), "failed": ("fail", "Changed")}[q["verdict"]]
    return f'<span class="pill {cls}">{label}</span>'


def releases_overview():
    """The Releases page: every release, newest first, with its date, what its record holds and a link to its page."""
    records = release_records() or {}
    body = ""
    for version, date in released_versions():
        rec = records.get(version)
        if not rec:
            body += (f'<tr><th scope="row">{version}</th><td>{day(date).replace(" ", "&nbsp;")}</td><td colspan="3">No record yet</td></tr>\n')
            continue
        ss, missing = rec["suites"], not_recorded(rec)
        total = {k: sum(s[k] for s in ss) for k in ("passed", "failed", "ignored")}
        qs = [q for s in ss for q in s.get("quantities", [])]
        what = (f"All {len(ss)} suites" if not missing else f"{len(ss)} of {len(ss) + len(missing)} suites")
        if len(ss) == 1:
            what += f" (the {ss[0]['name'][0].lower() + ss[0]['name'][1:]})"
        what += f': {total["passed"]:,} passed, {total["failed"]} failed, {total["ignored"]} ignored'
        if qs:
            what += f'. Quantities within tolerance: {sum(q["verdict"] == "passed" for q in qs)} of {len(qs)}'
        missed = "".join(f'<br><small>{SUITE_LABEL.get(s["name"], s["name"])}</small>' for s in ss if s["verdict"] == "failed")      # what failed
        body += (f'<tr><th scope="row"><a href="verification/releases/{version}.html">{version}</a></th><td>{day(date).replace(" ", "&nbsp;")}</td><td>{what}</td>'
                 f'<td class="r">{seconds(sum(s["wall_time_s"] for s in ss))}</td>'
                 f'<td>{suite_verdict("passed" if all(s["verdict"] == "passed" for s in ss) else "failed")}{missed}</td></tr>\n')
    return ('<div class="table-responsive">\n<table class="data">\n<thead><tr><th scope="col">Release</th><th scope="col">Released</th>'
            '<th scope="col">What was recorded</th><th scope="col" class="r">Total run time</th><th scope="col">Verdict of what was recorded</th></tr></thead>\n<tbody>\n'
            + body + "</tbody>\n</table>\n</div>\n"
            f'<p class="small">{len(released_versions())} releases, {len(records)} with a record; the release&rsquo;s number leads to its page, which also has the time of each run of the integration test. '
            'The run time is the sum over the recorded suites, without compilation. A suite counts as recorded only if its log was kept.</p>')


def release_latest_tests():
    """One line on the newest release with a record: its tests and their hours."""
    records = release_records()
    if records is None:
        return None
    version = next(v for v, _ in released_versions() if v in records)
    ss = records[version]["suites"]
    hours = sum(s["wall_time_s"] for s in ss) / 3600
    failed = [SUITE_LABEL.get(s["name"], s["name"]) for s in ss if s["verdict"] == "failed"]
    return (f'<strong>Release <a href="verification/releases/{version}.html">{version}</a> passed {sum(s["passed"] for s in ss):,} tests</strong> in {hours:.0f} hours of computing'
            + (f'; one part failed ({"; ".join(f[0].lower() + f[1:] for f in failed)})' if failed else ""))


def paper_of(q):
    """The paper with which a quantity of the release integration test is compared, without the internal names of plans and criteria that the records give beside it."""
    return re.sub(r"; CCE gate .*", "", q["paper"])


def release_page(rec, prev, nxt):
    """verification/releases/<version>.html, whole; the shared parts are filled in by build()."""
    v, date = rec["version"], rec["released"]
    entry = f'https://github.com/ncnielsen/roemer/blob/main/CHANGELOG.md#{v.replace(".", "")}--{date}'
    ss, missing = rec["suites"], not_recorded(rec)
    rows = ""
    for name in SUITES + [s["name"] for s in ss if s["name"] not in SUITES] + [n for n, _ in missing if n not in SUITES]:
        s = next((s for s in ss if s["name"] == name), None)
        if s is None:
            why = dict(missing)[name]
            rows += (f'<tr><th scope="row">{SUITE_LABEL.get(name, name)}</th><td colspan="5">{htmlmod.escape(why, quote=False).replace("the golden runs", "the regression tests")}</td>'
                     '<td><span class="pill todo">Not recorded</span></td></tr>\n')
            continue
        hw = s["hardware"]
        on = ", ".join(x for x in (hw.get("card"), hw.get("processor"), f'{hw["threads"]} threads' if "threads" in hw else None) if x)
        rows += (f'<tr><th scope="row">{SUITE_LABEL.get(name, name)}</th><td class="r">{s["passed"]}</td><td class="r">{s["failed"]}</td><td class="r">{s["ignored"]}</td>'
                 f'<td class="r">{seconds(s["wall_time_s"])}</td><td>{on}</td><td>{suite_verdict(s["verdict"])}</td></tr>\n')
    how = ""
    for s in ss:
        commit = (f'commit <a href="https://github.com/ncnielsen/roemer/commit/{s["commit"]}"><code>{s["commit"][:7]}</code></a>' if s["commit"]
                  else "commit not recorded")
        driver = f', driver {s["hardware"]["driver"]}' if "driver" in s["hardware"] else ""
        more = " ".join(htmlmod.escape(x, quote=False) for x in (*(p.rstrip(".") + "." for p in s.get("problems", [])), s.get("note", "")) if x)
        how += f'<li><strong>{SUITE_LABEL.get(s["name"], s["name"])}:</strong> <code>{htmlmod.escape(s["command"], quote=False)}</code>; {commit}{driver}.{" " + more if more else ""}</li>\n'
    test = next((s for s in ss if s.get("quantities")), None)
    if test:
        qs = test["quantities"]
        times = {c["name"]: c["wall_time_s"] for c in test.get("cases", [])}
        body = ""
        for case in dict.fromkeys(q["case"] for q in qs):
            t = f' <span style="font-weight:400">&mdash; {seconds(times[case])}</span>' if case in times else ""
            body += f'<tr class="group"><td colspan="6">{CASES.get(case, case)}{t}</td></tr>\n'
            for q in (q for q in qs if q["case"] == case):
                name = f'<code>{q["case"]}.{q["name"]}</code>'
                words = QUANTITIES.get(f'{q["case"]}.{q["name"]}')
                paper = f'<br><small>Compared with a paper: {htmlmod.escape(paper_of(q), quote=False)}</small>' if q.get("paper") else ""
                key = f'{q["case"]}.{q["name"]}'
                if key in PIN_NOTE:
                    paper += f'<br><small>{PIN_NOTE[key]}</small>'
                if key in PIN_WRONG:
                    paper += f'<br><small><strong><a href="../{PIN_LINK[key]}">{PIN_WRONG[key]}</a></strong></small>'
                ref, val, rel = q["reference"], q["value"], q["tolerance_kind"] == "relative"
                num = lambda x: f"{x:.17g}" if x == int(x) else repr(x)
                diff = "&mdash;" if ref is None or val is None else sci((val - ref) / abs(ref) if rel and ref else val - ref)
                body += (f'<tr><td>{words + "<br>" if words else ""}<small>{name}</small>{paper}</td><td class="r">{"none yet" if ref is None else num(ref)}</td>'
                         f'<td class="r">{htmlmod.escape(q.get("error", "not measured"), quote=False) if val is None else num(val)}</td><td class="r">{diff}</td>'
                         f'<td class="r">{sci(q["tolerance"])} {q["tolerance_kind"]}</td><td>{quantity_verdict(q)}</td></tr>\n')
        ok = sum(q["verdict"] == "passed" for q in qs)
        integration = (f'<p>{len(times)} complete simulations, {len(qs)} measured quantities, {ok} within tolerance. The reference is the value recorded earlier with the same run'
                       + (", or a paper&rsquo;s number where the row says so" if any(q.get("paper") for q in qs) else "; none of these is a comparison with a paper")
                       + '. A relative difference is a fraction of the reference; a difference of 0 means the same number to the last bit. Units are the code&rsquo;s own (G = c = 1). '
                       '&ldquo;Unchanged&rdquo;: the value agrees with the one we recorded earlier; that does not say that it is right.'
                       + (' &ldquo;Passed&rdquo; and &ldquo;Failed&rdquo; stand only at the comparisons with papers.' if any(q.get("paper") for q in qs) else "") + '</p>\n'
                       '<div class="table-responsive">\n<table class="data compact quantities">\n<thead><tr><th scope="col">Quantity</th><th scope="col" class="r">Reference</th>'
                       '<th scope="col" class="r">Value</th><th scope="col" class="r">Difference</th><th scope="col" class="r">Tolerance</th><th scope="col">Verdict</th></tr></thead>\n<tbody>\n'
                       + body + "</tbody>\n</table>\n</div>")
    else:
        integration = "<p>Not recorded.</p>"
    timed = release_runs(v)
    integration += timed
    n = len(ss)
    state = ("Every suite of this release is recorded." if not missing else
             f'{n} of {n + len(missing)} suites {"is" if n == 1 else "are"} recorded; the others are listed as not recorded.')
    pager = '<a class="prev" href="' + (f'{prev}.html"><small>&larr; Earlier release</small>{prev}' if prev else '../release-tests.html"><small>&larr; Back</small>All releases') + "</a>"
    if nxt:
        pager += f'\n\t<a class="next" href="{nxt}.html"><small>Later release &rarr;</small>{nxt}</a>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
	<meta charset="utf-8">
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<title>Release {v}: test record — Verification — Numerical Solution</title>
	<meta name="description" content="The tests of Roemer {v}, released {day(date)}: results, run times and hardware of each suite, and the quantities of the release integration test.">
	<meta name="robots" content="index, follow">
	<!-- gen:head --><!-- /gen:head -->
</head>
<body>
<header class="site-header"></header>
<main>
<section class="page-head">
	<div class="wrap">
		<div class="kicker">Verification, releases</div>
		<h1>Test record of release {v}</h1>
		<p class="lead">What was tested for this release, on what hardware, how long it took and what came out.</p>
	</div>
</section>
<nav class="page-tabs" aria-label="Back to the releases">
	<div class="wrap">
		<a class="back" href="../release-tests.html#releases">&larr; All releases</a>
	</div>
</nav>
<div class="wrap page-body">
	<div class="layout">
		<aside class="toc"><strong>On this page</strong><ol><li><a href="#suites">The suites</a></li><li><a href="#integration">The release integration test</a></li>{'<li><a href="#runs">The runs and their times</a></li>' if timed else ""}<li><a href="#how">How each suite was run</a></li></ol></aside>
		<div class="content prose">
<p>Roemer {v} was released on {day(date)} (<a href="{entry}">what changed: its changelog entry</a>). {state} Another page explains <a href="../release-tests.html#integration">how a release is tested</a>.</p>

<h2 id="suites">The suites</h2>
<div class="table-responsive">
<table class="data">
<thead><tr><th scope="col">Suite</th><th scope="col" class="r">Passed</th><th scope="col" class="r">Failed</th><th scope="col" class="r">Ignored</th><th scope="col" class="r">Run time</th><th scope="col">Hardware</th><th scope="col">Verdict</th></tr></thead>
<tbody>
{rows}</tbody>
</table>
</div>
<p class="small">Numbers of tests. The Verification page explains <a href="../regression-tests.html#regression">what a regression test shows, and what not</a>. The integration test is one test with many quantities, held within a tolerance or compared with a paper. Ignored tests are not run by their suite. Run time: the tests&rsquo; own, without compilation.</p>

<h2 id="integration">The release integration test</h2>
{integration}

<h2 id="how">How each suite was run</h2>
<ul>
{how}</ul>
<p>The record as data: <a href="https://github.com/ncnielsen/roemer/blob/main/benchmarks/release_records/{v}.json"><code>benchmarks/release_records/{v}.json</code></a> in the repository.</p>
		</div>
	</div>
</div>
<nav class="pager wrap" aria-label="Test records of other releases">
	{pager}
</nav>
</main>

<footer class="site-footer"></footer>

</body>
</html>
"""


def release_pages():
    """Path and text of every release's page; empty without a folder of records (the pages there are kept)."""
    records = release_records()
    if records is None:
        print(f"no release records in {RECORDS}: the releases' pages and their overview stay as they are")
        return {}
    vs = [v for v, _ in reversed(released_versions()) if v in records]  # oldest first
    return {os.path.join("verification", "releases", v + ".html"): release_page(records[v], vs[i - 1] if i else None, vs[i + 1] if i + 1 < len(vs) else None)
            for i, v in enumerate(vs)}


# what has run on an AMD card since the last full test there, by the newest release (its notes; the parts ended on 2 January 2027)
AMD_SINCE = {"0.18.0": " Of a version shortly before 0.18.0, 476 tests passed on it and 22 did not finish or did not run; none gave a wrong value. "
                       "One of the 22, which compares the equations for every set of options, has passed since, run in 32 parts."}


def record_facts():
    """What the release records say, for sentences on the pages: the integration test's largest differences, the regression tests on the card, the ignored tests,
    and the last full test on an AMD card. From the newest record that has each; empty without a folder of records."""
    records = release_records()
    if not records:
        return {}
    suites = [(v, s) for v, rec in records.items() for s in rec["suites"]]      # newest first
    out = {}
    # (a small release repeats only some of the simulations: the newest test that has them all)
    v, test = next((v, s) for v, s in suites if {"r1", "star", "headon", "sgb", "sigw"} <= {q["case"] for q in s.get("quantities", [])})
    out["record_version"] = v
    pins = [q for q in test["quantities"] if not q.get("paper") and q["reference"] is not None and q["value"] is not None]
    size = lambda q: abs(q["value"] - q["reference"]) / (abs(q["reference"]) if q["tolerance_kind"] == "relative" and q["reference"] else 1)
    def largest(case, names=""):
        """The largest difference among a simulation's own recorded values whose name begins with `names`."""
        return max(size(q) for q in pins if q["case"] == case and q["name"].startswith(names))
    words = lambda x: "without any difference" if x == 0 else f"with differences of at most {sci(x)}"
    for key, case, names in (("star", "star", ""), ("headon", "headon", ""), ("sgb", "sgb", ""), ("sigw", "sigw", ""), ("news", "r1", ("cce_r30_news", "cce_r50_news")),
                             ("memory", "r1", ("cce_r30_dh20", "cce_r50_dh20")), ("remnant", "r1", ("chi", "M_H", "J_akv", "common_horizon_from"))):
        out[f"diff_{key}"] = words(largest(case, names))
    out["diff_r1_number"], out["diff_others_number"] = sci(largest("r1")), sci(max(largest(c) for c in ("star", "headon", "sgb", "sigw")))
    v, s = next((v, s) for v, s in suites if s["name"] == "Golden runs on the card")
    out |= {"golden_version": v, "golden_passed": s["passed"], "golden_total": s["passed"] + s["failed"], "golden_card": s["hardware"]["card"].replace("NVIDIA ", "").replace("GeForce ", "")}
    v, s = next((v, s) for v, s in suites if s["name"] == "Processor suite")
    out["tests_ignored"] = s["ignored"]
    v, s = next((v, s) for v, s in suites if "AMD" in s["hardware"].get("card", ""))
    newest = next(iter(records))
    n = s["passed"] + s["failed"]
    out["amd"] = (f'The last full test on an AMD card, an RX 9070 XT test machine, was with release {v}: '
                  + (f'all {n} GPU tests passed' if not s["failed"] else f'{s["passed"]} of {n} GPU tests passed') + "." + ("" if v == newest else AMD_SINCE.get(newest, f" It has not been repeated with {newest} yet.")))
    return out


def render(name, prefix, facts):
    steps, news = load("roadmap.json"), load("news.json")
    if name == "head":
        # the stylesheet's address carries a fingerprint of its content, so browsers fetch every new version
        import hashlib
        v = hashlib.sha256(open(os.path.join(ROOT, "assets", "site.css"), "rb").read()).hexdigest()[:10]
        return partial("head.html").replace("assets/site.css", f"assets/site.css?v={v}").replace("{{prefix}}", prefix).replace("{{url}}", CURRENT["url"]).replace("{{title}}", CURRENT["title"]).replace("{{description}}", CURRENT["description"])
    if name == "features_cards":
        # Home: the card form of data/capabilities.json (the Features tab's table is the long form)
        cards = "".join(f'\t\t\t<div class="card"><h3>{c["card"]["title"]}</h3><p>{c["card"]["text"]}</p></div>\n' for c in load("capabilities.json") if "card" in c)
        return '<div class="cards three">\n' + cards + "\t\t</div>"
    if name == "versions_short":
        # Roadmap: one line per released version; what each added is on Releases (versions_released)
        vs = [v for v in load("versions.json") if v["status"].startswith("Released")]
        return ('<ul class="timeline">\n' + "".join(f'\t<li id="v{v["version"]}"><span class="when"><a href="releases.html#r{v["version"]}">{v["version"]}</a></span> {v["theme"]}</li>\n' for v in reversed(vs)) + "</ul>")
    if name in ("versions_plan", "versions_released"):
        # data/versions.json: the versions under way and planned first (versions_plan), the released ones apart (versions_released)
        vs = [v for v in load("versions.json") if v["status"].startswith("Released") == (name == "versions_released")]
        planned = load("studies.json")["planned"]
        def ms(ver):
            return ", ".join(st["step"] for st in steps if ver in st.get("versions", []))
        def evidence(v):
            if v.get("evidence"):
                return v["evidence"]
            return "; ".join(t if i == 0 else t[0].lower() + t[1:] for i, t in enumerate(s["title"] for s in planned if s["version"] == v["version"]))
        rows = "".join(f'<tr id="{"r" if name == "versions_released" else "v"}{v["version"].replace(" ", "-")}"><td><strong>{v["version"]}</strong><br>{v["theme"]}</td><td>{v["adds"]}{(" <small>(items " + v["ids"] + ")</small>") if v["ids"] else ""}</td><td>{ms(v["version"])}</td><td>{evidence(v)}</td>'
                       f'<td><span class="pill {"done" if v["status"].startswith("Released") else ("todo" if v["status"] == "Planned" else "wip")}">{v["status"]}</span></td></tr>\n' for v in vs)
        return ('<div class="table-responsive">\n<table class="data">\n<thead><tr><th style="width:160px">Version</th><th>What it adds</th><th style="width:150px">Milestones</th>'
                '<th>Research and reproductions that substantiate it</th><th style="width:110px">Status</th></tr></thead>\n<tbody>\n' + rows + "</tbody>\n</table>\n</div>")
    if name.startswith("pending:"):
        return pending(name.split(":")[1], facts)
    if name == "news_latest":
        latest = sorted([n for n in news if "summary" in n], key=lambda n: n["date"], reverse=True)[:3]
        return '<ul class="log">\n' + "".join(f'\t\t\t<li><strong>{n["headline"]}</strong> {n["summary"]}</li>\n' for n in latest) + "\t\t</ul>"
    if name == "history":
        hist = sorted([n for n in news if n.get("milestone")], key=lambda n: n["date"])
        return '<ul class="timeline">\n' + "".join(f'\t<li><span class="when">{n["when"]}</span> {n.get("history", n.get("text"))}</li>\n' for n in hist) + "</ul>"
    if name == "releases":
        return releases()
    if name == "releases_latest":
        return releases(1)
    if name == "releases_overview":
        return releases_overview()
    if name == "releases_all":
        return releases(None)
    if name.startswith("verification_area:"):
        # data/verification.json: one area's checks of one kind, or a kind that has one page for all areas
        area, kind = name.split(":")[1:]
        return verification_table(next(a for a in load("verification.json")["areas"] if a["id"] == area), kind, facts)
    if name == "verification_codes":
        return other_table(facts, "code")
    if name.startswith("verification_own:"):
        return other_table(facts, "self", name.split(":")[1])
    if name.startswith("way_areas:"):
        return way_areas(name.split(":")[1])
    if name.startswith("way_count:"):
        return way_count(name.split(":")[1])
    if name == "release_latest_tests":
        return release_latest_tests()
    if name == "verification_tally":
        return verification_tally()
    if name == "verification_overview":
        return verification_overview(facts)
    if name.startswith("subnav:"):
        label, tabs = SUBNAV[name[7:]]
        links = "".join(f'\t\t<a href="{h}"{" aria-current=\"page\"" if h == CURRENT["page"] else " aria-current=\"true\"" if (CURRENT["page"].startswith(h.removesuffix(".html") + "/") and h.startswith("performance/")) or h == way_tab(CURRENT["page"]) else ""}><span class="num">{i}</span>{t}</a>\n'
                        for i, (h, t) in enumerate(tabs, 1))
        return (f'<nav class="page-tabs" aria-label="{label}">\n\t<div class="wrap">\n\t\t<span class="label">{label}</span>\n'
                + links + "\t</div>\n</nav>")
    if name == "release_next":
        # the version under way: its name only; what it adds is told on the Roadmap
        v = next((v for v in load("versions.json") if v["status"] == "In progress"), None)
        if v is None:
            return "<p>Nothing is under way between releases at the moment.</p>"
        return (f'<p>The next version is <strong>{v["version"]}, {v["theme"].lower().replace("gpus", "GPUs")}</strong>. <a href="roadmap.html#v{v["version"]}">What it adds, and what comes after it,</a> is on the Roadmap. '
                'The guide describes the latest release; every change since then is in the <a href="https://github.com/ncnielsen/roemer/blob/main/CHANGELOG.md#unreleased">changelog</a>.</p>')
    if name.startswith("research_summary:"):
        return research_summary(name.split(":")[1])
    if name == "research_cards":
        return research_cards()
    if name == "software_stats":
        # data/facts.json "stats" (build/facts.py): per crate of the latest release, tests and lines by category
        st = load("facts.json")["stats"]
        f = lambda n: f"{n:,}"
        rows = "".join(f'<tr><td>{c["crate"]}</td><td class="r">{f(c["tests"])}</td><td class="r">{f(c["source"])}</td>'
                       f'<td class="r">{f(c["test_lines"])}</td><td class="r">{f(c["docs"])}</td></tr>\n' for c in st["crates"])
        t = st["total"]
        rows += (f'<tr><td>The guide</td><td></td><td></td><td></td><td class="r">{f(t["guide"])}</td></tr>\n'
                 f'<tr><th>Total</th><th class="r">{f(t["tests"])}</th><th class="r">{f(t["source"])}</th><th class="r">{f(t["test_lines"])}</th><th class="r">{f(t["docs"])}</th></tr>\n')
        per100 = round(100 * t["test_lines"] / t["source"])
        return (f'<p>Release {st["tag"][1:]}: {f(t["tests"])} test cases in the crates below, and for every 100 lines of program code there are {per100} lines of test code.</p>\n'
                '<div class="table-responsive">\n<table class="data">\n<thead><tr><th>Crate</th><th class="r">Test cases</th><th class="r">Lines of program code</th>'
                '<th class="r">Lines of test code</th><th class="r">Lines of documentation</th></tr></thead>\n<tbody>\n' + rows + '</tbody>\n</table>\n</div>\n'
                '<p><small>Counted from the release tag by the website&rsquo;s build (build/facts.py): test cases are the <code>#[test]</code> functions; '
                'program code is the non-blank, non-comment lines of Rust and of the CUDA/HIP kernels outside the tests; test code is the lines in test '
                'modules and test files; documentation is the comment lines in the code plus the guide. Blank lines are not counted. The <a href="verification/release-tests.html#automated">Verification page</a> gives a larger number of tests: '
                'what a run of the whole suite reports, with the examples in the documentation and one research project.</small></p>')
    if name == "planned_research":
        # data/studies.json "planned": open questions are research projects (Research page); comparisons with a published answer belong
        # to Verification's table (D48, verification_overview)
        rows = "".join(f'<tr><td>{s["title"]}</td><td>{s["question"]}</td><td>{s["version"]}</td></tr>\n'
                       for s in load("studies.json")["planned"] if s["purpose"] == "Original research")
        return ('<div class="table-responsive">\n<table class="data">\n<thead><tr><th>Research project</th><th>The question</th>'
                '<th style="width:90px">Version</th></tr></thead>\n<tbody>\n' + rows + "</tbody>\n</table>\n</div>")
    if name == "animations":
        return animations()
    if name == "capabilities":
        return capabilities()
    if name == "comparison":
        return comparison()
    if name == "devices":
        return devices()
    if name == "performance_levels":
        return performance_levels()
    if name.startswith("performance_level:"):
        return performance_level(name.split(":")[1])
    if name == "scaling_definitions":
        return scaling_definitions()
    if name in ("scaling_table", "scaling_missing"):
        m = scaling_matrix()
        return None if m is None else (scaling_table if name == "scaling_table" else scaling_missing)(m)
    if name.startswith("measurements_area:"):
        return measurements_area(int(name.split(":")[1]))
    if name == "measurements_runs":
        return measurements_runs()
    if name.startswith("bh0004:"):
        return bh0004(name.split(":")[1])
    if name == "measurements_overview_problems":
        return measurements_overview_problems()
    if name == "measurements_overview_gpus":
        return measurements_overview_gpus()
    if name.startswith("cap:"):
        step = next(s for s in steps if s["step"] == name[4:])
        if "cap" in step:
            return step["cap"].replace("{{prefix}}", prefix)
        return {"done": "Yes", "wip": f'Not yet released (<a href="{prefix}roadmap.html">in development</a>)'}.get(step["pill"], f'Not yet (<a href="{prefix}roadmap.html">roadmap</a>)')
    if name.startswith("fact:"):
        return str(facts[name[5:]])
    raise KeyError(name)


def verdict_errors(p, s):
    """What is wrong with the marks of page p. A typed sentence that states the verdict of a check names it: data-check="stars-2:fail stars-29:pass"
    on its element (or a <span>), the verdict as in data/verification.json with hyphens for spaces; "fluid/exact:pass" speaks of every
    check of that piece and kind. "Verdict:" lines must have the mark, and their pill says the first one's verdict."""
    if "data-check" not in s and "Verdict:" not in s:
        return []
    now = {f'{a["id"]}-{i}': it for a in load("verification.json")["areas"] for i, it in numbered(a["items"])}
    out = []
    for m in re.finditer(r'data-check="([^"]*)"[^>]*>', s):
        said = " ".join(htmlmod.unescape(re.sub(r"<[^>]+>", " ", s[m.end():m.end() + 300])).split())[:70]
        for name, _, verdict in (t.partition(":") for t in m[1].split()):
            its = {k: it for k, it in now.items() if name in (k, f'{it["piece"]}/{it["kind"]}')}
            if not its:
                out.append(f"{p}: data-check names {name}, which does not exist")
            out += [f'{p}: "{said} …" says that {k} has the verdict "{verdict}", data/verification.json says "{it["verdict"].replace(" ", "-")}"'
                    for k, it in its.items() if it["verdict"].replace(" ", "-") != verdict]
    for attrs, pill in re.findall(r'<p([^>]*)><strong>Verdict:</strong> <span class="pill \w+">([^<]*)', s):
        first = re.search(r'data-check="([^:"]+):', attrs)
        if not first or first[1] in now and VERDICT[now[first[1]]["verdict"]][1] != pill:
            out.append(f'{p}: "Verdict: {pill}" ' + (f"is not the verdict of {first[1]}" if first else "has no data-check"))
    return out


def all_facts():
    """data/facts.json with the numbers counted from the other data and read from the release records."""
    facts = load("facts.json")
    facts["gpu_models_tested"] = gpu_models_tested()
    tests = [g.get("tested", {}) for g in load("measurements.json")["gpus"].values()]
    facts["gpu_models_basic"] = sum(bool(t.get("survey")) for t in tests)  # the basic tests of 0.17.1
    facts["gpu_models_earlier"] = facts["gpu_models_tested"] - facts["gpu_models_basic"] - sum(bool(t.get("current")) for t in tests)
    facts["version_short"] = facts["version"].rsplit(".", 1)[0]
    words = "zero one two three four five six seven eight nine ten eleven twelve".split()
    n = len(load("studies.json")["studies"])  # the research projects (open questions); reproductions are under Verification
    facts["research_count"] = words[n] if n < len(words) else str(n)
    n = sum(1 for a in load("verification.json")["areas"] for it in a["items"] if it.get("paper"))  # comparisons with published papers
    facts["comparisons_count"] = words[n] if n < len(words) else str(n)
    papers = [it for a in load("verification.json")["areas"] for it in a["items"] if it.get("paper")]
    facts["criteria_before"] = sum(it["judged"] == "criteria set before the result was known" for it in papers)
    # Home: the "Apples with Apples" comparisons with papers, counted
    v = [it["verdict"] for a in load("verification.json")["areas"] if a["id"] == "benchmarks" for it in a["items"] if it.get("paper")]
    won, opt, lost = sum(x.startswith("pass") for x in v), v.count("pass with option"), v.count("fail")
    facts["apples"] = (f"{words[won]} of the {words[len(v)]} comparisons pass" + (f", {words[opt]} of them only with an option that is off by default" if opt else "")
                       + f"; {words[lost]} miss at least one criterion" + (f"; {words[len(v) - won - lost]} in progress" if len(v) > won + lost else ""))
    # the version whose whole GPU suite last ran on our two cards (data/measurements.json, from the release records)
    for key, card in (("suite_nvidia", "GeForce RTX 4090"), ("suite_amd", "Radeon RX 9070 XT")):
        facts[key] = load("measurements.json")["gpus"][card]["tested"]["code"].rsplit(".", 1)[0]
    passed = [it for it in verification_items() if it["kind"] == "paper" and BUCKET[it["verdict"]] == "pass"]
    facts["papers_passed"], facts["papers_passed_with_test"] = len(passed), sum("tests" in it for it in passed)
    facts |= record_facts()
    for k, q in facts["quoted"].items():      # speeds and memory quoted in several places, each stored once with its version
        if not k.startswith("_"):
            facts |= {f"quoted_{k}": q["value"], f"quoted_{k}_when": f'{q["date"]}, {q["version"]}'}
    bh = load("black_holes_0004.json")
    timed = {(r["layout"], r["cards"].split(" A100")[0]): r for r in bh["setups"] if r["step_s"] and r.get("way") == "in blocks"}
    one, four = timed["B", "1 &times;"], timed["B", "4 &times;"]
    facts["quoted_four_cards"] = f'{one["step_s"][-1] / four["step_s"][-1]:.2f}'
    facts["quoted_four_cards_when"] = f'{four["date"].replace(" Dec ", " December ")}, version {four["version"]}'
    hours = lambda name: sum(p["lasts_M"] * t for p, t in zip(bh["layouts"][name]["phases"], timed[name, "RTX 4090 + RX 9070 XT"]["step_s"]) if p["lasts_M"]) / bh["layouts"][name]["coarse_step_M"] / 3600
    facts |= {"quoted_own_small_hours": f'{hours("A"):.1f}', "quoted_own_large_hours": f'{hours("B"):.2f}'}
    return facts


def build(check=False):
    facts = all_facts()
    if not os.path.exists(MATRIX):
        print(f"notice: no {MATRIX}: the scaling table and its list of missing work stay as committed")
    header, footer = partial("header.html"), partial("footer.html")
    stale, wrong = [], []
    written = {**release_pages(), **measurements_pages()}  # pages generated whole: their text replaces the file's before the shared parts are filled in
    for p in sorted({*pages(), *written}):
        path = os.path.join(ROOT, p)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        depth = p.count(os.sep)
        prefix = "../" * depth
        cur = section(p)
        CURRENT["page"] = p.replace(os.sep, "/")
        s = written.get(p, old)
        # canonical address and link preview (partials/head.html), from the page's own title and description
        CURRENT["url"] = "https://numericalsolution.com/" + ("" if CURRENT["page"] == "index.html" else CURRENT["page"])
        CURRENT["title"] = re.search(r"<title>(.*?)</title>", s, flags=re.S)[1].strip()
        found = re.search(r'<meta name="description" content="([^"]*)"', s)
        CURRENT["description"] = found[1] if found else CURRENT["title"]
        h = header.replace("{{prefix}}", prefix)
        for label in LABELS:
            h = h.replace(f"{{{{cur:{label}}}}}", ' aria-current="page"' if label == cur else "")
        s = re.sub(r'<header class="site-header">.*?</header>', lambda m: h, s, count=1, flags=re.S)
        s = re.sub(r'(<main[^>]*>)(<a id="text" tabindex="-1"></a>)?', r'\1<a id="text" tabindex="-1"></a>', s, count=1)  # where "Skip to the text" leads
        s = re.sub(r"<video (?![^>]*\bcontrols\b)", "<video controls ", s)  # every film can be stopped
        s = re.sub(r'<footer class="site-footer">.*?</footer>', lambda m: footer.replace("{{prefix}}", prefix), s, count=1, flags=re.S)

        def gen(m):
            if m.group(1) == "releases_overview" and "<table" in m.group(0) and not os.path.isdir(RECORDS):
                return m.group(0)
            if m.group(1).startswith("fact:") and m.group(1)[5:] not in facts and release_records() is None:
                return m.group(0)
            body = render(m.group(1), prefix, facts)
            if body is None:  # its source is not there: the committed text stays
                return m.group(0)
            body = re.sub(r"\{\{(\w+)\}\}", lambda x: str(facts[x.group(1)]), body)
            if m.group(1).startswith("scaling_"):  # the code repository's table says "since 0.18" also while 0.18 is still to come
                body = re.sub(r"[Ss]ince (\d+\.\d+)\b", lambda x: f'{"With" if x.group(0)[0] == "S" else "with"} <a href="roadmap.html#v{x.group(1)}">{x.group(1)}, not released yet,</a>' if on_main(x.group(1), facts) else x.group(0), body)
            # links inside data entries are written relative to the site root
            if prefix and m.group(1) not in ("head",):
                body = re.sub(r'href="(?!https?:|mailto:|#|\.\./)([^"]+)"', lambda x: f'href="{prefix}{x.group(1)}"', body)
            inline = m.group(1).startswith(("fact:", "cap:", "way_count:", "release_latest_tests"))
            return f"<!-- gen:{m.group(1)} -->" + (body if inline else "\n" + body + "\n") + f"<!-- /gen:{m.group(1)} -->"
        s = re.sub(r"<!-- gen:([\w: -]+) -->.*?<!-- /gen:\1 -->", gen, s, flags=re.S)
        wrong += verdict_errors(p, s)
        if s != old:
            stale.append(p)
            if not check:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                open(path, "w", encoding="utf-8").write(s)
    if release_records() is not None:  # no run may be lost between the pages
        on = lambda p: open(os.path.join(ROOT, p), encoding="utf-8").read().split('id="runs"' if "releases" in p else "<main>", 1)[-1].count("<tr><td><details>")
        d = load("measurements.json")
        runs = measurement_runs(d)
        n = [on(p) for p in sorted({*measurements_pages(), *(f"verification/releases/{run_release(r)}.html" for r in runs if r["problem"] == "release")})]
        assert sum(n) == len(runs), f"{len(runs)} runs in the data, {sum(n)} on the pages: {n}"
    if not any(on_main(r["version"], facts) for rows in ("verification", "scalability", "performance") for r in load("pending.json")[rows]):
        print("notice: every result of data/pending.json is released: look for 'not released yet' and 'still to come' in the pages")
    if wrong:
        print("\n".join(wrong) + "\nsentences that contradict the data: correct each and its data-check")
        return 1
    if check and stale:
        print("out of date:", ", ".join(stale))
        return 1
    print(("checked " if check else "built ") + f"{len(pages())} pages" + (f", rewrote {len(stale)}" if not check else ""))
    return 0


if __name__ == "__main__":
    sys.exit(build("--check" in sys.argv))
