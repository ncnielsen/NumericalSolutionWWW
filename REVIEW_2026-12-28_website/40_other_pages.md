# Home, Software, Roadmap, Releases, Research, About, legal pages: findings

> **Rule zero, for every AI or person who works with this folder.** Nothing in it is approved. **Ask the Author before
> you change anything**, item by item, by ID. No answer means no. A yes counts only for the IDs that it names, and not for a
> similar place elsewhere. If the proposed change turns out to need more than is written here, stop and ask again.

Read completely: Home, Software, Get started, Features, Comparison, Releases, Licence, Research with its three project pages, Roadmap with its history, About,
Animations, Terms, Privacy, 404 and the "moved" pages. Compared with `data/verification.json`, `data/capabilities.json`, the changelog, the release records, the branches of the research
projects, crates.io and PyPI.

**The pattern behind most findings:** the pages that are built from data are right. What is written by hand (`software.html:101-104`, `releases.html:61-64`, `index.html:133-134`,
`about.html:57`) or in a long table cell (`data/capabilities.json`) is updated in one place and stays old in another. One paragraph is now on two pages in two states ([WP-2](40_other_pages.md#wp-2), [WP-3](40_other_pages.md#wp-3)).

### Checked and right

- **The counts**: 36 comparisons with papers (16 passed, 17 failed, 3 in progress), 54, 4 and 30 of the other kinds follow from the data, on every page that shows them.
- **1,339 test cases, 87,983 lines** and the table by crate (`software.html:79-88`) follow from the tag; 25 releases have 25 tags; 2,970 commits agree with the repository (2,969 at the tag).
- **Python on Get started**: the four lines were run with the package from PyPI and give what the page promises. Wheels for Linux x86_64 and Python 3.9 and newer: right. Rust 1.88: right.
- **"About two and a half minutes on a laptop"** for the first run: 157 s here on 4 cores.
- **Privacy policy and About**: no page of the repository sets a cookie, uses local storage or loads a font, a script or an image from another server.
- **Licence page and `CITATION.cff`** agree.
- **The research pages** agree with the results on their branches (orders, errors, times); only one sentence about 0.16 is old ([WP-8](40_other_pages.md#wp-8)).
- **The history of the comparisons** (33, 34, 35, 36 with their passes and failures, `roadmap.html:172-179`) adds up.

| ID | Severity | Finding | Evidence |
|---|---|---|---|
| [WP-1](#wp-1) | High | The home page says the pass marks were "fixed before the run" and names four examples; for three of them the site's own data say the opposite | CHECKED |
| [WP-2](#wp-2) | High | The cosmology comparison has three different states: failed on Software, in progress on Releases and in the Roadmap's 0.11 row, passed on Verification and Features | CHECKED |
| [WP-3](#wp-3) | High | Releases opens with four paragraphs from release 0.14 as if they were current: two faults "not yet repaired" that were repaired, a collision that "failed" and now passes | CHECKED |
| [WP-4](#wp-4) | Medium | Home: "two of the eight checks pass, six miss at least one mark"; it is three and five | CHECKED |
| [WP-5](#wp-5) | Medium | One run on several cards has worked since 25 December; six places still call it the next step, leave it out, or say it has not run on real cards | CHECKED |
| [WP-6](#wp-6) | Medium | Home: "two of them with the whole suite of 0.15"; since then 0.17 on the NVIDIA card and 0.16 on the AMD card | CHECKED |
| [WP-7](#wp-7) | Medium | Features calls the magnetic outer boundary "a fault not yet repaired" and plans runs of its repair that have been made | CHECKED, READ |
| [WP-8](#wp-8) | Medium | Moving excision "is meant for 0.16 … if not, 0.16 comes without it": 0.16 and 0.17 have come without it; the sentence stands twice in one paragraph | CHECKED |
| [WP-9](#wp-9) | Medium | "25 releases on crates.io": crates.io holds two versions, 0.16.1 and 0.17.0; the crates named in the history no longer exist | RUN |
| [WP-10](#wp-10) | Low | "Tens of trillions of operations per second" is the card's figure for single precision; Roemer computes in double precision, about one trillion on an RTX 4090 | READ |
| [WP-11](#wp-11) | Low | Get started: `cargo test --release` without a word on its time (50 minutes on a 16-core desktop), and a history of releases on the start page | CHECKED, RUN |
| [WP-12](#wp-12) | Low | "Validated" is still used outside the guide in the meaning that D83 gave up | CHECKED |
| [WP-13](#wp-13) | Low | Comparison: "GPU: Yes, for everything that evolves the equations" is not quite so, and the speeds are from before 0.17 | CHECKED |
| [WP-14](#wp-14) | Low | Two news items on the home page: the older one says "Why is not known", the one above it gives the reason | READ |
| [WP-15](#wp-15) | Low | Terms: "Automated access is permitted only where we have documented an interface for it", while robots.txt allows everything | CHECKED |
| [WP-16](#wp-16) | Low | Small slips on these pages | CHECKED, READ |
| [WP-17](#wp-17) | Low | Three statements that a visitor cannot follow up | CHECKED |

## High

### <a id="wp-1"></a>WP-1. The home page says the pass marks were "fixed before the run" and names four examples; for three of them the site's own data say the opposite

**High** · CHECKED: all 36 rows, by script · effort 10 minutes · **NOT APPROVED**

- **Where:** `index.html:133` (card "Verification", written by hand)
- **The site says:** "Published papers reproduced, area of physics by area of physics, with pass marks fixed before the run: unstable stars, merging black holes and neutron stars, cosmology."
- **Release 0.17.0 / the record:** `data/verification.json`, field `judged`: unstable star, black-hole binary and neutron-star merger: "criteria set after an earlier result was known". Only cosmology: "criteria set before the result was known". Of all 36 comparisons with papers 17 have marks set before the result, 15 after an earlier result was known, 3 were judged again by the same marks after a failure, and for one the criterion was changed after a miss. `verification.html:66` says it honestly: "Eighteen older checks got their criteria when the results were already known".
- **Why it matters:** It is the first sentence about trust that a visitor reads, and a critic can refute it from the site's own tables in a minute. The true sentence is good enough.
- **Proposed change:** "Published papers reproduced, area of physics by area of physics, with pass marks from the papers: the unstable star, merging black holes and neutron stars, cosmology. For half of the comparisons the marks were fixed before the run, for the older ones when a first result was known; each page says which. Passed or failed, every result is there."
- **Earlier review:** W-9 asked for one sentence on criteria fixed beforehand; this place was left.
- **Ask the Author:** "WP-1: May the home page say that only about half of the comparisons had their pass marks fixed before the run?"

### <a id="wp-2"></a>WP-2. The cosmology comparison has three different states: failed on Software, in progress on Releases and in the Roadmap's 0.11 row, passed on Verification and Features

**High** · CHECKED: the row, its record `verification/cosmology-fine-grid/results/README.md`, the pages · effort 20 minutes · **NOT APPROVED**

- **Where:** `software.html:103`, `releases.html:63`, `roadmap.html:117` (`data/versions.json`, 0.11, two cells)
- **The site says:** Software: "this does not count as a pass. The run that decided failed on 25 December". Releases and Roadmap: "this comparison is in progress", "still in progress (corrected on 24 December)"
- **Release 0.17.0 / the record:** It passed on the evening of 25 December, on the paper's own grid of 512³ points (peak +4.2 %, total +0.9 %): row `cosmology-3`, `verification/scalar-induced-gw/index.html:133`, `features.html:66`, `roadmap.html:172`. The run that failed that morning was the one on 256³ points. The article itself opens with the same old sentence ([WV-20](20_verification.md#wv-20)).
- **Why it matters:** The page "Software" tells a possible user of a failure that no longer stands, and hides one of the project's best results.
- **Proposed change:** One text for both pages: "Release 0.11 missed one of its two cosmology comparisons on 256³ points (peak 10.1 % too low, 7.5 % allowed), and so did a blind run on that grid. On the paper's own grid of 512³ points it passes (25 December)." In the Roadmap's 0.11 row add: "passed on 25 December on the paper's grid of 512³ points".
- **Ask the Author:** "WP-2: May Software, Releases and the Roadmap's 0.11 row say that the cosmology comparison passes since 25 December on the paper's grid of 512³ points?"

### <a id="wp-3"></a>WP-3. Releases opens with four paragraphs from release 0.14 as if they were current: two faults "not yet repaired" that were repaired, a collision that "failed" and now passes

**High** · CHECKED: both pages, changelog 0.15.0 and 0.16.0, the row · effort 20 minutes · **NOT APPROVED**

- **Where:** `releases.html:61-64` (written by hand; between "Coming next" and the list that starts with 0.17.0)
- **The site says:** "Before you use it for science: … waves read at one radius are too large (7 % at r = 30M): two faults not yet repaired." "AMD cards: one is tested with this version". "Read the Known limitations of release 0.14". "The head-on collision … failed on 24 December". "Releases 0.11 to 0.14 change nothing here."
- **Release 0.17.0 / the record:** Waves at one radius: repaired in 0.15. The outer boundary for magnetic fields: an option since 0.15. AMD: the whole suite with 0.16. The head-on collision passes since 26 December (row `blackholes-5`: +0.9 % and −0.6 %). The link "Known limitations of release 0.14" leads to those of 0.17. `software.html:101-104` has the current wording of the same four paragraphs.
- **Why it matters:** A reader who comes for the newest release meets three releases old warnings above it, and cannot tell which hold.
- **Proposed change:** Take the four paragraphs off `releases.html` and put one line there: "Before you use it for science, read what is open: Software and Known limitations." If they are to stand on both pages, keep the text once (a partial or a field in `data/`), so that a release changes one place.
- **Earlier review:** W-16 (each fact once) and W-11; neither was accepted in D83. Here the second copy has become wrong.
- **Ask the Author:** "WP-3: May the four paragraphs of release 0.14 at the top of Releases be replaced by one line that leads to the current warnings on Software?"

## Medium

### <a id="wp-4"></a>WP-4. Home: "two of the eight checks pass, six miss at least one mark"; it is three and five

**Medium** · CHECKED: rows `benchmarks-1` to `-7` and `-14` · effort 10 minutes · **NOT APPROVED**

- **Where:** `index.html:92` (`data/capabilities.json`, area 1, `card.text`)
- **The site says:** "Z4c and CCZ4 are run on all the community 'Apples with Apples' tests: two of the eight checks pass, six miss at least one mark"
- **Release 0.17.0 / the record:** `verification/spacetime-benchmarks.html:37` and the data: three of the eight pass, one of them only with an option that is off by default; five fail.
- **Proposed change:** "three of the eight comparisons pass, one of them only with an option that is off by default; five miss at least one mark". Better: let `build.py` count, as it does for the tally above.
- **Ask the Author:** "WP-4: The home page says that two of the eight "Apples with Apples" comparisons pass and six miss a mark; the data say three and five. May it be corrected?"

### <a id="wp-5"></a>WP-5. One run on several cards has worked since 25 December; six places still call it the next step, leave it out, or say it has not run on real cards

**Medium** · CHECKED: `benchmarks/runs/several_cards/results/README.md` and the pages · effort 30 minutes · **NOT APPROVED**

- **Where:** `index.html:134`; `about.html:57`; `features.html:69` (`data/capabilities.json`, GPUs, `now`); `software.html:59`; `roadmap.html:121` (`data/versions.json`, 0.15); `releases.html:70` (changelog 0.15.0)
- **The site says:** Home: "Five levels: … distributed cluster and, next, domain decomposition". About: "next, neutron stars and cosmology over many GPUs". Features: "One black-hole run on the cards of two computers" and nothing on several cards in one. Software: "on one consumer graphics card …; independent runs spread over the machines at hand". Roadmap, 0.15: "it has not run on real ones"
- **Release 0.17.0 / the record:** On 25 December release 0.15.0 ran black holes, magnetised neutron stars with neutrinos, boson and Proca stars and cosmology on one to four A100 cards, up to 3.99 times as fast as on one, no value different (`scalability/multi-gpu.html:528-536`, `comparison.html:67`, `roadmap.html:69-73, 85`). See also [WS-3](30_scalability_performance.md#ws-3) and [WS-7](30_scalability_performance.md#ws-7).
- **Why it matters:** It is one of the four things that set the software apart, and the home page puts it in the future.
- **Proposed change:** Home: "Five levels, from the processor to one run on several graphics cards". About: "One run can also use several cards: up to four in one computer, and for black holes the cards of two computers." Features: add the sentence of `comparison.html:67`. Software: the same in half a line. In the 0.15 row of the Roadmap add "(it ran on four real cards on the day of the release)". The changelog stays as it is.
- **Ask the Author:** "WP-5: May Home, About, Features, Software and the Roadmap's 0.15 row say that one run on several cards works, with what was tested?"

### <a id="wp-6"></a>WP-6. Home: "two of them with the whole suite of 0.15"; since then 0.17 on the NVIDIA card and 0.16 on the AMD card

**Medium** · CHECKED: `benchmarks/release_records/0.16.0.json`, `0.17.0.json` · effort 10 minutes · **NOT APPROVED**

- **Where:** `index.html:96` (`data/capabilities.json`, GPUs, `card.text`)
- **The site says:** "33 models tested, two of them with the whole suite of 0.15 (RTX 4090, Radeon RX 9070 XT)"
- **Release 0.17.0 / the record:** The release records: the RTX 4090 ran the whole suite of 0.17.0 (303 tests, one of 304 missed a limit of speed), the RX 9070 XT that of 0.16 on 27 December (410 tests) and only parts of 0.17.
- **Proposed change:** "33 models tested; the whole suite ran on an RTX 4090 with 0.17 and on a Radeon RX 9070 XT with 0.16". Take the versions from the release records, so that a release changes them.
- **Ask the Author:** "WP-6: May the home page name 0.17 for the RTX 4090 and 0.16 for the RX 9070 XT?"

### <a id="wp-7"></a>WP-7. Features calls the magnetic outer boundary "a fault not yet repaired" and plans runs of its repair that have been made

**Medium** · CHECKED: the branch's record; READ: the cells · effort 10 minutes · **NOT APPROVED**

- **Where:** `features.html:64` (`data/capabilities.json`, "Neutron stars and matter", `now` and `next`)
- **The site says:** "the outer boundary makes a spurious magnetic field, a fault not yet repaired (what to do)"; next: "The repaired outer boundary for magnetic fields (an option since 0.15) on a real card and in a binary"
- **Release 0.17.0 / the record:** The two cells contradict each other. The repair is an option since 0.15, `[fluid.magnetic] outer_boundary = "gradient"`, as `software.html:102` says. On 26 December it ran on a real card, where the single star met its marks, and in a binary to t = 1600, which missed four marks set before the runs (branch `verify/gradient-edge-0.16`, [WD-20](10_docs.md#wd-20)). So the runs are made, and the option stays an option.
- **Proposed change:** now: "the outer boundary makes a spurious magnetic field unless the option `outer_boundary = \"gradient\"` is set (since 0.15)". next: "The outer boundary for magnetic fields: whether the option becomes the default", or what the Author plans.
- **Ask the Author:** "WP-7: May Features name the option that avoids the spurious magnetic field, and drop the planned runs that were made on 26 December?"

### <a id="wp-8"></a>WP-8. Moving excision "is meant for 0.16 … if not, 0.16 comes without it": 0.16 and 0.17 have come without it; the sentence stands twice in one paragraph

**Medium** · CHECKED: changelog, branch `research/moving-excision-shells` · effort 10 minutes · **NOT APPROVED**

- **Where:** `research/moving-excision/index.html:125` (twice), `research/moving-excision/shells.html:107`
- **The site says:** "No release has excision for moving holes yet. It is meant for 0.16, if it works; if not, 0.16 comes without it."
- **Release 0.17.0 / the record:** 0.16.0 (26 December) and 0.17.0 (28 December) do not have it; the Roadmap puts what builds on it "after 1.0" (`roadmap.html:81`). The branch has nothing newer than 25 December, so the results on the page are current.
- **Proposed change:** "No release has excision for moving holes yet, and no version is set for it." Once per page.
- **Ask the Author:** "WP-8: Two pages say that moving excision is meant for 0.16. May they say that no version is set for it, or which one is it?"

### <a id="wp-9"></a>WP-9. "25 releases on crates.io": crates.io holds two versions, 0.16.1 and 0.17.0; the crates named in the history no longer exist

**Medium** · RUN: the public interfaces of crates.io and PyPI, 28 December 2026 · effort 20 minutes · **NOT APPROVED**

- **Where:** `about.html:104`; `roadmap.html:146` and `:162` (`data/news.json`); `releases.html:68, 85, 88, 89`; `data/roadmap.json:4, 39, 45, 51, 57, 63` (text not shown on any page now)
- **The site says:** "25 releases on crates.io"; "now published on crates.io … among them numerical-relativity (the core), numerical-relativity-gpu and the program nr-run, installed with cargo install nr-run"
- **Release 0.17.0 / the record:** On 28 December crates.io lists 0.16.1 and 0.17.0 for `roemer`, `roemer-core` and `roemer-gpu`, and answers "does not exist" for `numerical-relativity`, `numerical-relativity-gpu`, `nr-run` and `nr-farm`. PyPI has `roemer` from 0.8.2 on. The code repository has all 25 tags.
- **Why it matters:** A reader who looks finds two versions and wonders about the other 23. A reader who needs an older one (0.15 to continue an old checkpoint, say) looks in the wrong place.
- **Proposed change:** About: "25 releases". On Releases one sentence: "crates.io has the versions from 0.16.1 on, PyPI those from 0.8.2 on, GitHub every one as a tag: `cargo install --git https://github.com/ncnielsen/roemer --tag v0.15.0 …`" (try the command before printing it). In the history entry of 11 December add "(replaced since by the crate roemer)".
- **Ask the Author:** "WP-9: May About say "25 releases" without crates.io, and may Releases say where older versions can be had?"

## Low

### <a id="wp-10"></a>WP-10. "Tens of trillions of operations per second" is the card's figure for single precision; Roemer computes in double precision, about one trillion on an RTX 4090

**Low** · READ · effort 10 minutes · **NOT APPROVED**

- **Where:** `about.html:72`
- **The site says:** "A modern consumer graphics card does tens of trillions of operations per second and costs as much as a laptop."
- **Release 0.17.0 / the record:** `scalability/gpus.html:61`: "Double precision throughout". Consumer cards are much slower there (1/64 of single precision on NVIDIA's of the last generations). An RTX 4090 does about 82 trillion operations per second in single and about 1.3 trillion in double precision (from the maker's data, by memory: no source could be opened here).
- **Proposed change:** "does more than a trillion double-precision operations per second" with a link to the table of cards; or give what matters: one card replaces how many processor cores, once [WS-1](30_scalability_performance.md#ws-1) is measured.
- **Ask the Author:** "WP-10: May About name the card's speed in double precision, the one Roemer uses?"

### <a id="wp-11"></a>WP-11. Get started: `cargo test --release` without a word on its time (50 minutes on a 16-core desktop), and a history of releases on the start page

**Low** · CHECKED: `benchmarks/release_records/0.17.0.json`; RUN: the build · effort 20 minutes · **NOT APPROVED**

- **Where:** `get-started.html:118, 126-131, 134`
- **The site says:** `cargo test --release            # GPU tests are skipped without a GPU`; a list "New in 0.17", "New in 0.15", …; "Coming next" leads to `releases.html#next`
- **Release 0.17.0 / the record:** The release record of 0.17.0: 3,001.5 s for the tests alone on a Ryzen 9 7950X3D with 12 threads. Building the tests of `roemer-core` alone took 36 minutes here (4 cores, two of them busy). The list has no 0.16 and grows with every release, though Releases has it. "Coming next" leads to "Nothing is under way between releases at the moment" while the Roadmap plans 0.18.
- **Why it matters:** A newcomer who follows the page starts a test run of an hour or more without warning. It is not needed to use the program.
- **Proposed change:** "`cargo test --release` takes about an hour on a fast desktop; a quick check: `cargo test --release -p roemer`" (choose the short command and time it). Replace the "New in" lines by one link to Releases. Let "Coming next" lead to the Roadmap.
- **Ask the Author:** "WP-11: May Get started warn how long the tests take, and lose its list of what was new in older releases?"

### <a id="wp-12"></a>WP-12. "Validated" is still used outside the guide in the meaning that D83 gave up

**Low** · CHECKED: search over all pages; quotations of old release notes (`releases.html:73, 87`, the history on the Roadmap) are left out · effort 30 minutes · **NOT APPROVED**

- **Where:** `software.html:102`; `features.html:37, 64`; `comparison.html:65`; `get-started.html:125, 130`; `roadmap.html:118, 119`; `verification/beyond-gr.html:116`; `verification/fundamental-fields.html:81, 88, 89`; `releases.html:62`
- **The site says:** "The gravitational-wave memory is validated at one worldtube only, and superradiance at one configuration, narrowly." "Magnetic fields are not validated against a published merger"
- **Release 0.17.0 / the record:** W-20 was accepted: the site's word is "compared with …: passed". The guide has the same rest ([WD-23](10_docs.md#wd-23)).
- **Proposed change:** "The gravitational-wave memory passes its comparison at one worldtube only, superradiance at one configuration, narrowly." "One comparison with a published magnetised merger: failed."
- **Ask the Author:** "WP-12: May "validated" be replaced on Software, Features, Comparison, Get started, the Roadmap and two verification pages too, as decided for W-20?"

### <a id="wp-13"></a>WP-13. Comparison: "GPU: Yes, for everything that evolves the equations" is not quite so, and the speeds are from before 0.17

**Low** · CHECKED: the scaling matrix, changelog 0.17.0 · effort 10 minutes; the measurement half an hour with the card · **NOT APPROVED**

- **Where:** `comparison.html:66, 68, 78` (`data/comparison.json`, `data/capabilities.json` `short`)
- **The site says:** "Yes, for everything that evolves the equations: black holes, moving and adaptive refinement, …"; "Results identical to the processor's to the last bit"; "One RTX 4090: 15 to 18 million"
- **Release 0.17.0 / the record:** Two things run on the processor only: the hyperboloidal slices and the expanding exterior of cosmology (`features.html:69`, `roadmap.html:90`). The performance row is dated and sourced, as W-17 asked: 0.13 to 0.15. With 0.17 the RTX 4090's step is 1.16 to 1.28 times as fast.
- **Why it matters:** On this page every word is weighed by the people behind the other codes.
- **Proposed change:** "Yes, for everything but two experimental parts (hyperboloidal slices, an expanding exterior for cosmology)". Measure the RTX 4090's row once with 0.17 and give the new range.
- **Ask the Author:** "WP-13: May the comparison name the two parts that run on the processor only, and may its own speed be measured again with 0.17?"

**A suggestion (READ):** the table compares with four codes for supercomputers. A reader interested in "hardware anyone can buy" may ask about NRPy and its project BlackHoles@Home, which aims at home computers too. Whether to add a column is the Author's decision; their public pages could not be opened here.

### <a id="wp-14"></a>WP-14. Two news items on the home page: the older one says "Why is not known", the one above it gives the reason

**Low** · READ · effort 10 minutes · **NOT APPROVED**

- **Where:** `index.html:120-121` (`data/news.json`, `summary` of 26 December)
- **The site says:** 27 December: "now stays there as well as it should … The start of a run was wrong at the edges of the refinement boxes". Below it, 26 December: "its error shrinks too slowly … the comparison failed. Why is not known."
- **Release 0.17.0 / the record:** The older item is history and right for its day. But with only three items on the page, two of them are about one check, and the last thing a visitor reads is a failure that no longer stands.
- **Proposed change:** Show the head-on collision (passes since 26 December) or the four A100 cards as the third item: give one of them a `summary` in `data/news.json` and take it from the old item.
- **Ask the Author:** "WP-14: May the third news item on the home page be another one than the repaired failure?"

### <a id="wp-15"></a>WP-15. Terms: "Automated access is permitted only where we have documented an interface for it", while robots.txt allows everything

**Low** · CHECKED: both files · effort 5 minutes · **NOT APPROVED**

- **Where:** `terms.html:70`; `robots.txt`; `<meta name="robots" content="index, follow">` on every page
- **The site says:** "Automated access is permitted only where we have documented an interface for it, and must respect any published rate limits and the directives in our robots.txt."
- **Release 0.17.0 / the record:** `robots.txt`: "User-agent: * / Allow: /". There is no documented interface. By the letter of the terms every search engine breaks them, and so does a reader who fetches the guide with a script. The site's own source is on GitHub under MIT or Apache-2.0.
- **Proposed change:** "Automated access is welcome as long as it respects robots.txt and does not burden the site." This is a legal text: the Author decides the wording.
- **Ask the Author:** "WP-15: May the terms allow automated access within robots.txt, or is the ban meant?"

### <a id="wp-16"></a>WP-16. Small slips on these pages

**Low** · CHECKED: search over the pages for the generated blocks; READ: the rest · effort 30 minutes · **NOT APPROVED**

- **Where:** see the list
- **The site says:** see the list
- **Release 0.17.0 / the record:** (1) `index.html:53-54`: the quotation from Einstein's letter has date and place but no source. (2) `features.html:68` (Initial data): the spinning black hole from FUKA 3.0 (since 0.16) is missing. (3) `roadmap.html:120` (0.14 row): "The head-on collision … failed on 24 December" without "passes since 26 December", though the row carries other later corrections. (4) `roadmap.html:121` and `:69` for stars on several cards: see [WP-5](40_other_pages.md#wp-5). (5) `build/build.py:1305-1329`: the blocks `roadmap_table` and `roadmap_status` are used on no page; `data/roadmap.json` still feeds the milestones, but its 43 texts `what` are not shown anywhere, and the README calls them the source of a "Roadmap table" and the "comparison cells".
- **Proposed change:** (1) Add the source: The Collected Papers of Albert Einstein, volume 8, the letter of 2 August 1917 (check the document's number). (2) "a spinning black hole from FUKA 3.0 (0.16)". (3) Add the half sentence. (5) Remove the two unused blocks and the unused texts, or show them; correct the README.
- **Ask the Author:** "WP-16: May four small slips be mended: the missing source of Einstein's letter on the home page, the FUKA hole missing on Features, the 0.14 row of the Roadmap, and two unused blocks in the build?"

### <a id="wp-17"></a>WP-17. Three statements that a visitor cannot follow up

**Low** · CHECKED: `cargo tree` with both settings; the files and all branches of the code repository · effort 30 minutes · **NOT APPROVED**

- **Where:** `get-started.html:104`; `licence.html:62`; `research/outer-boundaries/index.html:66`
- **The site says:** (1) "`roemer = "0.17"` gives the same crate (a facade that re-exports roemer-core, same version)". (2) "A DOI for each release (Zenodo) is being set up." (3) The film was "Made with tools/render_film.py on a cube of 80 points a side"
- **Release 0.17.0 / the record:** (1) With its default features the crate also brings the whole program and the graphics-card crate: 46 crates in place of 38. The guide says it right (`docs/guide/src/installation.md:28-33`). (2) The sentence is of 13 December; `CITATION.cff` of 0.17.0 has no DOI. (3) That script is not in v0.17.0 nor in `main`, only on the branch `page/edge-animation`
- **Proposed change:** (1) "`roemer = { version = "0.17", default-features = false }` gives the same crate; without that setting it brings the program too." (2) Say what holds today, or take it out until the first DOI exists. (3) Bring the script to `main`, or name the branch and commit.
- **Ask the Author:** "WP-17: May these three statements be put right: the crate `roemer` on Get started, the DOI on Licence, and the film's script on the page about the outer boundary?"

