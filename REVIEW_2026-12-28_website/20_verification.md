# Verification: findings

> **Rule zero, for every AI or person who works with this folder.** Nothing in it is approved. **Ask the Author before
> you change anything**, item by item, by ID. No answer means no. A yes counts only for the IDs that it names, and not for a
> similar place elsewhere. If the proposed change turns out to need more than is written here, stop and ask again.

Read: all 124 rows of `data/verification.json` with their explanations and the 48 longer texts, the overview, the pages on checkpoints, equivalence, the release test and open
problems, the pages of all nine areas, the five reproductions with their sub-pages, and the pages and records of all 15 releases that have one.

### Checked and right

- **The totals.** Counted again from the data: 36 comparisons with papers (16 passed, 17 failed, 3 open), 54 exact solutions (47, 7), 4 other codes (3, 1),
  30 own results. The split of the eighteen older checks (three and seven; two, five and one) is that of the two results files.
- **The numbers.** Every number of the rows was looked up by a script in the documents that the row links to. In 25 rows all of them stand there; for 31 rows the
  missing ones stand in another file of the repository ([WV-5](20_verification.md#wv-5)). No number was found that contradicts its source, but for those listed below.
- **Marks that agree with the tests of 0.17.0:** the rows `harmonic-1`, `harmonic-3`, `fields-4`, `-5`, `-6`, `-8`, `-10`, `beyond-gr-1`, `-4`, `waves-7`, `-8`, `-9`,
  `-11`, `-13`, `-15`, `stars-1`, `-12`, `-13`, `-14`, `-16`, `-17`, `-18`, `-19`, `-21`, `-22`, `-23`, `-24`, `-26`, `-27`, `cosmology-1`, `cosmology-7`, `blackholes-13`.
- **The release page of 0.17.0** tells what the record tells: the miss of the cost measurement, and the five tests that failed at first and passed after a repair, with the
  reason for each.
- **The 14 older release pages** (0.7.0 to 0.16.1) agree with their records.
- **The universe of 512³ points:** the orders and the limit for an infinitely fine grid, worked out again from the project's results on four grids (4.1 and 3.5; 6.0 % and 3.1 %), are those of the page.
- **The boson-star collision** at the published resolution needs "about 150 GB": 0.17.0 itself says 151.5 GB.
- **The run files on `main`** are accepted by 0.17.0, all 65 that the site links to; seven more need an extension and say so ([WV-25](20_verification.md#wv-25)).
- **Links inside the site:** 1,962 links with an anchor (`page.html#place`) were tested; every place exists.

| ID | Severity | Finding | Evidence |
|---|---|---|---|
| [WV-1](#wv-1) | High | "Checkpoints of roemer 0.9 resume" is shown as passed; 0.17.0 refuses every checkpoint of 0.16 and older | RUN |
| [WV-2](#wv-2) | High | Two pages still say that the strong gauge waves pass in both formulations; the corrected rows say that CCZ4 misses at the coarsest grid | CHECKED |
| [WV-3](#wv-3) | High | "A release is published only when its whole test suite passes", above a table in which the newest release is "Failed" | CHECKED |
| [WV-4](#wv-4) | High | "Asserted in the tests": for eight rows no test asserts what the page says | CHECKED, RUN |
| [WV-20](#wv-20) | High | The page on scalar-induced waves opens with "The comparison fails"; further down it passed, on the paper's own grid | READ |
| [WV-21](#wv-21) | High | The first sentences of seven area pages, or their descriptions for search engines, contradict the tables below them | CHECKED |
| [WV-22](#wv-22) | High | The black-hole binary: its first page still says "Judged on 23 December 2026: passed" | READ |
| [WV-23](#wv-23) | High | Thin-walled boson stars: the page says that the solver returns stars that are no solutions; the solver was repaired in 0.16 | RUN |
| [WV-25](#wv-25) | High | "Reproducing it": of the five study pages three name versions that cannot read the linked files, and eight check pages link files that 0.17 refuses | RUN |
| [WV-5](#wv-5) | Medium | 68 of the 124 checks name no source: no test, no file, no commit | CHECKED |
| [WV-6](#wv-6) | Medium | Checks that rest on tests which no release runs are shown like the others | CHECKED, RUN |
| [WV-7](#wv-7) | Medium | The release-test page has two comparisons the wrong way round: cosmology is "in progress" (it passed), the waveform at infinity "passes" (it is in progress) | CHECKED |
| [WV-8](#wv-8) | Medium | The release integration test: the page asks for the last bit, the record of 0.17.0 shows differences up to 2.3·10⁻⁸ | CHECKED |
| [WV-9](#wv-9) | Medium | The overview's paragraph on automated tests describes the crates and the converter of older versions | CHECKED |
| [WV-10](#wv-10) | Medium | "The next release" on the release-test page is 0.16 | READ |
| [WV-11](#wv-11) | Medium | Two rows on checkpoints describe 0.16 | CHECKED |
| [WV-12](#wv-12) | Medium | Four different statements on AMD cards | CHECKED |
| [WV-13](#wv-13) | Medium | "Every GPU result equals the processor's": seven tests of 0.17.0 allow a difference, and two pages say opposite things about it | CHECKED |
| [WV-14](#wv-14) | Medium | The list of comparisons with other codes stops at the second of four, and a finished one is "being prepared" | CHECKED |
| [WV-15](#wv-15) | Medium | Plans that are past: "planned for 0.16", "to be computed again with 0.15" | CHECKED |
| [WV-16](#wv-16) | Medium | A cause is named that the record does not name, and causes that can be shown are "not known" | CHECKED |
| [WV-24](#wv-24) | Medium | The magnetised merger's page says in two places that the late merger is not explained and that no finer run was made; three paragraphs later the finer run explains most of it | READ |
| [WV-26](#wv-26) | Medium | The study pages keep plans and limits of early December in the present tense | READ |
| [WV-27](#wv-27) | Medium | "With several threads, parallel sums change the last digits of a few measurements": not since 0.15 | CHECKED, RUN |
| [WV-31](#wv-31) | Medium | Open problems: some fifty long entries without a heading or an order, six of them on faults already repaired, two overtaken by the head-on runs of 26 December, and the one test that 0.17.0 missed is not there | CHECKED |
| [WV-32](#wv-32) | Medium | Four check pages describe as open what is settled: a comparison "under way", a check "that fails", runs that "are to show", a run "being computed again" | CHECKED |
| [WV-33](#wv-33) | Medium | "Every comparison with a paper that passes leaves an automated test behind": five of the sixteen have none, and the same section names only three of them | CHECKED, RUN |
| [WV-17](#wv-17) | Low | Old key names in two checks | CHECKED |
| [WV-18](#wv-18) | Low | "Reviews" ends on 10 December | CHECKED |
| [WV-19](#wv-19) | Low | "In progress" also covers a comparison that nobody has started | RUN |
| [WV-28](#wv-28) | Low | The final mass of the binary is 0.9515 in the text and 0.9513 in the table above it | CHECKED |
| [WV-29](#wv-29) | Low | The lists "Papers used" miss five papers on which verdicts rest | CHECKED |
| [WV-30](#wv-30) | Low | One collapse, two masses of the hole | READ |
| [WV-34](#wv-34) | Low | Three small slips on verification pages | CHECKED |

## High

### <a id="wv-1"></a>WV-1. "Checkpoints of roemer 0.9 resume" is shown as passed; 0.17.0 refuses every checkpoint of 0.16 and older

**High** · RUN: `evidence/verification/old_checkpoint.txt` · effort S · **NOT APPROVED**

- **Where:** `data/verification.json:2103-2112` (row `checkpoints-8`); shown in `verification/checkpoints.html:88`, `verification/check-checkpoints-8.html`, `area-checkpoints.html`, `area-checkpoints-self.html`, `list-self.html`, `list-self-pass.html`, and counted in the 30 passed checks of the overview; `verification/neutron-star-merger/index.html:71-72` ("the medium and fine runs continue from their checkpoints … after version 1": those were written by 0.9)
- **The site says:** "Checkpoints in roemer 0.9's format resume, converted as they are read … Passed." The check's page adds: "Older files should still work."
- **Release 0.17.0 / the record:** `CHANGELOG.md:45`: "Checkpoints of 0.16 and older cannot be continued, nor branched from. Finish such a run with the version that began it." Tried: a checkpoint written by 0.16.1 and given to 0.17.0 with `--from` ends with "a checkpoint of roemer 0.16 or older, from which this program cannot go on"
- **Why it matters:** A user with a long run in 0.16 who reads this page installs 0.17 in the middle of the run and cannot go on.
- **Proposed change:** Take the row out of the passed checks. Say on the Checkpoints page in one sentence what holds now: a checkpoint goes on with 0.17 only if 0.17 wrote it; finish older runs with their own version; from 1.0 on, checkpoints of 0.17 and later will be read (if the Author wants that promise on the site). The totals of the overview (124, 30, 100 %) follow from the data. Under the row's number a note "held from 0.10 to 0.16" keeps the history.
- **Ask the Author:** "WV-1: The site says that checkpoints of roemer 0.9 still resume, but 0.17 refuses all of 0.16 and older. May the row be retired and one sentence say what holds since 0.17?"

### <a id="wv-2"></a>WV-2. Two pages still say that the strong gauge waves pass in both formulations; the corrected rows say that CCZ4 misses at the coarsest grid

**High** · CHECKED: rows `data/verification.json:55, 85` against the results file · effort S · **NOT APPROVED**

- **Where:** `verification/spacetime-benchmarks.html:153` ("Reading"); `data/verification.json:2131` (comment of `spacetime`, shown at `spacetime-benchmarks.html:81`); in part `verification/open-problems.html:114`
- **The site says:** "In harmonic slicing all four gauge waves meet their criteria, in both formulations, and converge at 4th order"; "In harmonic slicing all four gauge waves pass"; open problems: "with the comparison paper's settings it meets its criteria with CCZ4 and Z4c, though at ρ = 1 Z4c's error passes 1 at T = 947"
- **Release 0.17.0 / the record:** `verification/ten-checks/README.md`, judged again on 26 December 2026: CCZ4 misses at ρ = 1 in rows 4 and 6, its error exceeds 1 at T = 677 and T = 463, which the plan calls a crash. The rows `benchmarks-4` and `benchmarks-6` on the same page say so ("corrected on 26 December 2026; before, this page said that CCZ4 passes")
- **Why it matters:** The same page claims a pass and a miss for the same run. The correction reached the rows and not the prose.
- **Proposed change:** In the two sentences: "In harmonic slicing the two weak waves pass in both formulations. The two strong ones pass with Z4c, and with CCZ4 at ρ = 2 and 4; at ρ = 1 CCZ4's error exceeds 1 at T = 677 and 463." The same in open problems. Better still: let the prose name no verdict that the table gives.
- **Ask the Author:** "WV-2: May the summary sentences on the gauge waves follow the corrected rows (CCZ4 misses at the coarsest grid)?"

### <a id="wv-3"></a>WV-3. "A release is published only when its whole test suite passes", above a table in which the newest release is "Failed"

**High** · CHECKED: page against the record · effort S · **NOT APPROVED**

- **Where:** `verification/release-test.html:37` (first sentence of the page), the table below it, `:112` ("A deviation stops the release until it is explained")
- **The site says:** "A release is published only when its whole test suite passes on the processor and on a graphics card …"
- **Release 0.17.0 / the record:** The table's first row: "0.17.0 … 2,560 passed, 1 failed … Failed". The record (`benchmarks/release_records/0.17.0.json`, suite "Cost of matter"): the predicted time of a step is 15.2 % too low where 15 % is allowed, "the release goes out with this miss on record". That was decided openly and concerns a prediction of time, not a result; the page's rule does not allow for it. Since the evening of the release a second rule stands against the sentence: from 0.17.1 a small release runs only a part of the tests, chosen by what was changed (decision D154, 28 December)
- **Why it matters:** It is the first thing that a careful reader of this page sees, and it makes the good part (the miss is told) look like a broken promise.
- **Proposed change:** State the rule as it is applied: "A release is published when every test that checks a result passes, on the processor and on a graphics card. If a measurement of speed misses its limit, the release may go out with the miss on record; that has happened once, with 0.17.0. A small release (x.y.1, x.y.2 …) repeats the tests that its change can concern; its record names what was left out." In the table a verdict such as "Passed but for one measurement of speed" with the link would say more than "Failed".
- **Ask the Author:** "WV-3: The page says that a release goes out only when the whole suite passes, and 0.17.0 went out with one miss on record. May the rule be worded as it was applied, and may the table say what failed?"

### <a id="wv-4"></a>WV-4. "Asserted in the tests": for eight rows no test asserts what the page says

**High** · CHECKED: all 1,348 test functions of v0.17.0 were listed by a script and the rows' marks compared with their assertions. RUN: the eleven tests, `evidence/verification/tests_rerun.txt` · effort M · **NOT APPROVED**

- **Where:** `data/verification.json`, field `mark` of the rows in the table below, shown under "Verdict and criteria" and on each check's own page
- **The site says:** See the table: each mark names a number that "the tests" assert
- **Release 0.17.0 / the record:** See the table: the assertions of the tests of v0.17.0, each read in the source. The numbers themselves are right: eleven of these tests were run here with 0.17.0, and what they measure is what the pages print, or better. Only "asserted" is wrong
- **Why it matters:** On this site the mark is the promise: "a check passes when its result meets all the criteria we set". Here a reader who opens the test finds another criterion, mostly a weaker one.
- **Proposed change:** For each row decide whether the page or the test is to follow; the page is the quicker one. Name the test in the row (WV-5), then a script can compare the two for good: a field `test` in the data and a check in `build/check_pages.py` that the number in `mark` stands in that test.
- **Ask the Author:** "WV-4: For eight checks the page names a criterion that the test does not assert, for example an order of 1 to 2 for the star's oscillation. May the texts be set to what the tests assert?"

| Row | The site's mark | What the tests of 0.17.0 assert |
|---|---|---|
| `stars-3` Oscillation frequencies (`:614`) | "order 1 to 2, asserted in the tests (2.24, 2.20 …)" | no order at all. The regular test: within 25 % on the coarsest grid (`solver/tests/convergence_tov_fmode.rs:50`). The two convergence tests: the last error below the first and below 1 %; both are marked `#[ignore]`, "hours on a laptop" (`:72`, `:79`). And 2.24 and 2.20 do not lie in "1 to 2" |
| `blackholes-1` Initial data (`:248`) | "order 4 (above 3.6 asserted in the tests)"; "equals its spin to five digits" | above 3.6 for Brill–Lindquist data (`solver/src/initial_data/punctures.rs:267`); for Bowen–York data above 3.0, and the spin within 2·10⁻³ (`:291-292`) |
| `blackholes-2` Horizon finder (`:258`) | "order 4 (3.96 asserted in the tests)"; mass to 3·10⁻⁵ | above 3.5, and the mass within 10⁻³ (`solver/src/analysis/horizon.rs:1803-1809`); 3.96 is a measured value |
| `blackholes-3` Mesh refinement (`:268`) | "agrees with a uniform fine grid at 4th order", "order above 2.5, asserted" | the comparison with a uniform grid asserts more than 3 and is `#[ignore]`d (`solver/src/mesh/refinement.rs:487`). "Above 2.5" belongs to another test, a feature that crosses a box, compared with the exact solution (`solver/tests/convergence_refinement.rs:116`); its author writes: "a regression guard …, not the claim of order 3" |
| `blackholes-9` Initial data on boxes (`:395`) | "a test requires the same data for two box sizes" | a difference of at most 2·10⁻⁴ (`solver/src/run/runner.rs:1658`). Measured with 0.17.0: no difference at all; the row's "7×10⁻⁶" is of the time before the spectral solver became the default (0.16) |
| `blackholes-10` Data that solve the constraints (`:405`) | "order 4, asserted in the tests" | 3.6 and 3.5 for the two forms of Schwarzschild, 1.8 for the star, for which the row reports 3.1 |
| `stars-5` Electromagnetic waves (`:634`) | "order 4 (above 3 asserted in the tests)" | above 3.7 and 3.5: here the test asks for more than the page says (`solver/src/spacetime/linear.rs:788`, `z4c_grid.rs:2302`) |
| `waves-1` Exact waves (`:1713`) | "the Schwarzschild Kretschmann scalar is reproduced to 3×10⁻⁸"; "order 4, asserted" | orders above 3.5 and 3.7. No test, document or record of the repository holds the 3×10⁻⁸; the only test of that scalar allows 10⁻³ (`solver/src/spacetime/sgb/tests.rs:442`) |

### <a id="wv-20"></a>WV-20. The page on scalar-induced waves opens with "The comparison fails"; further down it passed, on the paper's own grid

**High** · READ, with the history of the page · effort S · **NOT APPROVED**

- **Where:** `verification/scalar-induced-gw/index.html:7, 37, 49, 52, 151-154`; `verification/cosmology.html:7`
- **The site says:** Description for search engines: "For strong density waves the comparison fails." First paragraph: "For weak waves nearly, for strong waves not. The comparison fails: at the largest strength our waves are 24 % too weak at the peak." Box below it: "The run that decided has failed." List of contents: "The run that decided: failed". Near the end, "What is still to come": "384 and 512 points a side, judged by the same criteria", "A finer grid. We have not computed one ourselves." The page on cosmology describes itself to search engines with "which fail for strong density waves"
- **Release 0.17.0 / the record:** The same page, lines 114 to 140: on 512³ points the run passed on 25 December, peak +4.2 % (7.5 % allowed), total +0.9 % (7 % allowed). The row `cosmology-3`, the news and the features page say "passed". Commit `a900c4e` added the result to the middle of the page and left its beginning and its end as they were
- **Why it matters:** This is the hardest comparison that the project has passed, and the only one with a frontier paper. Whoever reads the first screen, or a search result, learns that it failed.
- **Proposed change:** First paragraph: "For weak waves and for strong waves yes, on the paper's own grid of 512³ points; on 256³ points the strong waves came out 24 % too weak." Exchange the box for one that says "Passed on 25 December 2026", with the first failure in its second sentence. Contents: "failed on 256 points, passed on 512", as the heading has it. "Still to come": cut both points, or name 1024 points. The two descriptions: "… passes on the paper's own grid".
- **Ask the Author:** "WV-20: May the beginning, the list of contents and the end of the page on scalar-induced waves, and the description of the cosmology page, say that the comparison passed on 512³ points?"

### <a id="wv-21"></a>WV-21. The first sentences of seven area pages, or their descriptions for search engines, contradict the tables below them

**High** · CHECKED: a script counted the rows of every area by kind and verdict, and each first sentence was compared with it · effort S (texts); M (build) · **NOT APPROVED**

- **Where:** Lines 7 (description) and 37 (first paragraph) of the pages in the table below
- **The site says:** See the table
- **Release 0.17.0 / the record:** See the table; counted from `data/verification.json`
- **Why it matters:** These lines are written by hand, while the tables come from the data. So each new check makes them wrong, in both directions: two of them hide passes, four hide failures.
- **Proposed change:** Correct the lines, and let the build write the sentence with the counts ("Of seven comparisons with papers three pass; of eighteen tests against exact solutions fifteen pass, one with an option, two fail"). `build/build.py` fills in such facts elsewhere (`fact:`). For the description: name the subject and no verdict, then it cannot become wrong.
- **Ask the Author:** "WV-21: On seven area pages the opening lines disagree with the page's own table. May they be corrected, and may the build write the counts in future?"

| Page | The opening says | The rows say |
|---|---|---|
| `neutron-stars.html:37` | "comparisons with published results, of which only the shock tube passes" | three pass: the shock tube, four kinds of matter against Read et al. 2009, magnetised gas falling into a hole against Mösta et al. 2014 |
| the same line | "exact solutions, which pass except for a magnetised star at rest" | two fail (`stars-11`, `stars-28`), one passes only with an option that is off by default (`stars-27`) |
| `spacetime-benchmarks.html:37` | "The tests against exact solutions pass" | `benchmarks-16`, a gauge wave along the diagonal, failed |
| `fundamental-fields.html:37` | "The tests of the field equations against exact solutions pass" | `fields-17`, a boson star crossing the grid, failed; it is of the kind "exact solution" |
| `waves.html:37` | "Exact waves come out right" | `waves-18`, Robinson–Trautman waves at infinity, failed |
| `waves.html:7` | "extraction against SXS:BBH_ExtCCE:0001 (passed)" | `waves-5`: in progress since 24 December, as line 37 of the same page says |
| `harmonic-excision.html:37` and `:7` | "Excision works for holes at rest"; "black holes at rest cut out of the grid" | `harmonic-8`, a spinning hole at rest over 1000M, failed: the constraint error grows to 2.5 to 4.6 times its early value. In the overview's table (`data/verification.json`, `physics`, `excision`) too: "Holes at rest pass", papers "None" |
| `beyond-gr.html:7, 37` | names convergence, the limit of general relativity and one paper, and no verdict | `beyond-gr-6`, the field grown and settled, failed |
| `cosmology.html:7` | "which fail for strong density waves" | passed, see [WV-20](20_verification.md#wv-20) |

### <a id="wv-22"></a>WV-22. The black-hole binary: its first page still says "Judged on 23 December 2026: passed"

**High** · READ · effort S · **NOT APPROVED**

- **Where:** `verification/orbiting-binary/index.html:37`
- **The site says:** "Judged on 23 December 2026: passed (the judgement)."
- **Release 0.17.0 / the record:** The verdict was withdrawn on 24 December. The two other pages of the same reproduction (`results.html:54`, `progress.html:55`), the black-holes page (`:148`) and the row `blackholes-8` say "in progress", because the criterion for the waveform was set with the result known
- **Why it matters:** It is the site's most important comparison, and the change of its verdict is told elsewhere as a sign of care. The link "the judgement" leads to a paragraph that begins "In progress".
- **Proposed change:** "Judged on 23 December 2026, in progress since 24 December (why)."
- **Ask the Author:** "WV-22: May the first page of the orbiting binary say "in progress" like all the others?"

### <a id="wv-23"></a>WV-23. Thin-walled boson stars: the page says that the solver returns stars that are no solutions; the solver was repaired in 0.16

**High** · RUN: the repository's own programs `blind_stars` and `blind_stars_2` with 0.17.0 (`evidence/verification/boson_stars_017.txt`) · effort S (texts); M (a new judgement) · **NOT APPROVED**

- **Where:** `data/verification.json:1397` (`fields-13`), shown on `verification/fundamental-fields.html:92` and `check-fields-13.html`; `data/check_explanations.json` (`fields-13`, "why"); `verification/open-problems.html:117`
- **The site says:** "The solver returns stars that are no solutions, and does not say so. It gives a star for every central amplitude asked for, without an error." Open problems: "For solitonic stars with a very thin wall the solver returns stars that are no solutions, and does not say so."
- **Release 0.17.0 / the record:** Tried with 0.17.0: both of the paper's stars come out. Star I (ω = 0.486840, M = 1.847287, R = 5.72982): every number within 0.3 units of the last printed digit. Star II (0.493162, 1.698627, 5.08654): within 0.5 to 0.6 units, where 0.5 is allowed. Half the radial step moves nothing. A test of the repository asserts the two stars (`solver/src/initial_data/boson_star/tests.rs:70-103`), and none of 17,272 stars returned was false (`verification/blind-stars-0.16/results/README.md`). The last gap of 0.16, a star left out next to a turning point of its family, was closed in 0.17 (`CHANGELOG.md:178`); `open-problems.html:88` says so, but `data/check_depth.json:205` (shown on `check-fields-13.html`) still has the fault in the present tense. The neighbouring row `fields-12` (mini and massive stars, "our own step is not fine enough for two radii") has changed too: with 0.17.0 the largest difference is 0.46 units and half the step moves no number by 0.001 units, so all its criteria are met
- **Why it matters:** It is the worst sentence that a site can say about a solver, it stands in the present tense, and it is no longer true. The comment above the same table (`:80`) says "the solver of 0.15 returned …" and "Repaired in 0.16".
- **Proposed change:** Row `fields-13`: "The solver of 0.15 returned stars that were no solutions … Repaired in 0.16: it now finds both stars." The same in the open problems (`:117`). In `data/check_depth.json:205`: "… could leave out a star without saying so; closed in 0.17." `data/check_explanations.json` ends with "That is a fault of the program, and it is open": no longer. Whether `fields-12` and `fields-13` are judged again is the Author's decision; since the solver was repaired with the printed numbers known, a pass would have to say so.
- **Ask the Author:** "WV-23: May the row and the open problem say "the solver of 0.15 returned …; repaired in 0.16"? And shall the two checks of boson stars, `fields-12` and `fields-13`, be judged once more with 0.17, whose stars now agree?"

### <a id="wv-25"></a>WV-25. "Reproducing it": of the five study pages three name versions that cannot read the linked files, and eight check pages link files that 0.17 refuses

**High** · RUN: the 82 run files behind these links, given to `roemer check` of 0.17.0 and of 0.16.1 (`evidence/verification/linked_run_files.txt`) · effort S · **NOT APPROVED**

- **Where:** `verification/orbiting-binary/index.html:76`; `verification/scalar-induced-gw/index.html:159-161`; `verification/neutron-star-merger/index.html:129-134`; `check-blackholes-5`, `-8`, `-15`, `-16`, `check-stars-2`, `check-waves-17`, `check-beyond-gr-2`, `-6`, `check-cosmology-3` ("The run files")
- **The site says:** "`roemer run binary_r1.toml` (version 0.9 or later …)"; "From release 0.11: `roemer check verification/scalar-induced-gw/runs/…`"; for the merger: "The run files are in the repository (runs/)", with a link to `studies/…` on the branch `release-0.9-rc`, and commands with the path `verification/neutron-star-merger/runs/…`
- **Release 0.17.0 / the record:** See the table below. The pages link to `main`, where the files are written in format 4 since 0.17; every older version refuses them. The check pages link to a commit of 0.16 (format 3), which 0.17.0 refuses. Neither says so
- **Why it matters:** "Every run is a run file in the repository" is what the site offers instead of trust. Whoever takes it up with the version that `cargo install` gives, or with the version that the page names, gets an error first.
- **Proposed change:** On the study pages: "with version 0.17 or later; for the version that made the run take the file at commit …", with that commit linked. On the check pages: link the file twice, "as it was run (version …)" and "as 0.17 reads it" (`main`), or let the build write the version beside the link: it stands in the file's first line. The merger's link should go to `main/verification/neutron-star-merger/runs`, where the files are. The binary's memory ("about 4 GB … about 8.5 GB") is 5.1 and 9.7 GB at most by `roemer check` of 0.17.0.
- **Ask the Author:** "WV-25: May every page that offers a run file say with which version it runs, and may the merger's link lead to `main`?"

| Page | Link | 0.17.0 | 0.16.1 |
|---|---|---|---|
| Orbiting binary, "version 0.9 or later" | `main`, 13 files, format 4 | reads all | refuses all |
| Scalar-induced waves, "from release 0.11" | `main`, 6 files, format 4 | reads all | refuses all |
| Unstable star (names no version) | `main`, 25 files, format 4 | reads all | refuses all |
| Magnetised merger (names no version) | `main`, 17 files, format 4 | reads all | refuses all |
| Neutron-star merger | branch `release-0.9-rc`, folder `studies/`, 3 files, format 2 | refuses all | reads all |
| Seven check pages (`blackholes-5`, `-8`, `cosmology-3`, `stars-2`, `waves-17`, `beyond-gr-2`, `-6`) | commits `5cbdc7c7`, `7dfc3912`, format 3 | refuses all | reads all |
| `check-blackholes-15` | file does not exist at that commit ([WT-1](50_site_as_software.md#wt-1)) | | |
| `check-blackholes-16` | `main`, 7 files with `kind = "stationary_trumpet:hole"` | refuses: they need the example program `stationary_trumpet` | refuses all |

## Medium

### <a id="wv-5"></a>WV-5. 68 of the 124 checks name no source: no test, no file, no commit

**Medium** · CHECKED: script over all check pages and the files that they link to · effort M · **NOT APPROVED**

- **Where:** All pages `verification/check-*.html` of the kinds "exact solutions" and "own results"; `data/verification.json` (no field for it), `data/check_depth.json` (56 checks have sources)
- **The site says:** Overview: "They are committed to the repository, so anyone can see when they were set." That holds for the comparisons with papers
- **Release 0.17.0 / the record:** A script looked for a link into the code repository on each of the 124 pages: 68 have none, all of them passed checks of these two kinds (and one that passes with an option). In 31 of the other 56 at least one number of the text is not in the linked document but in another file of the repository, mostly because the link leads to the plan and not to the result
- **Why it matters:** The number of passed checks rests for more than half on statements that a reader cannot follow up. The tests exist, so this is only a missing link.
- **Proposed change:** A field `test` for each row of these kinds (path and name of the test at the release's tag, for example `solver/src/analysis/horizon.rs`, `schwarzschild_horizon_mass`), shown as a link "The test", and a build error when a row has neither `test` nor `source`. For the 31: link the result beside the plan. The list of tests by row that this review made can serve as a first draft; ask for it.
- **Ask the Author:** "WV-5: 68 passed checks give no way to look them up. May every such row get the path and name of its test, with a build check that none is missing?"

### <a id="wv-6"></a>WV-6. Checks that rest on tests which no release runs are shown like the others

**Medium** · CHECKED: attributes and texts of the tests, records of all releases. RUN: the two short tests, `evidence/verification/tests_rerun.txt` · effort S (texts); M (runs) · **NOT APPROVED**

- **Where:** Rows `blackholes-3`, `blackholes-4`, `blackholes-7`, `stars-3`, `waves-3` (`data/verification.json:268, 278, 340, 614, 1763`)
- **The site says:** "asserted in the test(s)", "Passed"
- **Release 0.17.0 / the record:** Their tests carry `#[ignore]`: the comparison with a uniform grid and the two chains of boxes (about a minute each), the single black hole ("hours on 4 threads"), the star's oscillation ("hours on a laptop"), the Teukolsky wave through the main code (orders 3.48 and 3.92 are its result). No release record lists a run of them: the processor suite of 0.17.0 counts 129 ignored tests. The two short ones were run here with 0.17.0 and pass: order 4.60 against a uniform grid (103 s) and 3.24 for two boxes (125 s). `blackholes-7` moreover describes "one chain of refinement boxes per black hole, merged when they meet", while its test follows a lapse pulse through two boxes that stand still; no black hole, nothing merges
- **Why it matters:** "Passed" without a date looks like "passes in the version that you download".
- **Proposed change:** Give each such row "last run on … with version …" and a word such as "not repeated before a release", as the overview already does for superradiance and the memory. The two one-minute tests could simply join the suite. For `blackholes-7`: say what was tested.
- **Ask the Author:** "WV-6: Five passed checks rest on tests that no release runs. May the pages say when each was last run, and should the two one-minute tests join the regular suite?"

### <a id="wv-7"></a>WV-7. The release-test page has two comparisons the wrong way round: cosmology is "in progress" (it passed), the waveform at infinity "passes" (it is in progress)

**Medium** · CHECKED: every place with "in progress" against the rows · effort S · **NOT APPROVED**

- **Where:** `verification/release-test.html:104-109`; `verification.html:67` ("The first two are in progress until a run whose result nobody here has seen decides"); notes in the tables of `verification/releases/0.17.0.html:113-114` (and the older release pages), which come from the build; `releases.html:63`, `roadmap.html:165` (dated news, see the proposal)
- **The site says:** Of the waveform beside SXS:BBH_ExtCCE:0001: "The comparison itself passes on a finer grid; here the test only shows that the numbers have not moved." Of the universe beside Ning et al.: "That comparison is in progress; here the test only shows …"
- **Release 0.17.0 / the record:** Row `waves-5` (`data/verification.json:1773`): in progress since 24 December, because its measure was changed after a first miss. Row `cosmology-3` (`:1622`): passed on 25 December on 512³ points, 4.2 % and 0.9 % high; `data/news.json:287` tells it. The overview counts them so; the other two rows in progress are the binary and the two boson stars
- **Proposed change:** `release-test.html`: exchange the two sentences. `verification.html`: "The first passed on 25 December on a grid of 512³ points, with criteria set before the run; the second is in progress." On the release pages the note could be fixed text: "The comparison itself is judged on another grid; see its row." Dated news stays as it is, with "(passed since: 25 December)" behind it if the Author likes.
- **Ask the Author:** "WV-7: The release-test page calls the cosmology comparison open and the waveform at infinity passed; the rows say the opposite. May the pages follow the rows?"

### <a id="wv-8"></a>WV-8. The release integration test: the page asks for the last bit, the record of 0.17.0 shows differences up to 2.3·10⁻⁸

**Medium** · CHECKED: `verification/releases/0.17.0.html` and the record against both texts · effort S to M · **NOT APPROVED**

- **Where:** `verification/release-test.html:112`; rows `blackholes-14`, `stars-20`, `beyond-gr-5`, `cosmology-6`, `waves-12`, `waves-14` (`data/verification.json:436, 893, 1560, 1686, 1885, 1905`)
- **The site says:** "The star and the head-on collision must be computationally equivalent (identical to the last bit). The binary agrees to about 10⁻¹⁰, the last digits moved by parallel sums on the processor." The six rows: "in 0.14 without any difference", "in 0.14 … at most 2.1×10⁻¹⁰"
- **Release 0.17.0 / the record:** The record of 0.17.0: star 1.1·10⁻⁹ (horizon mass), head-on collision 2.3·10⁻⁸ (final mass), binary up to 6.8·10⁻¹⁰; Gauss–Bonnet hole and universe 0. The limits in `benchmarks/regression/reference.toml` are 10⁻⁶ and, for the binary, 10⁻⁵, so all passed. And 0.17 has no parallel sums left (see [WD-14](10_docs.md#wd-14)): these differences come from changes of the code between the versions
- **Why it matters:** Read literally, 0.17.0 broke the page's rule in two of five runs.
- **Proposed change:** "Each value is held within 10⁻⁶ of the recorded one (the binary: 10⁻⁵). In 0.17.0 the largest difference was 2.3·10⁻⁸." Let the build fill in the version and the number from the newest record, also in the six rows; `build/facts.py` reads these records already.
- **Ask the Author:** "WV-8: The page demands identical bits for two runs that differ by up to 2.3·10⁻⁸ in 0.17.0. May it state the tolerances, with the newest record's largest difference filled in by the build?"

### <a id="wv-9"></a>WV-9. The overview's paragraph on automated tests describes the crates and the converter of older versions

**Medium** · CHECKED: `Cargo.toml`, the record, the changelog · effort S · **NOT APPROVED**

- **Where:** `verification.html:160`, `:164`
- **The site says:** "1442 tests … listed by `cargo test --release` …, in the core, the tensor library, the GPU crate, the program, the cluster tool and the research projects' crates"; "run files round-trip and convert losslessly"
- **Release 0.17.0 / the record:** 0.17.0 has the workspace members `solver`, `gpu`, `roemer`, `python` and `research/moving-excision`; there is no tensor library and no separate cluster tool. The 1442 of the record come from `cargo test --release --workspace --exclude roemer-python`; plain `cargo test --release` runs the three default members only. The converter of run files (`roemer upgrade`, `run::runfile::upgrade`) is gone (`CHANGELOG.md:48`)
- **Proposed change:** "1442 tests (129 slow ones are ignored) in the solver, the graphics-card part, the program and one research project; the command stands in the release's test record." and "Robustness. Damaged or mismatched checkpoints and run files of older formats are refused by name."
- **Ask the Author:** "WV-9: May the paragraph on the automated tests name the parts of 0.17 and drop the converter that no longer exists?"

### <a id="wv-10"></a>WV-10. "The next release" on the release-test page is 0.16

**Medium** · READ · effort S · **NOT APPROVED**

- **Where:** `verification/release-test.html:115-116`
- **The site says:** "Release 0.16 is published when its tests pass as those of release 0.15 did …"
- **Release 0.17.0 / the record:** 0.16.0, 0.16.1 and 0.17.0 are published; the page's own table lists them
- **Proposed change:** Drop the section, or make it general and free of versions: "The next release is published when …" with the rule of [WV-3](20_verification.md#wv-3).
- **Ask the Author:** "WV-10: The section "The next release" still speaks of 0.16. May it go, or be worded without a version?"

### <a id="wv-11"></a>WV-11. Two rows on checkpoints describe 0.16

**Medium** · CHECKED: changelog and `solver/src/run/checkpoint/identity.rs` · effort S · **NOT APPROVED**

- **Where:** `data/verification.json:2073` (`checkpoints-5`), `:2093` (`checkpoints-7`), and their pages
- **The site says:** Continuing a completed run: "Not available for generalized harmonic and scalar–Gauss–Bonnet run files." And: "A checkpoint written under another run file or configuration is refused"
- **Release 0.17.0 / the record:** `CHANGELOG.md:79`: runs of these two systems "can be branched from a checkpoint, and take `[checkpoint] keep_last`". `CHANGELOG.md:93-94`: a finished run and a checkpoint are recognised by what they compute and no longer by the file's text, so the same run written differently goes on
- **Proposed change:** First row: "since 0.17 for every system". Second row: "A checkpoint of a run that computes something else is refused, with the difference named; how the file is written does not matter."
- **Ask the Author:** "WV-11: May the two checkpoint rows say what 0.17 does (every system can be continued; what counts is what is computed)?"

### <a id="wv-12"></a>WV-12. Four different statements on AMD cards

**Medium** · CHECKED: `benchmarks/release_records/*.json` · effort S · **NOT APPROVED**

- **Where:** `verification/computational-equivalence.html:65`; `verification/open-problems.html:98`; row `stars-4` (`data/verification.json:624`); ten more rows "On an AMD card too (Radeon RX 9070 XT, 0.14)"
- **The site says:** "with Roemer 0.14: all 156 GPU tests passed"; "with 0.16: all 410 GPU tests passed. The whole suite has not run there with 0.17 yet"; the fluid "on an AMD card … with the current version"; "0.14" in ten rows
- **Release 0.17.0 / the record:** The records name an AMD card for 0.14.0, 0.15.0 and 0.16.0 and not for 0.16.1 and 0.17.0. So "with 0.16: all 410; not yet with 0.17" is right, the other three are not. (On 29 December the card tests of 0.17.0 were started on that card, so a newer number is due.)
- **Proposed change:** One statement, made by the build from the newest record that names an AMD card (the scalability page has such a sentence already), and in the rows only "on NVIDIA and AMD cards" with a link to it. On the page about equivalence replace the sentence with 0.14.
- **Ask the Author:** "WV-12: The site gives 0.14, 0.16 and "the current version" for the last full test on an AMD card. May one sentence from the records (0.16, all 410) replace them all?"

### <a id="wv-13"></a>WV-13. "Every GPU result equals the processor's": seven tests of 0.17.0 allow a difference, and two pages say opposite things about it

**Medium** · CHECKED: all assertions of the graphics-card tests · effort S (texts); M (tests) · **NOT APPROVED**

- **Where:** `verification.html:154`; `verification/computational-equivalence.html:65`, `:92`; row `benchmarks-13` (`data/verification.json:165`)
- **The site says:** Overview: "The tests require exactly that: every GPU result equals the processor's, on every tested card". The other page: "every GPU path has given the processor's values with zero differing values", and at its end "Some older tests still accept differences up to 10⁻¹⁰ of the scale; they are being changed to require equality." The row: "agree … within rounding error", 10⁻¹³ and 10⁻¹²
- **Release 0.17.0 / the record:** In `gpu/src/lib.rs` of 0.17.0 seven tests still accept a difference: the wave equation (`:554`), Einstein–Maxwell steps (`:2471`), the low-storage scheme (`:2619`), user-defined matter (`:2794`), the fused step (`:2961`), the linear code (`:3541`) and Ψ₄ of the linear code with RAM expansion (`:3587`), with limits of 10⁻¹² to 10⁻¹⁰. The others count differing values and ask for 0. And the exception for threads that both pages name ("with several processor threads parallel sums change the last digits") is gone since 0.15 ([WV-27](20_verification.md#wv-27))
- **Why it matters:** This is the property that the home page leads with. The honest sentence is hidden at the end of a long paragraph and contradicts the overview.
- **Proposed change:** Overview: "Nearly all tests require exactly that; seven older ones still allow a difference of up to 10⁻¹⁰." The row should say what the newest measurement showed (0 differing values or not). Drop "they are being changed" unless it is planned, or change the seven tests: most of the paths have a sister test that asks for 0. Delete the two sentences on threads.
- **Ask the Author:** "WV-13: Seven graphics-card tests still allow small differences while the overview says that all require equality. May the overview say so, or shall the seven tests be made strict?"

### <a id="wv-14"></a>WV-14. The list of comparisons with other codes stops at the second of four, and a finished one is "being prepared"

**Medium** · CHECKED: rows of the kind "other code", branch and open-problems page · effort S · **NOT APPROVED**

- **Where:** `verification.html:93`
- **The site says:** "The first comparison, gauge waves beside the Einstein Toolkit, passed. The second, the waveform at infinity beside SpECTRE's, failed … A star at rest is being prepared."
- **Release 0.17.0 / the record:** The table below counts four: also a spinning hole from FUKA beside the Einstein Toolkit (`blackholes-17`, passed) and twenty boson and Proca stars beside another author's code (`fields-18`, passed). The star at rest was run beside GR-Athena++ on 25 December; `open-problems.html:83` quotes its result (central density −15.5 %, −11.8 % with the other boundary, −12.0 % in GR-Athena++) and links its plan at commit `2ca26346`, which is on the branch `verify/side-by-side-0.16` and not in the release
- **Proposed change:** Name all four with their verdicts, made from the data. For the star at rest say what is known ("run on 25 December; the numbers are on Open problems") and give it a row once its verdict is on `main`.
- **Ask the Author:** "WV-14: May the overview list all four comparisons with other codes, and say that the star at rest has been run?"

### <a id="wv-15"></a>WV-15. Plans that are past: "planned for 0.16", "to be computed again with 0.15"

**Medium** · CHECKED: search for version numbers in the verification data · effort S · **NOT APPROVED**

- **Where:** `data/check_explanations.json:599` (star in equilibrium: "that is planned for 0.16"); `data/verification.json:1270` and `:2181` (boson stars: "is to be computed again with 0.15"); `:805` and `verification/neutron-stars.html:263`, `verification/open-problems.html:102, 111` ("not computed with 0.15 yet")
- **The site says:** See the places
- **Release 0.17.0 / the record:** 0.17.0 is out. Open problems says of the same star: "No repair is in the software; it is planned for 0.18"
- **Proposed change:** State the open work without a version ("has not been computed again yet") or name the plan's present version. A build check that no text says "planned for" a version up to the current one would catch the next ones.
- **Ask the Author:** "WV-15: May the texts that promise work for 0.15 and 0.16 say what is planned now, or no version at all?"

### <a id="wv-16"></a>WV-16. A cause is named that the record does not name, and causes that can be shown are "not known"

**Medium** · CHECKED: results file; `REVIEW_2026-12-25_rewrite/09_state_25_december.md` on the branch `review/rewrite-2026-12-25` · effort S · **NOT APPROVED**

- **Where:** `data/verification.json:1570` (`beyond-gr-6`), `:1458` (`fields-17`), `:1160` (`harmonic-7`)
- **The site says:** `beyond-gr-6`: "So the grid of 0.1M is too coarse." `fields-17` (a boson star crosses the grid 6.1 % too slowly): "The cause is not known." `harmonic-7`: names no cause of the 23-fold error
- **Release 0.17.0 / the record:** `verification/new-checks-0.16/results/README.md` on the first: without spin the deficit hardly changes from 40M on; by the plan "that points to a factor in the source or in the average over the horizon"; "a third spacing … before any cause is named". For all three the code review of 25 December showed or proposed causes from the project's own numbers (its section 9.2): a common factor that grows as A² h⁴ t² (gauge wave), the shift condition of the moving-puncture gauge, calculated 6.10 % against 6.11 to 6.18 % measured (boson star), the edge of the zone in which the coupling is switched off (scalar field)
- **Proposed change:** `beyond-gr-6`: "At spin 0.5 the finer grid meets the criterion; without spin only one grid was run. The cause is not shown." For the other two: if the Author accepts the review's explanations, one sentence each with a link and the word "likely" or "calculated"; the verdicts stay.
- **Ask the Author:** "WV-16: May the text on the Gauss–Bonnet scalar stop naming the grid as the cause, and may the texts on the gauge wave and on the moving boson star mention the causes that the review of 25 December calculated?"

### <a id="wv-24"></a>WV-24. The magnetised merger's page says in two places that the late merger is not explained and that no finer run was made; three paragraphs later the finer run explains most of it

**Medium** · READ · effort S · **NOT APPROVED**

- **Where:** `verification/frontier-bns/index.html:37, 52, 98-99` against `:141-142`
- **The site says:** "Why the merger is late is not established." "The cause is not established. … Nothing more than the sign has been shown: we have not made a finer run." "In progress; last updated 20 December 2026." And: "Do not rely on the magnetic energy of a merger computed with release 0.10."
- **Release 0.17.0 / the record:** Lines 141 and 142 describe the finer runs of 21 and 22 December: "the late merger is mostly the coarse grid". The row `stars-8` says the same. The verdict is "failed", not "in progress". And `neutron-stars.html:258` warns of the magnetic energy of "a merger computed with Roemer", not only with 0.10; nothing was repaired in between
- **Why it matters:** A reader who stops at the box takes 0.17 for safe, because the warning names 0.10.
- **Proposed change:** Box: "The late merger is mostly the coarse grid's doing (below). The missing magnetic energy is not explained: do not rely on it in any version so far." Cut lines 98 and 99 after "by 0.13 ms" and point to the finer runs. First paragraph: "Judged: failed; last updated 22 December 2026."
- **Ask the Author:** "WV-24: May the page on the magnetised merger tell the result of the finer runs at its beginning, and warn of the magnetic energy for all versions?"

### <a id="wv-26"></a>WV-26. The study pages keep plans and limits of early December in the present tense

**Medium** · READ, and checked against the changelog · effort S to M · **NOT APPROVED**

- **Where:** See the list below
- **The site says:** See the list below
- **Release 0.17.0 / the record:** See the list below
- **Why it matters:** The three older reproductions were written as they went on. A reader takes "comes next" for the state of today, and learns that Roemer cannot do what it has done since 0.9 or 0.11.
- **Proposed change:** One pass over the five folders: state what is done, date what is a plan, and cut what is over. The logs (`progress.html`) can stay as they are; the unstable star's says "Last updated 13 December" above an entry of 24 December.
- **Ask the Author:** "WV-26: May the plans in the pages of the five reproductions be brought up to date, item by item as listed?"

- `unstable-star-collapse/index.html:105-106`: "Done at one resolution; the resolution study needs fluids with mesh refinement." Fluids run on refined boxes since 0.9, and the second judgement of 24 December used them.
- `unstable-star-collapse/results.html:97-99`: "following the black hole longer needs excision, the removal of its interior from the grid (on the roadmap)". Matter inside a horizon is removed since 0.9 (`[[excision]]`).
- `unstable-star-collapse/results.html:62, 94`: "the convergence study comes next", "the convergence study will show how much is error".
- `neutron-star-merger/index.html:71-72`: "the medium and fine runs continue from their checkpoints on the RTX 4090 after version 1". 0.17 refuses checkpoints of 0.16 and older ([WV-1](20_verification.md#wv-1)), and the fine run needs "about 55 GB".
- `neutron-star-merger/index.html:99-100`: "No black-hole mass is quoted from it; the medium and fine runs will tell." Those two runs are the ones whose collapse does not converge.
- `orbiting-binary/index.html:73`: "Unequal masses and spins, and the recoil kicks: the next reproduction (0.7)."
- `orbiting-binary/results.html:112`: "Moving the boxes on the GPU is done for 0.7; cheaper horizon diagnostics are under way."
- `black-holes.html:197`: "A finer pair is under way" beside GR-Athena++ (26 December): say whether it ran.

### <a id="wv-27"></a>WV-27. "With several threads, parallel sums change the last digits of a few measurements": not since 0.15

**Medium** · CHECKED: changelog, tests, sources; RUN: initial data on 1, 3 and 4 threads · effort S · **NOT APPROVED**

- **Where:** `verification/computational-equivalence.html:92`; `verification/checkpoints.html:7` ("The limits: operating systems' maths libraries and the thread count")
- **The site says:** "The CPU code gives identical results on any machine with one thread; with several threads, parallel sums change the last digits of a few CPU-computed measurements."
- **Release 0.17.0 / the record:** `CHANGELOG.md:485` (0.15.0): these measurements "now add in a fixed order and give the same bits on any number of threads". `solver/tests/parallel_sums.rs` reads the sources for new sums of this kind, `solver/tests/thread_counts.rs` compares results. The one parallel reduction left takes a maximum. My own runs with 1, 3 and 4 threads gave identical values ([WD-14](10_docs.md#wd-14))
- **Why it matters:** The page on the project's strongest property names a weakness that it no longer has.
- **Proposed change:** "The CPU code gives identical results on any number of threads." Cut the thread count from the description of the checkpoints page. [WD-14](10_docs.md#wd-14) is the same sentence in the guide.
- **Ask the Author:** "WV-27: May the page on computational equivalence and the description of the checkpoints page say that the number of threads does not matter?"

### <a id="wv-31"></a>WV-31. Open problems: some fifty long entries without a heading or an order, six of them on faults already repaired, two overtaken by the head-on runs of 26 December, and the one test that 0.17.0 missed is not there

**Medium** · CHECKED: the page, the run files, changelog 0.17.0 · effort 2 hours · **NOT APPROVED**

- **Where:** `verification/open-problems.html:37, 64-117`, in particular `:70, 80, 81, 88, 94, 95, 96`
- **The site says:** "What does not work, what failed its comparison, and what is not understood. Every failure stays here until it is fixed, with its numbers." `:70`: "The head-on collisions run so far have 8 [cells per mass], so there this is a risk." `:94`: "All our comparisons with waves so far used the short setting, so their numbers carry this error"
- **Release 0.17.0 / the record:** (1) Six entries begin with "Before 0.16" or "Before 0.17" and end with "Repaired in …". They are useful to users of older versions, but they are not open. (2) The head-on runs that decided (26 December, `verification/soft-checks/head-on-third/runs/`) have 16.0 cells per mass in the fine run (12.8 in the coarse one; for the unequal pair 10.7 and 8.5 for the lighter hole) and read the waves on 96 and 48 rings. (3) `cost_of_matter`, the one test of 0.17.0 that missed its limit (15.2 % where 15 % is allowed), stands in the changelog, on the release's page and in the news, but not here. (4) All entries stand under one heading; the most important warnings for a user (magnetic boundary `:82`, CCZ4 with a spinning hole `:74`) come after the drift of coarse holes.
- **Why it matters:** This page is one of the best things about the site, and unusual. Its length and mixture now hide the three or four points that a user must know.
- **Proposed change:** Three parts with headings: "Before you use it" (what can give wrong numbers in 0.17.0, five to eight lines, each with what to do), "Comparisons that failed" (one line each with a link to the row), "Repaired: if you use an older version". `:70`: "The head-on collisions that decided have 12.8 to 16 cells per mass, the lighter hole of the unequal pair 8.5 to 10.7." `:94`: "The comparisons with waves made before 26 December …". Add the missed limit of `cost_of_matter`.
- **Ask the Author:** "WV-31: May the page of open problems be cut into three parts (before you use it; comparisons that failed; repaired since), get the missed limit of 0.17.0, and lose the two sentences that the head-on runs of 26 December have overtaken?"

### <a id="wv-32"></a>WV-32. Four check pages describe as open what is settled: a comparison "under way", a check "that fails", runs that "are to show", a run "being computed again"

**Medium** · CHECKED: the texts, their dates in the site's history, the rows, and all branches of the code repository · effort S · **NOT APPROVED**

- **Where:** `data/check_depth.json:850` (`blackholes-5`), `:1865` (`waves-17`), `:1439` (`fields-2`); `data/check_explanations.json:261` (`stars-28`); shown on `verification/check-blackholes-5.html`, `check-waves-17.html`, `check-fields-2.html`, `check-stars-28.html`
- **The site says:** (1) Head-on collision: "It gave 1.006 of the published energy, ours 1.037 … A finer comparison with the other code is under way." (2) Ringing after a head-on collision: "the radiated energy, which is too high in a sister check that fails". (3) Second magnetised star: "Most likely this is the known fault of the outer boundary …; runs with it are to show whether that is so." (4) Two boson stars: "That fault has been found, and the run is being computed again."
- **Release 0.17.0 / the record:** (1) The finer comparison was finished and judged on 26 December, two hours after this text: on the finer grid GR-Athena++ has 1.022 and Roemer 1.031 (1.052 with the old 12 rings), so the other code's energy rises with resolution too, and a real difference of about 0.9 % stays unexplained. It lies on the branch `verify/side-by-side-0.16` (`verification/side-by-side/head-on/PLAN.md`, section 14), not in `main`. (2) The sister check is `blackholes-5`, which passes since 26 December. (3) The row on the same page says "The cause is shown: it is the known fault of the outer boundary. Two runs … keep it below 2×10⁻¹⁶." (4) Written on 24 December; neither the repository nor any of its branches holds a newer run or a plan of one.
- **Why it matters:** The check pages are where a reader goes who wants the full story. In (1) the half that is told is the half that speaks for a wider gap; the full result is better for Roemer's method, and also shows what is left.
- **Proposed change:** (1) "On a finer grid the other code gives 1.022 and ours 1.031: part of the excess is the grid's and the near spheres' in both codes. A difference of 0.9 % stays, and its cause is not known", with a link to the commit; and the comparison brought to `main`. (2) "The radiated energy is compared in another check, which passes since 26 December 2026." (3) The row's sentence. (4) "The run has to be computed again", or the date for which it is planned.
- **Ask the Author:** "WV-32: Four check pages tell as open what is settled (head-on collision, ringing, second magnetised star, two boson stars). May they say what is known today, and may the finished comparison of the head-on collision with GR-Athena++ go to `main` and onto the page?"

### <a id="wv-33"></a>WV-33. "Every comparison with a paper that passes leaves an automated test behind": five of the sixteen have none, and the same section names only three of them

**Medium** · CHECKED: the sixteen passed comparisons against all tests of v0.17.0. RUN: the four kinds of matter through the existing test, `evidence/verification/four_kinds_of_matter.txt` · effort S for the text; one line for the test of the four kinds of matter · **NOT APPROVED**

- **Where:** `verification.html:145` against `:149`
- **The site says:** "Every comparison with a paper that passes leaves an automated test behind … So a passed comparison cannot be lost silently by a later change." Four lines later: "The ringing after a head-on collision, four kinds of neutron-star matter and the magnetised infall passed on 24 and 25 December 2026; their tests are still to be written."
- **Release 0.17.0 / the record:** v0.17.0 has no test for the ringing (`waves-17`), the four kinds of matter (`stars-29`) and the magnetised infall (`stars-30`), as the second passage says. It has none for the two comparisons of a hole's final shape either (`blackholes-15`, `-16`, of 26 December): their program, `gpu/examples/stationary_trumpet.rs`, has six small tests of the formulas, but `cargo test` does not run the tests inside an example
- **Why it matters:** The first sentence is a promise about every pass, and three versions have been released since the first of these passed.
- **Proposed change:** "Every comparison with a paper that passes is to leave an automated test behind; so far N of 16 have one", with N counted by the build from a field `test` (see [WV-5](20_verification.md#wv-5)). One of the missing tests is a single line: `sly_mass_and_radius_match_read_et_al` (`solver/src/hydro/fluid3d.rs:1187-1222`) already asserts the row's own criterion, 0.2 % for the greatest mass and the radius, for `sly` and `apr4`. With `mpa1`, `h4`, `eng` and `ms1` added to its list all six pass (within 0.06 %; 52 s on one core for all six; tried here).
- **Ask the Author:** "WV-33: May the overview say that not every passed comparison with a paper has its automated test yet, and may the cheap one (four kinds of neutron-star matter) be added?"

## Low

### <a id="wv-17"></a>WV-17. Old key names in two checks

**Low** · CHECKED: key reference of 0.17.0 · effort S · **NOT APPROVED**

- **Where:** `data/verification.json:966, 976` (`stars-27`, `stars-28`), `data/check_explanations.json:246, 261`; `verification/neutron-stars.html:275-276` (`[fluid] mhd = true`); shown in `verification/neutron-stars.html:116-117`, `check-stars-27.html`, `check-stars-28.html`
- **The site says:** "Passes with the option `a_outer = "gradient"`"; "`[fluid] mhd = true`" for a run file
- **Release 0.17.0 / the record:** 0.17 reads `[fluid.magnetic] outer_boundary = "gradient"` and refuses `a_outer`; the prose of `neutron-stars.html:273` says so. `mhd = true` is refused too: the table `[fluid.magnetic]` turns the magnetic field on
- **Proposed change:** The new names, with "(before 0.17: `[fluid] a_outer`)" once.
- **Ask the Author:** "WV-17: The pages on neutron stars use two key names that 0.17 refuses, `a_outer` and `mhd = true`. May the names of 0.17 stand there?"

### <a id="wv-18"></a>WV-18. "Reviews" ends on 10 December

**Low** · CHECKED: files at v0.17.0 · effort S · **NOT APPROVED**

- **Where:** `verification.html:167-169`
- **The site says:** One review, of 10 December 2026
- **Release 0.17.0 / the record:** The code repository holds `REVIEW_2026-12-23.md`, `REVIEW_2026-12-24_code.md`, `REVIEW_2026-12-24_science.md` and `REVIEW_2026-12-24_website.md`; the review of 25 December is on the branch `review/rewrite-2026-12-25`. 0.16 and 0.17 took up many of their points
- **Proposed change:** One sentence for each with its date, what it covered and a link, or a general one: "Reviews are in the repository, files `REVIEW_*`".
- **Ask the Author:** "WV-18: May the section on reviews mention the later ones?"

### <a id="wv-19"></a>WV-19. "In progress" also covers a comparison that nobody has started

**Low** · RUN: `evidence/verification/boson_m22.txt` · effort S · **NOT APPROVED**

- **Where:** `data/verification.json:1267` (`fields-2`, verdict `not tested`), `verification.html:70`
- **The site says:** "A check that is still running counts as in progress." Two boson stars: "In progress"; its text: "The published test is still not made"
- **Release 0.17.0 / the record:** The published resolution needs about 150 GB on a card, as the page says; `roemer check` of 0.17.0 gives 151.5 GB for the run file of the half resolution with every spacing halved (0.16.1: 214.8 GB). No run is under way
- **Proposed change:** A fourth word, "not tested", in the table and the totals: 2 in progress, 1 not tested.
- **Ask the Author:** "WV-19: May a comparison that has not been run be shown as "not tested" instead of "in progress"?"

### <a id="wv-28"></a>WV-28. The final mass of the binary is 0.9515 in the text and 0.9513 in the table above it

**Low** · CHECKED: `verification/orbiting-binary/results/README.md:13` · effort S · **NOT APPROVED**

- **Where:** `data/facts.json:43` (`binary_mass`), shown on `black-holes.html:165`, `orbiting-binary/results.html:55`, `progress.html:57`; against `black-holes.html:153`, `data/verification.json:362`, `scalability/black-holes-0.004.html:241` (0.9513)
- **The site says:** "The final black hole agrees with the catalogue: mass 0.9515 against 0.9516"
- **Release 0.17.0 / the record:** The finest run gives 0.95128. The 0.9515 is the value carried on to an infinitely fine grid from the three runs (`results.html:60`, column "converged"), which the sentences do not say. The spin beside it, 0.6875, is the measured one
- **Proposed change:** "mass 0.9513 on the finest grid, 0.9515 carried on to an infinitely fine one, against 0.9516"
- **Ask the Author:** "WV-28: The binary's final mass is 0.9515 in the text and 0.9513 in the table above it. May the text say that 0.9515 is carried on to an infinitely fine grid?"

### <a id="wv-29"></a>WV-29. The lists "Papers used" miss five papers on which verdicts rest

**Low** · CHECKED: the lists against the field `paper` of the rows · effort S · **NOT APPROVED**

- **Where:** Line 65 of `neutron-stars.html`, `harmonic-excision.html`, `waves.html`
- **The site says:** "Papers used for this area of physics"; on excision: "No paper decides excision"
- **Release 0.17.0 / the record:** Missing: Read et al. 2009 (`stars-29`), Mösta et al. 2014 (`stars-30`), Babiuc et al. 2008 (`harmonic-7`), Lindblom et al. 2006 (`harmonic-8`, which does decide a case of excision), Berti, Cardoso & Starinets 2009 (`waves-17`). Martí & Müller stand without a year, and "the published mode calculations of a star's radial oscillation" without a name
- **Proposed change:** Let the build write the list from the field `paper` of the rows; the sentence on what each was used for can be a field of its own.
- **Ask the Author:** "WV-29: May the lists of papers be made from the rows, so that none is missing?"

### <a id="wv-30"></a>WV-30. One collapse, two masses of the hole

**Low** · READ; `verification/unstable-star-collapse/results/README.md:109` has 1.4565 · effort S · **NOT APPROVED**

- **Where:** `verification/unstable-star-collapse/index.html:82, 91` against `results.html:90`
- **The site says:** "Its mass settles at 1.451"; "a black hole (horizon at t = 55, mass 1.451)". Results: 1.4565 for the same kick of 0.010·r/R at the same spacing, "0.6 % above the star's"
- **Release 0.17.0 / the record:** The film's run was made on a processor with another version of the code. The page says of the same runs: "every result reproducible: a repeat is computationally equivalent"
- **Proposed change:** Give 1.4565 in the table on the first page and, in the film's caption, the version of its run.
- **Ask the Author:** "WV-30: May the first page give the same mass of the hole (1.4565) as the results page, and name the film's run as another one?"

### <a id="wv-34"></a>WV-34. Three small slips on verification pages

**Low** · CHECKED: the tests, the records, the folders · effort S · **NOT APPROVED**

- **Where:** `verification/waves.html:102` and `data/verification.json` (`waves-3`); `verification/computational-equivalence.html:68, 87`; `verification/beyond-gr.html:116`
- **The site says:** (1) "converges at orders 3.48 (strain) and 3.92 (Ψ₄)", passed, beside the criterion "order above 3.5". (2) A heading "New equality tests in 0.14"; "Release 0.15 passed 23 of 23 regression tests on an RTX 4090." (3) "Rendered with tools/render_film.py"
- **Release 0.17.0 / the record:** (1) 3.5 is asked of the extraction alone; through the main code the test asks for 3.3 and 3.0 (`solver/src/cce/tests.rs:58, 87, 259`), which the page does not say, so the number seems to miss its own criterion. (2) Three releases old; 0.17.0 passed 23 of 23 too. (3) The script is `benchmarks/tools/render_film.py`; two studies have others of the same name in their own folders
- **Proposed change:** (1) Add "(3.3 and 3.0 asked through the main code)". (2) "Run files on both devices" as the heading; the count from the newest record, by the build. (3) The full path.
- **Ask the Author:** "WV-34: May three small slips on verification pages be mended: an order of 3.48 beside the criterion "above 3.5", a heading and a count from 0.14 and 0.15, and the path of a script?"

