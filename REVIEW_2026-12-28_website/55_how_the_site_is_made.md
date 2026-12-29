# How the site is made: what would end most of these findings

> **Rule zero, for every AI or person who works with this folder.** Nothing in it is approved. **Ask the Author before
> you change anything**, item by item, by ID. No answer means no. A yes counts only for the IDs that it names, and not for a
> similar place elsewhere. If the proposed change turns out to need more than is written here, stop and ask again.

The other files list faults one by one. This one asks where they come from, and what a site built anew would do differently.

**What should stay.** Static pages without scripts, one generator, data files as the source, a page for each check, test records that show every failure, numbers copied from records.
What the build makes from data was right nearly everywhere: 200 pages of checks and lists, 15 test records, all tables of verdicts but for one row ([WV-1](20_verification.md#wv-1)). A new site should stand on the same base.

**What a new site would do differently** comes down to one rule: *typed text explains, data state.* A sentence that says what a gauge wave is, or how a check is judged, can be typed, because it does not grow old. A sentence that says what passes, fails, is
under way, is planned, is new, how fast it is or how much memory it takes is written by the build, or it carries the ID of the thing it speaks of, so that the build can tell when it is old.

**Where the findings of the other files come from:**

| Cause | Findings | | Would be ended by |
|---|---|---|---|
| A state or fact stands in several places, was changed in one and stayed old in another | 35 | [WD-14](10_docs.md#wd-14), [WD-20](10_docs.md#wd-20), [WD-21](10_docs.md#wd-21), [WD-22](10_docs.md#wd-22), [WV-1](20_verification.md#wv-1), [WV-2](20_verification.md#wv-2), [WV-7](20_verification.md#wv-7), [WV-9](20_verification.md#wv-9), [WV-10](20_verification.md#wv-10), [WV-11](20_verification.md#wv-11), [WV-12](20_verification.md#wv-12), [WV-14](20_verification.md#wv-14), [WV-15](20_verification.md#wv-15), [WV-18](20_verification.md#wv-18), [WV-20](20_verification.md#wv-20), [WV-21](20_verification.md#wv-21), [WV-22](20_verification.md#wv-22), [WV-23](20_verification.md#wv-23), [WV-24](20_verification.md#wv-24), [WV-26](20_verification.md#wv-26), [WV-27](20_verification.md#wv-27), [WV-28](20_verification.md#wv-28), [WV-30](20_verification.md#wv-30), [WV-32](20_verification.md#wv-32), [WS-3](30_scalability_performance.md#ws-3), [WS-7](30_scalability_performance.md#ws-7), [WP-2](40_other_pages.md#wp-2), [WP-3](40_other_pages.md#wp-3), [WP-4](40_other_pages.md#wp-4), [WP-5](40_other_pages.md#wp-5), [WP-6](40_other_pages.md#wp-6), [WP-7](40_other_pages.md#wp-7), [WP-8](40_other_pages.md#wp-8), [WP-9](40_other_pages.md#wp-9), [WP-14](40_other_pages.md#wp-14) | [WR-1](55_how_the_site_is_made.md#wr-1), [WR-2](55_how_the_site_is_made.md#wr-2), [WR-7](55_how_the_site_is_made.md#wr-7) |
| The guide, a command or a link does not follow the code of 0.17 | 19 | [WD-1](10_docs.md#wd-1), [WD-2](10_docs.md#wd-2), [WD-3](10_docs.md#wd-3), [WD-4](10_docs.md#wd-4), [WD-5](10_docs.md#wd-5), [WD-6](10_docs.md#wd-6), [WD-9](10_docs.md#wd-9), [WD-10](10_docs.md#wd-10), [WD-11](10_docs.md#wd-11), [WD-13](10_docs.md#wd-13), [WD-16](10_docs.md#wd-16), [WD-17](10_docs.md#wd-17), [WD-25](10_docs.md#wd-25), [WD-26](10_docs.md#wd-26), [WV-17](20_verification.md#wv-17), [WV-25](20_verification.md#wv-25), [WS-2](30_scalability_performance.md#ws-2), [WT-1](50_site_as_software.md#wt-1), [WT-2](50_site_as_software.md#wt-2) | [WR-3](55_how_the_site_is_made.md#wr-3), [WR-5](55_how_the_site_is_made.md#wr-5) |
| A number of speed or memory without its version | 7 | [WD-15](10_docs.md#wd-15), [WS-1](30_scalability_performance.md#ws-1), [WS-4](30_scalability_performance.md#ws-4), [WS-5](30_scalability_performance.md#ws-5), [WS-8](30_scalability_performance.md#ws-8), [WS-9](30_scalability_performance.md#ws-9), [WP-13](40_other_pages.md#wp-13) | [WR-4](55_how_the_site_is_made.md#wr-4) |
| A rule promises more than is done | 6 | [WV-3](20_verification.md#wv-3), [WV-4](20_verification.md#wv-4), [WV-8](20_verification.md#wv-8), [WV-13](20_verification.md#wv-13), [WV-33](20_verification.md#wv-33), [WP-1](40_other_pages.md#wp-1) | [WR-6](55_how_the_site_is_made.md#wr-6) |
| A check does not name its evidence | 4 | [WV-5](20_verification.md#wv-5), [WV-6](20_verification.md#wv-6), [WV-16](20_verification.md#wv-16), [WV-29](20_verification.md#wv-29) | [WR-5](55_how_the_site_is_made.md#wr-5) |
| Everything else: wording, content, display, access | 22 | [WD-7](10_docs.md#wd-7), [WD-8](10_docs.md#wd-8), [WD-12](10_docs.md#wd-12), [WD-18](10_docs.md#wd-18), [WD-23](10_docs.md#wd-23), [WD-24](10_docs.md#wd-24), [WD-27](10_docs.md#wd-27), [WV-19](20_verification.md#wv-19), [WV-31](20_verification.md#wv-31), [WV-34](20_verification.md#wv-34), [WS-6](30_scalability_performance.md#ws-6), [WS-10](30_scalability_performance.md#ws-10), [WP-10](40_other_pages.md#wp-10), [WP-11](40_other_pages.md#wp-11), [WP-12](40_other_pages.md#wp-12), [WP-15](40_other_pages.md#wp-15), [WP-16](40_other_pages.md#wp-16), [WP-17](40_other_pages.md#wp-17), [WT-3](50_site_as_software.md#wt-3), [WT-4](50_site_as_software.md#wt-4), [WT-5](50_site_as_software.md#wt-5), [WT-6](50_site_as_software.md#wt-6) | – |

The items below are proposals for the way of working. They come after the repairs, and none of them is needed for a repair.

| ID | Severity | Finding | Evidence |
|---|---|---|---|
| [WR-1](#wr-1) | Medium | Verdicts are typed by hand in many places; the tables that the build makes from data are right, the typed sentences are often old | CHECKED |
| [WR-2](#wr-2) | Medium | Nothing reminds anybody of a sentence with "not yet", "under way" or "planned for 0.16" | RUN |
| [WR-3](#wr-3) | Medium | The guide's examples are tested, but with gaps, and the wrong examples came through these gaps | READ, RUN |
| [WR-4](#wr-4) | Medium | Numbers of speed and memory stand without the version they belong to | CHECKED |
| [WR-5](#wr-5) | Medium | A check does not carry its evidence as data, so no script can look after it | CHECKED |
| [WR-6](#wr-6) | Medium | The rules of testing and judging stand in several places, and each place promises a little more than is done | CHECKED |
| [WR-7](#wr-7) | Low | Open faults are told in five places | CHECKED |

## Medium

### <a id="wr-1"></a>WR-1. Verdicts are typed by hand in many places; the tables that the build makes from data are right, the typed sentences are often old

**Medium** · CHECKED: each finding was given its cause; the words were counted by a script outside the marks `gen:` · effort 1 day: two functions in `build/build.py`, then the places named in the findings · **NOT APPROVED**

- **Concerns:** [WV-2](20_verification.md#wv-2), [WV-7](20_verification.md#wv-7), [WV-14](20_verification.md#wv-14), [WV-20](20_verification.md#wv-20), [WV-21](20_verification.md#wv-21), [WV-22](20_verification.md#wv-22), [WV-23](20_verification.md#wv-23), [WV-24](20_verification.md#wv-24), [WV-32](20_verification.md#wv-32), [WP-2](40_other_pages.md#wp-2), [WP-3](40_other_pages.md#wp-3), [WP-4](40_other_pages.md#wp-4), [WP-7](40_other_pages.md#wp-7), [WP-14](40_other_pages.md#wp-14); in the guide [WD-20](10_docs.md#wd-20), [WD-21](10_docs.md#wd-21), [WD-22](10_docs.md#wd-22)
- **Today:** The verdict of a check stands in `data/verification.json`, and every table takes it from there. Beside the tables, 56 pages hold some 46,900 words typed by hand, and many of these sentences say again what passed, failed or runs: the opening of an area page, its description for search engines, a cell of `data/capabilities.json`.
- **Found:** In the 17 findings named above the old thing is the verdict of a check, its reason or its state. In the tables that the build makes from the rows one verdict of 124 was wrong, that of `checkpoints-8` ([WV-1](20_verification.md#wv-1)), because the row itself is old; two more are right for the version they were judged with and would probably come out better today ([WV-23](20_verification.md#wv-23)).
- **Proposed change:** (1) The first sentence of every area page and study page, and its `<meta name="description">`, are written by the build from the rows (verdict, date, outcome). (2) A typed sentence elsewhere that states a verdict carries it, invisibly for the reader: `<span data-check="cosmology-3" data-verdict="pass">…</span>`; `build.py --check` compares it with the row and stops the upload when they differ. (3) In the guide, which lies in the other repository, a link to the check's page stands in place of the verdict.
- **Ask the Author:** "WR-1: May the opening sentences be written by the build from the data, and may typed sentences about a verdict carry the check's ID, so that the build stops when a sentence is out of date?"

### <a id="wr-2"></a>WR-2. Nothing reminds anybody of a sentence with "not yet", "under way" or "planned for 0.16"

**Medium** · RUN: `python3 stale_states.py SITE` and `… --all` on commit `58353a9`; output in `evidence/tools/stale_states_58353a9.txt` · effort 1 hour · **NOT APPROVED**

- **Concerns:** [WV-10](20_verification.md#wv-10), [WV-12](20_verification.md#wv-12), [WV-14](20_verification.md#wv-14), [WV-15](20_verification.md#wv-15), [WV-26](20_verification.md#wv-26), [WV-32](20_verification.md#wv-32), [WS-3](30_scalability_performance.md#ws-3), [WP-3](40_other_pages.md#wp-3), [WP-7](40_other_pages.md#wp-7), [WP-8](40_other_pages.md#wp-8)
- **Today:** After a release a person reads the live Verification pages (D51; the checklist of 0.17 asks for "nothing left that says 'not yet in the release' about what is in it").
- **Found:** A script of this review, `evidence/tools/stale_states.py` (it only reads), lists such sentences in the 85 typed files. Seven plan something for a version that is already out, and all seven are old. 101 more say how things stand today. Places of the ten findings above are among these 108; reading the list takes ten minutes.
- **Proposed change:** Take the script, or its idea, into `build/`: the certain cases stop the build; the others are printed at a release and read once. One line for it in the checklist of the next release.
- **Ask the Author:** "WR-2: May a script like `stale_states.py` become part of the build, so that plans for past versions stop it and the open statements are read once at each release?"

### <a id="wr-3"></a>WR-3. The guide's examples are tested, but with gaps, and the wrong examples came through these gaps

**Medium** · READ: the test; RUN: the findings above · effort 1 day · **NOT APPROVED**

- **Concerns:** [WD-1](10_docs.md#wd-1), [WD-2](10_docs.md#wd-2), [WD-6](10_docs.md#wd-6), [WD-10](10_docs.md#wd-10), [WD-11](10_docs.md#wd-11), [WD-13](10_docs.md#wd-13), [WD-25](10_docs.md#wd-25), [WD-26](10_docs.md#wd-26); `solver/src/run/runfile/tests.rs:586-633` (`every_run_file_of_the_guide_is_read`)
- **Today:** The test reads every complete run file of the guide. Of a piece of a run file it asks only whether the name of each key occurs anywhere on the page of keys.
- **Found:** So `[initial_data.star]` passes, because `star` occurs there (as a list of tables). Keys in running text are not looked at (`machine = "ours.toml"`), nor the warnings that a complete example draws. Commands, the names of output files and the attributes named in the text have no test. Here a script compared all 575 keys of 57 pieces with the table in which they stand and found one wrong form, the commands were tried by hand.
- **Proposed change:** (1) Read each piece inside the smallest complete run file of its chapter, with the same function `settings`. (2) A complete example draws no warning, or the text says which. (3) Every `key = value` in back-quotes goes through the table of keys, with its type. (4) Every line that begins with `roemer` goes through the program's own reading of its options. (5) The table of commands is printed by the program, as the page of keys is ([WD-5](10_docs.md#wd-5)).
- **Ask the Author:** "WR-3: May the test of the guide's examples be extended to pieces in their own table, warnings, keys in running text and commands?"

### <a id="wr-4"></a>WR-4. Numbers of speed and memory stand without the version they belong to

**Medium** · CHECKED: in the findings named above · effort 1 to 2 days · **NOT APPROVED**

- **Concerns:** [WD-15](10_docs.md#wd-15), [WS-1](30_scalability_performance.md#ws-1), [WS-4](30_scalability_performance.md#ws-4), [WS-5](30_scalability_performance.md#ws-5), [WS-8](30_scalability_performance.md#ws-8), [WS-9](30_scalability_performance.md#ws-9), [WP-13](40_other_pages.md#wp-13)
- **Today:** `data/measurements.json` has date and source for most measurements. The text beside the tables and the guide quote numbers without them.
- **Found:** 0.17 made the vacuum equations 3.6 times as fast on one core and a vacuum step up to 1.45 times on a card, and cut the memory of a large grid by a third. The pages still have the numbers of 0.2 to 0.14 (speeds of the cards, "about 50 times", RAM expansion) or rules of memory from before 0.17 (the guide), and a reader cannot see that they are old.
- **Proposed change:** A number of speed or memory is typed once, in `data/measurements.json`, with version, date and device. Text takes it by its name, and the build prints it with the version: "9.3 ns a point (0.17, December 2026)". For memory a script runs `roemer check` on about six fixed run files at each release and writes the table. The build lists every number that is more than two releases old.
- **Ask the Author:** "WR-4: May numbers of speed and memory be stored once, with their version, and be printed with it wherever they are quoted?"

### <a id="wr-5"></a>WR-5. A check does not carry its evidence as data, so no script can look after it

**Medium** · CHECKED: in the findings named above · effort 2 days, most of it for filling the fields; the 124 rows can be done area by area · **NOT APPROVED**

- **Concerns:** [WV-4](20_verification.md#wv-4), [WV-5](20_verification.md#wv-5), [WV-6](20_verification.md#wv-6), [WV-16](20_verification.md#wv-16), [WV-25](20_verification.md#wv-25), [WV-29](20_verification.md#wv-29), [WV-33](20_verification.md#wv-33), [WT-1](50_site_as_software.md#wt-1); `data/verification.json`, `build/check_pages.py`
- **Today:** A row has its paper, criteria, outcome and, in 56 of 124 rows, a commit, a file or a test somewhere in its text.
- **Found:** 68 rows name no source; eight name a criterion that no test asserts; some rest on tests that no release runs; nine pages link run files that 0.17 does not read; a tenth links a file that does not exist at the commit it names.
- **Proposed change:** Four fields for each row: `test` (file and name, and whether a release runs it), `record` (file and commit), `run_files`, and `read_by` (the version that reads them). The build looks them up in the tag with `git`: the test is there, the file is there at that commit. Once per release `roemer check` reads each linked run file with the version named. The check's page shows the four lines, so a sceptical reader gets from every number to its evidence in one step.
- **Ask the Author:** "WR-5: May each check get the four fields test, record, run files and version, area by area, with a build check that what they name exists?"

### <a id="wr-6"></a>WR-6. The rules of testing and judging stand in several places, and each place promises a little more than is done

**Medium** · CHECKED: in the findings named above · effort 2 hours · **NOT APPROVED**

- **Concerns:** [WV-3](20_verification.md#wv-3), [WV-4](20_verification.md#wv-4), [WV-8](20_verification.md#wv-8), [WV-13](20_verification.md#wv-13), [WV-33](20_verification.md#wv-33), [WP-1](40_other_pages.md#wp-1)
- **Today:** "Fixed before the run", "published only when its whole test suite passes", "every GPU result equals the processor's", "every comparison … leaves an automated test behind", "asserted in the tests", "differs in the last bit".
- **Found:** Each of these is nearly true, and the exceptions are told openly somewhere else on the site. Two decisions of 28 December (D153, a release with a miss on record; D154, small releases run a part of the tests) changed the rules again.
- **Proposed change:** One short section "How we test and judge" on `verification.html`: six sentences, each true as it stands, with the date of the decision behind it and the exceptions counted by the build (criteria set before the run 17, after an earlier result was known 15, judged again by the same criteria 3, changed after a miss 1). Everywhere else a link to it.
- **Ask the Author:** "WR-6: May the rules of testing and judging be told once, on the overview page, with their exceptions counted, and be linked from the other pages?"

## Low

### <a id="wr-7"></a>WR-7. Open faults are told in five places

**Low** · CHECKED: in the findings named above · effort 1 day · **NOT APPROVED**

- **Concerns:** [WP-3](40_other_pages.md#wp-3), [WP-7](40_other_pages.md#wp-7), [WV-15](20_verification.md#wv-15), [WV-31](20_verification.md#wv-31), [WD-21](10_docs.md#wd-21); `software.html:101-104`, `releases.html:61-64`, `verification/open-problems.html`, `docs/validation.html` ("Known limitations"), `features.html` (from `data/capabilities.json`)
- **Today:** The same faults are told in five texts of different age.
- **Found:** The four paragraphs on `releases.html` are an older state of the four on `software.html`; `features.html` calls a fault not repaired for which an option exists since 0.15; the list of open problems holds six that are repaired.
- **Proposed change:** One list in `data/` with the fields: what goes wrong, whom it concerns, what to do, since, repaired in. Each page prints its selection: Software and Features the faults of the current release that concern a user, Open problems all of them, the history the repaired ones. The guide links to it.
- **Ask the Author:** "WR-7: May the open faults become one list in the data, from which each page prints its part?"

