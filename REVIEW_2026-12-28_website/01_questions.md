# What to ask the Author, in order

> **Rule zero, for every AI or person who works with this folder.** Nothing in it is approved. **Ask the Author before
> you change anything**, item by item, by ID. No answer means no. A yes counts only for the IDs that it names, and not for a
> similar place elsewhere. If the proposed change turns out to need more than is written here, stop and ask again.

One question for each item, ready to be put to the Author. High items first. Put them in groups of five to ten, with the ID, and write the answer down beside the ID.

## High (18)

- [WD-1](10_docs.md#wd-1): May the GPU chapter say `machine_file = "ours.toml"` instead of `machine = "ours.toml"`?
- [WD-10](10_docs.md#wd-10): `roemer cce` cannot find a worldtube with a `name`, and 0.17 demands names for two worldtubes. Shall the program be repaired (find worldtubes by their radius attribute), the guide be changed, or both?
- [WD-11](10_docs.md#wd-11): May the XCTS example say `[[initial_data.star]]`?
- [WD-12](10_docs.md#wd-12): Shall the LORENE example use `rho_atm = 1e-10`, or keep `1e-11` with `reset_below = 1e-6` and `cold_below = 1e-4`?
- [WD-24](10_docs.md#wd-24): May the guide's first run get a wider box, or at least name the near boundary as the cause of the 13 % and not the grid spacing?
- [WV-1](20_verification.md#wv-1): The site says that checkpoints of roemer 0.9 still resume, but 0.17 refuses all of 0.16 and older. May the row be retired and one sentence say what holds since 0.17?
- [WV-2](20_verification.md#wv-2): May the summary sentences on the gauge waves follow the corrected rows (CCZ4 misses at the coarsest grid)?
- [WV-3](20_verification.md#wv-3): The page says that a release goes out only when the whole suite passes, and 0.17.0 went out with one miss on record. May the rule be worded as it was applied, and may the table say what failed?
- [WV-4](20_verification.md#wv-4): For eight checks the page names a criterion that the test does not assert, for example an order of 1 to 2 for the star's oscillation. May the texts be set to what the tests assert?
- [WV-20](20_verification.md#wv-20): May the beginning, the list of contents and the end of the page on scalar-induced waves, and the description of the cosmology page, say that the comparison passed on 512³ points?
- [WV-21](20_verification.md#wv-21): On seven area pages the opening lines disagree with the page's own table. May they be corrected, and may the build write the counts in future?
- [WV-22](20_verification.md#wv-22): May the first page of the orbiting binary say "in progress" like all the others?
- [WV-23](20_verification.md#wv-23): May the row and the open problem say "the solver of 0.15 returned …; repaired in 0.16"? And shall the two checks of boson stars, `fields-12` and `fields-13`, be judged once more with 0.17, whose stars now agree?
- [WV-25](20_verification.md#wv-25): May every page that offers a run file say with which version it runs, and may the merger's link lead to `main`?
- [WS-2](30_scalability_performance.md#ws-2): May the section "Repeat it" of the page on black holes at 0.004 M get the commands and keys of 0.17 (`roemer-gpu`, `first_level = 5, 5, 9`), the memory that 0.17.0 calculates, and a line that the times are from before 0.17?
- [WP-1](40_other_pages.md#wp-1): May the home page say that only about half of the comparisons had their pass marks fixed before the run?
- [WP-2](40_other_pages.md#wp-2): May Software, Releases and the Roadmap's 0.11 row say that the cosmology comparison passes since 25 December on the paper's grid of 512³ points?
- [WP-3](40_other_pages.md#wp-3): May the four paragraphs of release 0.14 at the top of Releases be replaced by one line that leads to the current warnings on Software?

## Medium (52)

- [WD-2](10_docs.md#wd-2): May the Outputs chapter describe the files of several `fields` observers by their `name`, as 0.17 writes them?
- [WD-3](10_docs.md#wd-3): May the sentence on extensions and the GPU in the run-file chapter be brought in line with the Extensions chapter?
- [WD-6](10_docs.md#wd-6): Should the FUKA example read the horizon on level 8, or should the chapter say why the warning can be ignored? And is the rule 1.5 or 2 times?
- [WD-9](10_docs.md#wd-9): May the guide stop calling 1e-10 and η = 2 defaults, now that 0.17 requires both keys?
- [WD-13](10_docs.md#wd-13): May the two sentences about `fluid_budget_pending` name the checkpoint's section `fluid.budget` instead?
- [WD-14](10_docs.md#wd-14): May the sentence that parallel sums can differ from run to run be cut? It has not been true since 0.15.
- [WD-15](10_docs.md#wd-15): May the memory figures (38 million points, 1.7 kB, 13 million points, the neutrinos' 18 + 130 and the magnetic field's 31 + 35 values) be replaced by what `roemer check` of 0.17 prints, in one table that all pages point to?
- [WD-20](10_docs.md#wd-20): May the known limitation about the magnetic outer boundary be brought in line with the Magnetic-fields chapter, and may both say that the binary's test with `"gradient"` missed its criteria?
- [WD-21](10_docs.md#wd-21): May the guide and the check page say that the cause of the magnetised star's false field is shown, as the verification table does?
- [WD-25](10_docs.md#wd-25): May the guide say at `keep_last` that a universe cannot be continued? And should `roemer check` refuse the key there (a change of the code)?
- [WD-26](10_docs.md#wd-26): May the guide say in the Proca chapter that `[grid.chains]` leaves the boxes in place, and shall `roemer check` say it too (a change of the program)?
- [WV-5](20_verification.md#wv-5): 68 passed checks give no way to look them up. May every such row get the path and name of its test, with a build check that none is missing?
- [WV-6](20_verification.md#wv-6): Five passed checks rest on tests that no release runs. May the pages say when each was last run, and should the two one-minute tests join the regular suite?
- [WV-7](20_verification.md#wv-7): The release-test page calls the cosmology comparison open and the waveform at infinity passed; the rows say the opposite. May the pages follow the rows?
- [WV-8](20_verification.md#wv-8): The page demands identical bits for two runs that differ by up to 2.3·10⁻⁸ in 0.17.0. May it state the tolerances, with the newest record's largest difference filled in by the build?
- [WV-9](20_verification.md#wv-9): May the paragraph on the automated tests name the parts of 0.17 and drop the converter that no longer exists?
- [WV-10](20_verification.md#wv-10): The section "The next release" still speaks of 0.16. May it go, or be worded without a version?
- [WV-11](20_verification.md#wv-11): May the two checkpoint rows say what 0.17 does (every system can be continued; what counts is what is computed)?
- [WV-12](20_verification.md#wv-12): The site gives 0.14, 0.16 and "the current version" for the last full test on an AMD card. May one sentence from the records (0.16, all 410) replace them all?
- [WV-13](20_verification.md#wv-13): Seven graphics-card tests still allow small differences while the overview says that all require equality. May the overview say so, or shall the seven tests be made strict?
- [WV-14](20_verification.md#wv-14): May the overview list all four comparisons with other codes, and say that the star at rest has been run?
- [WV-15](20_verification.md#wv-15): May the texts that promise work for 0.15 and 0.16 say what is planned now, or no version at all?
- [WV-16](20_verification.md#wv-16): May the text on the Gauss–Bonnet scalar stop naming the grid as the cause, and may the texts on the gauge wave and on the moving boson star mention the causes that the review of 25 December calculated?
- [WV-24](20_verification.md#wv-24): May the page on the magnetised merger tell the result of the finer runs at its beginning, and warn of the magnetic energy for all versions?
- [WV-26](20_verification.md#wv-26): May the plans in the pages of the five reproductions be brought up to date, item by item as listed?
- [WV-27](20_verification.md#wv-27): May the page on computational equivalence and the description of the checkpoints page say that the number of threads does not matter?
- [WV-31](20_verification.md#wv-31): May the page of open problems be cut into three parts (before you use it; comparisons that failed; repaired since), get the missed limit of 0.17.0, and lose the two sentences that the head-on runs of 26 December have overtaken?
- [WV-32](20_verification.md#wv-32): Four check pages tell as open what is settled (head-on collision, ringing, second magnetised star, two boson stars). May they say what is known today, and may the finished comparison of the head-on collision with GR-Athena++ go to `main` and onto the page?
- [WV-33](20_verification.md#wv-33): May the overview say that not every passed comparison with a paper has its automated test yet, and may the cheap one (four kinds of neutron-star matter) be added?
- [WS-1](30_scalability_performance.md#ws-1): The factor "about 50 times faster" is from version 0.5 and two different computers. May it be measured again with 0.17 on the RTX 4090's own computer, and carry version, date and hardware?
- [WS-3](30_scalability_performance.md#ws-3): May the runs on several cards of 23 to 25 December enter Measured performance, and the sentences "None uses domain decomposition yet" and "once domain decomposition works" go?
- [WS-4](30_scalability_performance.md#ws-4): May the calculated tables for several cards be made again with the planner of 0.17.0 and with the measured speed of the H100 (2.9 times an RTX 4090 instead of 4.3)?
- [WS-5](30_scalability_performance.md#ws-5): May the Scalability page say that the cards' speeds are of December's versions 0.2 to 0.6, and may the 0.17 numbers of the RTX 4090 (9.3 ns) and the RX 9070 XT (13.6 ns) stand beside them?
- [WS-6](30_scalability_performance.md#ws-6): The page on graphics cards says that memory speed limits the code; the project's own study says that on consumer cards it is double-precision arithmetic. May the sentence be corrected?
- [WS-7](30_scalability_performance.md#ws-7): May the page on several cards be brought in line with the measurements of 25 December, and may the sentence that all times are from before 0.17 stand at its top?
- [WS-8](30_scalability_performance.md#ws-8): May the Scalability section get a small table of what 0.17 made faster and smaller, with the measured numbers of the changelog and the release records?
- [WP-4](40_other_pages.md#wp-4): The home page says that two of the eight "Apples with Apples" comparisons pass and six miss a mark; the data say three and five. May it be corrected?
- [WP-5](40_other_pages.md#wp-5): May Home, About, Features, Software and the Roadmap's 0.15 row say that one run on several cards works, with what was tested?
- [WP-6](40_other_pages.md#wp-6): May the home page name 0.17 for the RTX 4090 and 0.16 for the RX 9070 XT?
- [WP-7](40_other_pages.md#wp-7): May Features name the option that avoids the spurious magnetic field, and drop the planned runs that were made on 26 December?
- [WP-8](40_other_pages.md#wp-8): Two pages say that moving excision is meant for 0.16. May they say that no version is set for it, or which one is it?
- [WP-9](40_other_pages.md#wp-9): May About say "25 releases" without crates.io, and may Releases say where older versions can be had?
- [WT-1](50_site_as_software.md#wt-1): May the pinned commit of the check pages move to `v0.17.0`, and may the link checker test repository links against that commit?
- [WT-3](50_site_as_software.md#wt-3): May the files that are online but no longer in the repository be listed for you, and may the upload then delete what the repository no longer holds?
- [WT-4](50_site_as_software.md#wt-4): May one line of style make the names of keys in table headings readable?
- [WT-5](50_site_as_software.md#wt-5): May the lists of a chapter start closed on a phone, and may long words break there?
- [WR-1](55_how_the_site_is_made.md#wr-1): May the opening sentences be written by the build from the data, and may typed sentences about a verdict carry the check's ID, so that the build stops when a sentence is out of date?
- [WR-2](55_how_the_site_is_made.md#wr-2): May a script like `stale_states.py` become part of the build, so that plans for past versions stop it and the open statements are read once at each release?
- [WR-3](55_how_the_site_is_made.md#wr-3): May the test of the guide's examples be extended to pieces in their own table, warnings, keys in running text and commands?
- [WR-4](55_how_the_site_is_made.md#wr-4): May numbers of speed and memory be stored once, with their version, and be printed with it wherever they are quoted?
- [WR-5](55_how_the_site_is_made.md#wr-5): May each check get the four fields test, record, run files and version, area by area, with a build check that what they name exists?
- [WR-6](55_how_the_site_is_made.md#wr-6): May the rules of testing and judging be told once, on the overview page, with their exceptions counted, and be linked from the other pages?

## Low (30)

- [WD-4](10_docs.md#wd-4): May "four crates" become "three crates"?
- [WD-5](10_docs.md#wd-5): May the table of commands get a row for `roemer assist` and mention `check --full`?
- [WD-7](10_docs.md#wd-7): May the conventions say "grid of points" instead of "cell-centred", and that the fluid of refined grids lives in the cells between them?
- [WD-8](10_docs.md#wd-8): May the introduction link to the Design chapter instead of saying "the last ones"?
- [WD-16](10_docs.md#wd-16): May the GPU chapter say that `roemer check` prints the card's memory for every run?
- [WD-17](10_docs.md#wd-17): May "2l_max + 1" become "2l_max + 2" in the Null-infinity chapter?
- [WD-18](10_docs.md#wd-18): The GPU chapter has a sentence that does not parse ("Run files have it for stars on refinement trees (below) and refuses the key for other runs"). May it be rewritten as proposed?
- [WD-22](10_docs.md#wd-22): May the "Not yet" list of the Cosmology chapter lose the suppression at A_ζ = 10⁻², which has been compared?
- [WD-23](10_docs.md#wd-23): May "validated" in the chapters on Proca stars, the harmonic formulation and black holes become "compared with", as W-20 asked?
- [WD-27](10_docs.md#wd-27): May four small slips in the guide be mended: what the Gauss–Bonnet kernels are, one Python package instead of several, an advice given twice, and a time without its version?
- [WV-17](20_verification.md#wv-17): The pages on neutron stars use two key names that 0.17 refuses, `a_outer` and `mhd = true`. May the names of 0.17 stand there?
- [WV-18](20_verification.md#wv-18): May the section on reviews mention the later ones?
- [WV-19](20_verification.md#wv-19): May a comparison that has not been run be shown as "not tested" instead of "in progress"?
- [WV-28](20_verification.md#wv-28): The binary's final mass is 0.9515 in the text and 0.9513 in the table above it. May the text say that 0.9515 is carried on to an infinitely fine grid?
- [WV-29](20_verification.md#wv-29): May the lists of papers be made from the rows, so that none is missing?
- [WV-30](20_verification.md#wv-30): May the first page give the same mass of the hole (1.4565) as the results page, and name the film's run as another one?
- [WV-34](20_verification.md#wv-34): May three small slips on verification pages be mended: an order of 3.48 beside the criterion "above 3.5", a heading and a count from 0.14 and 0.15, and the path of a script?
- [WS-9](30_scalability_performance.md#ws-9): May the factor 2.7 for RAM expansion be measured again with 0.17 and get a record?
- [WS-10](30_scalability_performance.md#ws-10): May the small slips of the scaling table and the card list be repaired as listed?
- [WP-10](40_other_pages.md#wp-10): May About name the card's speed in double precision, the one Roemer uses?
- [WP-11](40_other_pages.md#wp-11): May Get started warn how long the tests take, and lose its list of what was new in older releases?
- [WP-12](40_other_pages.md#wp-12): May "validated" be replaced on Software, Features, Comparison, Get started, the Roadmap and two verification pages too, as decided for W-20?
- [WP-13](40_other_pages.md#wp-13): May the comparison name the two parts that run on the processor only, and may its own speed be measured again with 0.17?
- [WP-14](40_other_pages.md#wp-14): May the third news item on the home page be another one than the repaired failure?
- [WP-15](40_other_pages.md#wp-15): May the terms allow automated access within robots.txt, or is the ban meant?
- [WP-16](40_other_pages.md#wp-16): May four small slips be mended: the missing source of Einstein's letter on the home page, the FUKA hole missing on Features, the 0.14 row of the Roadmap, and two unused blocks in the build?
- [WP-17](40_other_pages.md#wp-17): May these three statements be put right: the crate `roemer` on Get started, the DOI on Licence, and the film's script on the page about the outer boundary?
- [WT-2](50_site_as_software.md#wt-2): May links to working branches become links to commits?
- [WT-6](50_site_as_software.md#wt-6): Which of the five may be done: (1) a link to the text, (2) films that can be stopped, (3) heading levels, (4) distinct titles, (5) canonical address and link preview?
- [WR-7](55_how_the_site_is_made.md#wr-7): May the open faults become one list in the data, from which each page prints its part?

