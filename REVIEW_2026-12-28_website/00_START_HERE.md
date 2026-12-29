# Review of the website numericalsolution.com against Roemer 0.17.0, 28 December 2026

> **Rule zero, for every AI or person who works with this folder.** Nothing in it is approved. **Ask the Author before
> you change anything**, item by item, by ID. No answer means no. A yes counts only for the IDs that it names, and not for a
> similar place elsewhere. If the proposed change turns out to need more than is written here, stop and ask again.

Written for an AI that will work with the Author on the website. The review is finished. Apart from this folder nothing was changed in either repository.

## In short

- **What the build makes from data is right nearly everywhere.** The verdicts of the 124 checks (one is out of date, [WV-1](20_verification.md#wv-1); two would probably come out better today, [WV-23](20_verification.md#wv-23)), their counts, the test records of the releases and the table of
  cards agree with the project's records. A site built anew should stand on the same base.
- **What is typed by hand is often one to three releases old.** The same check is "passed" in the table and "failed" in the first sentence of its page ([WV-20](20_verification.md#wv-20), [WV-21](20_verification.md#wv-21), [WP-2](40_other_pages.md#wp-2)); Releases opens
  with warnings of 0.14 ([WP-3](40_other_pages.md#wp-3)); what works since 0.15 is told as coming ([WP-5](40_other_pages.md#wp-5), [WS-3](30_scalability_performance.md#ws-3)). More than a third of all findings have this one cause.
- **Some instructions fail with 0.17.0:** two lines of the guide are refused by the program ([WD-1](10_docs.md#wd-1), [WD-11](10_docs.md#wd-11)), one example uses a setting of which its own chapter says that a binary fails with it ([WD-12](10_docs.md#wd-12)), `roemer cce` does not find a named
  worldtube ([WD-10](10_docs.md#wd-10)), "Repeat it" on the page about black holes at 0.004 M does not run ([WS-2](30_scalability_performance.md#ws-2)), and many linked run files need another version than the page says ([WV-25](20_verification.md#wv-25)).
- **A few promises go further than what is done:** pass marks "fixed before the run" ([WP-1](40_other_pages.md#wp-1)), "only when its whole test suite passes" ([WV-3](20_verification.md#wv-3)), "asserted in the tests" ([WV-4](20_verification.md#wv-4)). The true
  sentence is good enough each time, and it stands elsewhere on the site already.
- **What 0.17 made faster and smaller is hardly told,** and the older numbers do not name their version ([WS-8](30_scalability_performance.md#ws-8), [WS-1](30_scalability_performance.md#ws-1), [WS-5](30_scalability_performance.md#ws-5), [WD-15](10_docs.md#wd-15)).

## The files

| Part | File | What was done |
|---|---|---|
| The guide (docs/), 30 pages | [10_docs.md](10_docs.md) | every run file, key, command and code example was tried with a build of v0.17.0; the numbers were compared with their records |
| Verification: 200 pages of checks and lists, 15 release records, 22 written pages | [20_verification.md](20_verification.md) | all 124 checks with their longer texts, the overview, open problems, the nine areas, the five reproductions, checkpoints, equivalence, the release test and the records of 15 releases |
| Scalability and performance, 13 pages | [30_scalability_performance.md](30_scalability_performance.md) | all pages compared with the records; the planner of 0.17.0 was run, and releases 0.16.1 and 0.17.0 were timed on a processor |
| Home, Software, Roadmap, Releases, Research, About, legal pages | [40_other_pages.md](40_other_pages.md) | compared with the data, the changelog, the branches and the package registries |
| The site as software | [50_site_as_software.md](50_site_as_software.md) | the build was run on a copy; every page was opened at three widths; every link was followed |
| How the site is made | [55_how_the_site_is_made.md](55_how_the_site_is_made.md) | where the findings come from, and seven proposals that would prevent most of them |
| The review of 24 December | [60_earlier_ids.md](60_earlier_ids.md) | what became of its items W-1 to W-29 |
| Questions | [01_questions.md](01_questions.md) | one question for each finding, ready to be put to the Author, High first |
| Evidence | `evidence/` | run files, outputs, a script that lists sentences that grow old, a picture |

## Findings: 100 (18 high, 52 medium, 30 low)

| High | |
|---|---|
| [WD-1](10_docs.md#wd-1) | `machine = "ours.toml"` is refused; the key is `machine_file` |
| [WD-10](10_docs.md#wd-10) | `roemer cce` does not find a worldtube whose observer has a `name`, and two worldtubes must have names |
| [WD-11](10_docs.md#wd-11) | The star of `kind = "xcts"` is written `[initial_data.star]`, which the program refuses |
| [WD-12](10_docs.md#wd-12) | The run file of the LORENE chapter sets `rho_atm = 1e-11`, with which the same chapter says the binary fails |
| [WD-24](10_docs.md#wd-24) | The guide's first run loses 13 % of its central density, and the guide names the wrong cause: it is the small box, not the coarse grid |
| [WV-1](20_verification.md#wv-1) | "Checkpoints of roemer 0.9 resume" is shown as passed; 0.17.0 refuses every checkpoint of 0.16 and older |
| [WV-2](20_verification.md#wv-2) | Two pages still say that the strong gauge waves pass in both formulations; the corrected rows say that CCZ4 misses at the coarsest grid |
| [WV-3](20_verification.md#wv-3) | "A release is published only when its whole test suite passes", above a table in which the newest release is "Failed" |
| [WV-4](20_verification.md#wv-4) | "Asserted in the tests": for eight rows no test asserts what the page says |
| [WV-20](20_verification.md#wv-20) | The page on scalar-induced waves opens with "The comparison fails"; further down it passed, on the paper's own grid |
| [WV-21](20_verification.md#wv-21) | The first sentences of seven area pages, or their descriptions for search engines, contradict the tables below them |
| [WV-22](20_verification.md#wv-22) | The black-hole binary: its first page still says "Judged on 23 December 2026: passed" |
| [WV-23](20_verification.md#wv-23) | Thin-walled boson stars: the page says that the solver returns stars that are no solutions; the solver was repaired in 0.16 |
| [WV-25](20_verification.md#wv-25) | "Reproducing it": of the five study pages three name versions that cannot read the linked files, and eight check pages link files that 0.17 refuses |
| [WS-2](30_scalability_performance.md#ws-2) | "Repeat it" on the page "Black holes at 0.004 M" does not work: the command breaks in the shell, the package does not exist, and 0.17.0 refuses the table for the run file |
| [WP-1](40_other_pages.md#wp-1) | The home page says the pass marks were "fixed before the run" and names four examples; for three of them the site's own data say the opposite |
| [WP-2](40_other_pages.md#wp-2) | The cosmology comparison has three different states: failed on Software, in progress on Releases and in the Roadmap's 0.11 row, passed on Verification and Features |
| [WP-3](40_other_pages.md#wp-3) | Releases opens with four paragraphs from release 0.14 as if they were current: two faults "not yet repaired" that were repaired, a collision that "failed" and now passes |

## How to work with this

1. Read rule zero again. Then ask the Author with the questions of [01_questions.md](01_questions.md), in groups of five to ten, and write each answer beside its ID.
2. **Check first.** The review read the website at commit `58353a9` and the code at `v0.17.0`. Both have moved on since, and a finding may be settled. On 29 December the website's `main` was at `89f3be2`
   (two commits on the Roadmap: the lines of `roadmap.html` after 51 are one higher, the rows below 0.18 in `data/versions.json` eight); they settle none of the findings.
3. **Change the source, not the page.** Text between `<!-- gen:NAME -->` marks is written by `build/build.py` from `data/`, `partials/` or the code repository. `docs/` is built from `docs/guide/src` of the code
   repository (branch `guide-release`, then merged into `main`), so every `WD` item is changed there.
4. A question that also asks for a change of the program or of a test is two questions; a yes to the text is no yes to the code.
5. Afterwards `./deploy.sh --dry-run`, which builds and checks. Uploading is the Author's decision.

A sensible order, by what a visitor suffers from most:

| | Findings | Work by hand |
|---|---|---|
| 1. Instructions that fail | [WD-1](10_docs.md#wd-1), [WD-11](10_docs.md#wd-11), [WD-12](10_docs.md#wd-12), [WD-10](10_docs.md#wd-10) (text), [WD-24](10_docs.md#wd-24), [WS-2](30_scalability_performance.md#ws-2), [WV-25](20_verification.md#wv-25), [WV-1](20_verification.md#wv-1) | half a day |
| 2. Verdicts that contradict the data | [WV-20](20_verification.md#wv-20), [WP-2](40_other_pages.md#wp-2), [WV-21](20_verification.md#wv-21), [WV-22](20_verification.md#wv-22), [WV-23](20_verification.md#wv-23), [WV-2](20_verification.md#wv-2), [WP-3](40_other_pages.md#wp-3), [WV-7](20_verification.md#wv-7), [WV-14](20_verification.md#wv-14), [WV-24](20_verification.md#wv-24), [WV-32](20_verification.md#wv-32), [WP-4](40_other_pages.md#wp-4), [WP-7](40_other_pages.md#wp-7), [WD-20](10_docs.md#wd-20), [WD-21](10_docs.md#wd-21), [WD-22](10_docs.md#wd-22) | half a day |
| 3. Promises that go too far | [WP-1](40_other_pages.md#wp-1), [WV-3](20_verification.md#wv-3), [WV-4](20_verification.md#wv-4), [WV-8](20_verification.md#wv-8), [WV-13](20_verification.md#wv-13), [WV-33](20_verification.md#wv-33) | half a day |
| 4. Two lines of style that make headings and phone pages readable | [WT-4](50_site_as_software.md#wt-4), [WT-5](50_site_as_software.md#wt-5) (second part) | minutes |
| 5. Speed and memory | [WS-3](30_scalability_performance.md#ws-3), [WS-8](30_scalability_performance.md#ws-8), [WS-5](30_scalability_performance.md#ws-5), [WD-15](10_docs.md#wd-15), [WS-7](30_scalability_performance.md#ws-7), [WS-6](30_scalability_performance.md#ws-6), [WS-4](30_scalability_performance.md#ws-4), [WS-1](30_scalability_performance.md#ws-1) | one to two days |
| 6. The rest, then the way of working | all others; [WR-1](55_how_the_site_is_made.md#wr-1) to [WR-7](55_how_the_site_is_made.md#wr-7) | as the Author likes |

What some items need besides an editor:

| Need | Findings |
|---|---|
| An RTX 4090, minutes to half an hour each | [WS-1](30_scalability_performance.md#ws-1), [WS-9](30_scalability_performance.md#ws-9), [WP-13](40_other_pages.md#wp-13) (second part) |
| The planner of 0.17.0 on a processor, eight minutes | [WS-4](30_scalability_performance.md#ws-4) |
| A change of the program or its tests (ask separately) | [WD-10](10_docs.md#wd-10), [WD-25](10_docs.md#wd-25), [WD-26](10_docs.md#wd-26), [WV-6](20_verification.md#wv-6), [WV-13](20_verification.md#wv-13), [WV-33](20_verification.md#wv-33), [WR-3](55_how_the_site_is_made.md#wr-3) |
| A decision that only the Author can make | [WP-15](40_other_pages.md#wp-15) (a legal text), [WT-3](50_site_as_software.md#wt-3) (what is deleted online), [WV-16](20_verification.md#wv-16) (which causes are named), [WV-23](20_verification.md#wv-23) (whether two checks are judged again) |

## What was compared with what

| | |
|---|---|
| Website | repository `NumericalSolutionWWW`, commit `58353a9` of 28 December 2026 ("Release 0.17.0") |
| Code | tag `v0.17.0`, commit `d9e78ffe`; built and run on a processor with 4 cores, without a graphics card; release 0.16.1 beside it where versions are compared |

**Not done, so that nobody takes silence for approval:**

- The live site was not opened; only the pages of the repository were judged.
- No speed of a graphics card was measured, and no test ran on one. Such numbers were compared with the project's own records.
- No paper was opened. A paper's number was compared with the project's files, not with the paper.
- The long runs (the binary, the mergers, the universe of 512³ points) were not repeated; their pages were compared with the stored results. LORENE's and FUKA's own data were not at hand.
- Films were checked for how they are shown, not for their physics. The legal texts were read for contradictions, not as a lawyer would.

## How to read a finding

Every finding names the place (file and line at commit `58353a9`, and the source from which the place is built), what the site
says, what the released code or the stored record says, and the evidence:

- **RUN**: tried with the released program or its libraries; the command or script is given or lies in `evidence/`.
- **CHECKED**: compared with a file of the project (a record, a result, the source), mostly by a script; the file is named.
- **READ**: found by reading; a second look by the receiving side is wise.

Severity: **High**: a visitor gets a wrong result, a command that fails, or a claim that the record does not carry.
**Medium**: misleading, out of date, or two places that disagree. **Low**: wording, polish, small slips.

Effort is a rough guess for a person who does it by hand, without the time for asking: S is up to two hours, M half a day to two days. It is there to compare the items, not to plan with.

IDs: `WD` guide, `WV` verification, `WS` scalability and performance, `WP` other pages, `WT` the site as software, `WR` how the site is made. Earlier
reviews used `W-`, `WEB-`, `VER-` and `DOC-`; those IDs are quoted, never reused. Decisions of the Author are quoted by their number (D83, D153 …) from the register in the code repository,
`context_ai_assisted_development/08_documentation/distribution_plan.md`.
