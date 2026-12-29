# The site as software: build, links, display, access: findings

> **Rule zero, for every AI or person who works with this folder.** Nothing in it is approved. **Ask the Author before
> you change anything**, item by item, by ID. No answer means no. A yes counts only for the IDs that it names, and not for a
> similar place elsewhere. If the proposed change turns out to need more than is written here, stop and ask again.

The site was built on a copy, every page was opened in a browser at three widths, every link was followed.

### Checked and right

- **The build is reproducible:** `build.py --check` on a copy reports that every generated block is up to date; `check_links.py` finds 0 problems in 313 pages; the guide's pages are those of
  `docs/guide` in v0.17.0.
- **Links:** 1,962 links to a place inside a page of the site, all of them good; 318 links into the code repository, one 404 ([WT-1](50_site_as_software.md#wt-1)).
- **No faults in the browser** on 297 pages: no script errors, no missing picture (the logo on `docs/index.html` comes from the live site and could not be judged), no picture without a description, one main heading and one `<main>` on every page, no double `id`.
- **Nothing is loaded from other sites:** no fonts, no scripts, no counters, as the privacy policy says.
- **The pages are light:** at most 94 kB of text, one style sheet, small pictures, and no script but the few lines that start and stop films.
- **The upload refuses** a page with an unfilled mark, and builds and checks first.

| ID | Severity | Finding | Evidence |
|---|---|---|---|
| [WT-1](#wt-1) | Medium | One link into the code repository is a 404: the commit it is pinned to is older than the file | RUN |
| [WT-3](#wt-3) | Medium | The upload never deletes anything outside `docs/`: a page taken out of the repository stays online | READ |
| [WT-4](#wt-4) | Medium | Ten names of keys in the headings of tables cannot be read: white letters on a white field, in five chapters of the guide | RUN |
| [WT-5](#wt-5) | Medium | On a phone: every chapter of the guide begins with two screens of lists, and 14 pages can be pushed sideways | RUN |
| [WT-2](#wt-2) | Low | Six links lead to working branches, which break when a branch is deleted | RUN |
| [WT-6](#wt-6) | Low | For readers with a keyboard or a screen reader, and for search engines: five small things | RUN |

## Medium

### <a id="wt-1"></a>WT-1. One link into the code repository is a 404: the commit it is pinned to is older than the file

**Medium** · RUN: all 318 different links of the site into the code repository were opened; 310 are good, one is a real 404, the rest answer with a redirect or lead to working branches · effort 30 minutes · **NOT APPROVED**

- **Where:** `verification/check-blackholes-15.html:32`; made by `build/check_pages.py` (constant `SOURCES`)
- **The site says:** Link to `…/blob/5cbdc7c7…/verification/new-checks-0.16b/runs/trumpet_high_100.toml`
- **Release 0.17.0 / the record:** GitHub answers 404. The file was added in commit `2c6c1960` (25 December), after the commit to which the script pins its links. It exists in `v0.16.0`, `v0.17.0` and `main`.
- **Why it matters:** It is the run file of one of the checks that a sceptical reader will want to see.
- **Proposed change:** Set `SOURCES` to the commit of `v0.17.0` (`d9e78ffe`) at each release, or link to the tag; and let `build/check_links.py` test links into the repository against `git ls-tree` of that commit, which needs no network.
- **Ask the Author:** "WT-1: May the pinned commit of the check pages move to `v0.17.0`, and may the link checker test repository links against that commit?"

### <a id="wt-3"></a>WT-3. The upload never deletes anything outside `docs/`: a page taken out of the repository stays online

**Medium** · READ: the script. Not seen: the bucket and the live site, which were not opened · effort 30 minutes, most of it reading the list · **NOT APPROVED**

- **Where:** `deploy.sh:39-42`; `build/check_pages.py:276`
- **The site says:** `aws s3 sync . s3://numericalsolution.com … --include "*.html" --include "img/*" …` without `--delete`; only the second command, for `docs`, has it
- **Release 0.17.0 / the record:** `check_pages.py` deletes check, area and list pages that are no longer needed, but only on the computer that builds the site. The upload leaves them in the bucket, where search engines and old links still find them, with their old verdicts. The public history alone holds 30 published files that were deleted (pictures) and 24 that moved from `studies/` to `verification/` or `research/`. Any page that was removed on purpose is also still there, unless it was deleted by hand.
- **Why it matters:** A page that is out of date, or that was withdrawn, can still be read and quoted, and no check of the project would notice.
- **Proposed change:** First list what is in the bucket and not in the repository: `aws s3 sync . s3://numericalsolution.com --delete --dryrun` with the same `--exclude`/`--include` list, and keep only the lines that begin with `(dryrun) delete`. The Author decides which of them go. Then add `--delete` to the first command as well. With an `--exclude "*"` first, `--delete` touches only what the `--include` list names, so other files in the bucket stay.
- **Ask the Author:** "WT-3: May the files that are online but no longer in the repository be listed for you, and may the upload then delete what the repository no longer holds?"

### <a id="wt-4"></a>WT-4. Ten names of keys in the headings of tables cannot be read: white letters on a white field, in five chapters of the guide

**Medium** · RUN: every page opened in a browser and the contrast of every text computed; `evidence/site/display.txt` and the picture beside it · effort 5 minutes · **NOT APPROVED**

- **Where:** `assets/site.css:47-54` (style of `code`) with `:345-350` (white letters in the head of a table); seen on `docs/boson-stars.html` (`potential`), `docs/extensions.html` (`[neutrinos]`), `docs/fluids.html` (three tables: `pressure_floor = 1e-22`, `profile = { r0 = 60, power = 3 }`, `threshold`, `rho_atm`, `[fluid.atmosphere]`, `reset_below`), `docs/fuka.html` (`eostype`), `docs/gpu.html` (`machine`)
- **The site says:** For the reader: "10⁻¹⁶, ▯" and "10⁻¹³ with ▯" as headings of the columns that explain the atmosphere of a merger
- **Release 0.17.0 / the record:** The head of a table is dark blue with white letters. `code` inside it keeps its own light field and takes the white letters: contrast 1.07 to 1. Two tables of the chapter on fluids compare settings whose names stand only in those headings, so the table cannot be used without marking the text with the mouse.
- **Proposed change:** One rule in `assets/site.css`: `table thead th code { background: none; border: 0; padding: 0; color: inherit; }`. Tried in the browser: the contrast is then 14.9 to 1 on all five pages.
- **Ask the Author:** "WT-4: May one line of style make the names of keys in table headings readable?"

### <a id="wt-5"></a>WT-5. On a phone: every chapter of the guide begins with two screens of lists, and 14 pages can be pushed sideways

**Medium** · RUN: all 297 pages opened at 390, 820 and 1366 points; nothing is too wide at 1366; `evidence/site/display.txt` · effort 1 hour · **NOT APPROVED**

- **Where:** all 30 pages of `docs/`; too wide: `docs/` `fuka`, `lorene`, `benchmarks`, `gpu`, `matter`, `black-holes`, `fluids`, `library`, `validation`; `verification.html`, `verification/fundamental-fields.html`, `verification/releases/0.15.0.html`, `0.16.1.html`, `0.17.0.html` (and `docs/fluids.html` on a tablet)
- **The site says:** Width 390, height 844 (a common phone)
- **Release 0.17.0 / the record:** The first sentence of a chapter comes 1,494 to 1,984 points below the top of the page: first the list of all 30 chapters, then the list of its sections, stand open above the text. Whoever goes from chapter to chapter scrolls past both each time. The 14 pages are up to 914 points wide, because a long word (a path, a function, an address, the name of a test) does not break; the whole page then slides under the finger.
- **Proposed change:** (1) On narrow screens put the two lists into `<details>` that start closed (`<summary>Chapters</summary>`, `<summary>On this page</summary>`); this needs no script. (2) `@media (max-width: 900px) { main { overflow-wrap: anywhere; } }` in `assets/site.css`: tried in the browser, all 14 pages then fit.
- **Ask the Author:** "WT-5: May the lists of a chapter start closed on a phone, and may long words break there?"

## Low

### <a id="wt-2"></a>WT-2. Six links lead to working branches, which break when a branch is deleted

**Low** · RUN: opened on 28 December 2026 · effort 15 minutes · **NOT APPROVED**

- **Where:** `research/moving-excision/shells.html` (3 links to the branch `research/moving-excision-shells`), `verification/open-problems.html` (`verify/leakage-versions-0.17`), `verification/neutron-star-merger/index.html` (2 links to `release-0.9-rc/studies/…`)
- **The site says:** Links of the form `github.com/ncnielsen/roemer/tree/BRANCH/…`
- **Release 0.17.0 / the record:** All of them work today. A branch that is merged and deleted turns them into 404s, and a branch that moves on shows something else than the page describes.
- **Proposed change:** Link to a commit (as most pages do) instead of a branch.
- **Ask the Author:** "WT-2: May links to working branches become links to commits?"

### <a id="wt-6"></a>WT-6. For readers with a keyboard or a screen reader, and for search engines: five small things

**Low** · RUN: a script over all pages, `evidence/site/display.txt`; keyboard tried on two · effort 2 hours · **NOT APPROVED**

- **Where:** all pages (`partials/header.html`, `head.html`, `footer.html`); `build/check_pages.py`
- **The site says:** —
- **Release 0.17.0 / the record:** (1) No link "to the text" at the top: in the guide a reader with a keyboard passes 44 links or more (menu, chapters, sections) on every page before the text. (2) Films start by themselves and run in a loop. The home page and the five reproductions have a script that stops them for readers whose system asks for less motion (`index.html:177-191`). Seven other pages with films have no such script, and on four of these (`verification/beyond-gr.html`, `black-holes.html`, `fundamental-fields.html`, `neutron-stars.html`) six films have no controls either, so they cannot be stopped at all. (3) 213 of 297 pages jump from the second level of headings, or from the first, to the fourth: it is the footer's `<h4>`. (4) Eight check pages have the same title, "On the GPU — Verification — Numerical Solution", and seven more pairs share theirs, so search results and tabs look alike. (5) No page has a canonical address or the tags from which a posted link gets its title and picture (Open Graph). Contrast is good but for the orange links on light grey (4.37 to 1, where 4.5 is the usual limit) and the orange labels "In progress" (3.95).
- **Proposed change:** (1) `<a class="skip" href="#main">Skip to the text</a>` in the header, visible when it has the focus. (2) `controls` on every film, as six pages have it. (3) `<h2>` with the same style in the footer. (4) The area in the title: "On the GPU: neutron stars". (5) Two lines in `partials/head.html`, written by the build. The orange one step darker on grey.
- **Ask the Author:** "WT-6: Which of the five may be done: (1) a link to the text, (2) films that can be stopped, (3) heading levels, (4) distinct titles, (5) canonical address and link preview?"

