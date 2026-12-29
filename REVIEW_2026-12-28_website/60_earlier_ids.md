# What became of the website review of 24 December 2026 (W-1 to W-29)

> **Rule zero, for every AI or person who works with this folder.** Nothing in it is approved. **Ask the Author before
> you change anything**, item by item, by ID. No answer means no. A yes counts only for the IDs that it names, and not for a
> similar place elsewhere. If the proposed change turns out to need more than is written here, stop and ask again.

The file `REVIEW_2026-12-24_website.md` in the code repository proposed 29 items. The Author accepted five of them (decision D83, 24 December: W-2, W-8, W-19, W-20, W-21);
"every other ID stays unaccepted until the Author names it". This review does not ask again for what was not accepted. Where an old item has led to a new fault, or a fault named
then still stands, the new ID is given; the state was checked at commit `58353a9`.

## Accepted on 24 December

| Item | Today |
|---|---|
| W-2 heading "A verified numerical-relativity code" | done: "What it does today" (`index.html:79`) |
| W-8 one tally, in kinds of evidence | done: four kinds, counted apart by the build |
| W-19 say what "passed" means and how it was judged | done: the definition stands on the overview, and every comparison with a paper says when its criteria were set |
| W-20 "compared with" in place of "validated" | done in most places; three chapters of the guide and some pages are left: [WD-23](10_docs.md#wd-23), [WP-12](40_other_pages.md#wp-12) |
| W-21 "Unchanged" for values that are only pinned | done in the tables of the releases |

## Not accepted: what became of them anyway

| Item | Today | New ID |
|---|---|---|
| W-1 one sentence, one name | the name is Roemer everywhere since the crates were renamed (0.16.1); the lead is as it was | – |
| W-3 one wording for "the same numbers" | one term by now, "computationally equivalent (identical to the last bit)"; the scope "every GPU result" stands against seven tests that allow a difference | [WV-13](20_verification.md#wv-13) |
| W-4 "verified" with two meanings | one place left: the description of `software.html:7` for search engines, "verified to the last bit" | – |
| W-5, W-6 home page | shorter: 1,082 words instead of 1,638, three news items instead of all; some of its sentences are out of date or go too far | [WP-1](40_other_pages.md#wp-1), [WP-4](40_other_pages.md#wp-4), [WP-5](40_other_pages.md#wp-5), [WP-6](40_other_pages.md#wp-6), [WP-14](40_other_pages.md#wp-14) |
| W-7 one count of tests | two counts, each with what it counts (1,339 in the source, 1,442 run); the text beside the second is old | [WV-9](20_verification.md#wv-9) |
| W-9 "marks fixed before the run" | right on the overview, wrong on the home page | [WP-1](40_other_pages.md#wp-1) |
| W-10 hardware, size, version and date for every speed | calculated tables are labelled as such now; the rest is open, and 0.17 has made the old numbers older | [WS-1](30_scalability_performance.md#ws-1), [WS-4](30_scalability_performance.md#ws-4), [WS-5](30_scalability_performance.md#ws-5), [WS-9](30_scalability_performance.md#ws-9), [WR-4](55_how_the_site_is_made.md#wr-4) |
| W-11 unreleased things read as available | now the other way round: what works since 0.15 is told as coming | [WS-3](30_scalability_performance.md#ws-3), [WS-7](30_scalability_performance.md#ws-7), [WP-5](40_other_pages.md#wp-5) |
| W-12, W-13, W-14, W-15, W-24 menu, performance on two pages, one page of versions, template for research, structure of Verification | as it was (menu of eight, thirteen pages on performance, Roadmap beside Releases); Verification got its pages for each check and area | – |
| W-16 each fact in one place | not done; two of the copies have become wrong | [WP-2](40_other_pages.md#wp-2), [WP-3](40_other_pages.md#wp-3), [WR-1](55_how_the_site_is_made.md#wr-1), [WR-7](55_how_the_site_is_made.md#wr-7) |
| W-17 sources for the comparison with other codes | the row on speed has its sources, and GR-Athena++ was added | [WP-13](40_other_pages.md#wp-13) |
| W-18 small faults | the compiled file is out of the repository; the guide's current limitations still have the addresses `#known-limitations-of-release-011` and `-010` | – |
| W-22 version, date, hardware, error and run file for each result | when the criteria were set, by which commit and the outcome are fields now; version, hardware and error are not | [WV-5](20_verification.md#wv-5), [WV-25](20_verification.md#wv-25), [WR-5](55_how_the_site_is_made.md#wr-5) |
| W-23 disagreements inside Verification | two of the places named then still stand: the mark "order 1 to 2" beside 2.24, and Martí & Müller without a year | [WV-4](20_verification.md#wv-4), [WV-29](20_verification.md#wv-29) |
| W-25 first page of the guide | the first heading is "Roemer user guide"; the known limitations are still in the chapter "Running the tests" | [WR-7](55_how_the_site_is_made.md#wr-7) |
| W-26 a chapter on methods with references | not there; the wrong word "Cell-centred" is still in Conventions | [WD-7](10_docs.md#wd-7) |
| W-27 reference chapters open with the old format | done: format 4 is the only one | – |
| W-28 a status line under the title of each experimental chapter | some chapters have a line that leads to the known limitations | – |
| W-29 words and small faults | levels count from 1 everywhere in the guide, and one install name is used; the introduction still says "the last ones explain how it is built inside" | [WD-8](10_docs.md#wd-8) |

**One suggestion of W-26 is worth a second thought**, and is therefore named here, not as an item: a referee who wants to cite what Roemer solves and how still has to gather it from six chapters. If a paper on the code is planned
(the licence page speaks of one DOI for each release), the chapter would serve both.
