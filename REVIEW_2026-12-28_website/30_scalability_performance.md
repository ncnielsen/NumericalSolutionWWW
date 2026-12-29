# Scalability and performance: findings

> **Rule zero, for every AI or person who works with this folder.** Nothing in it is approved. **Ask the Author before
> you change anything**, item by item, by ID. No answer means no. A yes counts only for the IDs that it names, and not for a
> similar place elsewhere. If the proposed change turns out to need more than is written here, stop and ask again.

Read: `scalability.html`, `scalability/gpus.html`, `multi-gpu.html`, `cluster.html`, `black-holes-0.004.html`, `measurements.html` with its
seven sub-pages, and the data behind them (`data/measurements.json`, `scaling_levels.json`, `black_holes_0004.json`; in the code `gpu/devices.json`, `scaling_matrix.json`,
`benchmarks/results/multi_gpu/`). There was no graphics card here: numbers of cards are compared with the project's own records, numbers of the processor were measured.

**The pattern behind most findings:** 0.17 made the processor faster (its vacuum equations 3.6 times on one core, by the project's record; whole steps 1.4 to 2.2 times, measured here with both releases) and the cards up to 1.45 times
as fast, and cut their memory by a third. The performance pages still stand on measurements of versions 0.2 to 0.15, and most do not say so where the number stands.

### Checked and right

- **The 125 runs of Measured performance**: every source file exists in v0.17.0, and all 111 recorded wall times stand in their sources. The page also shows 30 runs from the release
  records (155 in all, as it says).
- **Black holes at 0.004 M**: the whole runs added up from the phases (3 h 50, 3 h 49, 3 h 41, 23 h 57, 15 h 57, 8 h 06), the prices ($35, $320, $1,400 …), the minutes per M, the points
  across the horizons and "about 40 times less" follow from the recorded steps.
- **Several cards**: the numbers of the runs on one to four A100 (`multi-gpu.html:532-536`) are those of the record, and "no value differs" is what the record says.
- **The table of cards**: 33 tested models, their speeds, dates and numbers of tests agree with `gpu/devices.json` and the stored logs.
- **"What scales how"**: 70 of the 73 tests behind the table exist in v0.17.0 under the name given ([WS-10](30_scalability_performance.md#ws-10) has the other three).
- **`roemer cluster`**: every command of the page exists, with these options, and the scripts for the private network are there.

| ID | Severity | Finding | Evidence |
|---|---|---|---|
| [WS-2](#ws-2) | High | "Repeat it" on the page "Black holes at 0.004 M" does not work: the command breaks in the shell, the package does not exist, and 0.17.0 refuses the table for the run file | RUN |
| [WS-1](#ws-1) | Medium | "About 50 times faster" on a graphics card: measured on 12 December with version 0.5 on two different computers; the pages do not say so, and both sides have become faster since | CHECKED, RUN |
| [WS-3](#ws-3) | Medium | "Measured performance" says that no run used several cards and that this is "still to be measured"; three other pages report such runs | CHECKED |
| [WS-4](#ws-4) | Medium | The calculated hours for several cards take an H100 as 4.3 times an RTX 4090, from a comparison with release 0.12; the site's own measurements now say about 3 | RUN, CHECKED |
| [WS-5](#ws-5) | Medium | The speeds of the cards are those of versions 0.2 to 0.6, and the Scalability page quotes 13.3 ns without saying so; with 0.17 the RTX 4090 needs 9.3 ns | CHECKED |
| [WS-6](#ws-6) | Medium | "The code is mostly limited by memory speed": for 24 of the 33 cards it is the arithmetic in double precision, as the project's own study found | CHECKED |
| [WS-7](#ws-7) | Medium | The page on several cards contradicts itself and its neighbours: "emulated only", "not run on two computers yet" | CHECKED |
| [WS-8](#ws-8) | Medium | What 0.17 made faster and smaller is missing from the performance pages, which tell of 0.14 instead | CHECKED |
| [WS-9](#ws-9) | Low | RAM expansion "takes about 2.7 times as long": no record, date or version, and probably no longer true | CHECKED |
| [WS-10](#ws-10) | Low | Small slips in the big table and the list of cards | CHECKED |

## High

### <a id="ws-2"></a>WS-2. "Repeat it" on the page "Black holes at 0.004 M" does not work: the command breaks in the shell, the package does not exist, and 0.17.0 refuses the table for the run file

**High** · RUN: the command with a stand-in for `cargo` and with `cargo` itself; the three grids with `roemer check` of 0.16.1 and 0.17.0 (`evidence/scalability/grids_abc.txt`, `command.txt`) · effort 30 minutes · **NOT APPROVED**

- **Where:** `scalability/black-holes-0.004.html:275-305`
- **The site says:** `cargo run --release -p numerical-relativity-gpu \      # called roemer-gpu since 0.16.1` / `--example decomposition_speed -- \` … A table "In the run file" with `[grid.chains] from` = 4, 4, 8. "`roemer check` accepts these three."
- **Release 0.17.0 / the record:** (1) **The command.** A comment after the backslash ends the line, so `cargo` gets the first line only and the shell answers "--example: command not found". Without the comment `cargo` says "package(s) `numerical-relativity-gpu` not found in workspace"; the package is `roemer-gpu`. (2) **The table.** 0.17.0 refuses all three grids: "unknown key 'from' (allowed: first_level, points, common_points)". Who takes the hint and writes `first_level = 4, 4, 8` gets **another grid without a warning**, because levels count from 1 since 0.17: the right values are 5, 5 and 9 (table below). (3) **The memory** in the introduction ("1.6 to 3.6 GB in blocks (calculated); 4.4 to 9.7 GB the ordinary way (measured, older version)") is that of 0.13 to 0.15; 0.17.0 itself says 2.9 to 8.6 GB for grid A the ordinary way. (4) No sentence says that every time on the page is from before 0.17, as `multi-gpu.html:489` does for its own.
- **Why it matters:** The page invites the reader to repeat its measurements. With the released version nothing of it can be repeated as written, and one obvious repair computes a different problem.
- **Proposed change:** Command: `-p roemer-gpu`, no comment inside it. Table: `[grid.chains] first_level` = 5, 5, 9, with "(levels count from 1 since 0.17; in 0.16 the key was `from` = 4, 4, 8)". The memory of 0.17.0 from the table below, marked as calculated. At the top: "All times on this page are of versions 0.13 to 0.15."
- **Ask the Author:** "WS-2: May the section "Repeat it" of the page on black holes at 0.004 M get the commands and keys of 0.17 (`roemer-gpu`, `first_level = 5, 5, 9`), the memory that 0.17.0 calculates, and a line that the times are from before 0.17?"

What `roemer check` says of the page's three grids (the numbers of points are those of the page):

| Grid | Page: `from` | 0.17.0 with `from` | 0.17.0 with `first_level` = the same number | 0.17.0 with `first_level` = the number + 1 |
|---|---|---|---|---|
| A | 4 | refused | 2.870 M points (wrong grid) | 3.219 M points (right) |
| B | 4 | refused | 20.979 M points (wrong grid) | 23.743 M points (right) |
| C | 8 | refused | 144.818 M points (wrong grid) | 108.952 M points (right) |

Memory of the card, each box whole, at the start and after the boxes have merged at most (GB):

| Grid | 0.16.1 | 0.17.0 | 0.17.0 in blocks |
|---|---|---|---|
| A | 4.06 / 12.05 | 2.93 / 8.57 | 1.59 / 4.71 |
| B | 29.95 / 82.28 | 21.60 / 58.42 | 12.43 / 35.23 |
| C | 127.40 | 89.05 | 67.54 |

## Medium

### <a id="ws-1"></a>WS-1. "About 50 times faster" on a graphics card: measured on 12 December with version 0.5 on two different computers; the pages do not say so, and both sides have become faster since

**Medium** · CHECKED: the source and the changelog. RUN: both releases in turns, `evidence/scalability/processor_speed.txt` · effort 30 minutes with the card · **NOT APPROVED**

- **Where:** `data/scaling_levels.json:15, 35`, shown on `scalability.html:63, 67`; `data/measurements.json:332`, shown on `scalability/gpus.html:97`; the guide: `docs/guide/src/first-run.md:123`, `fluids.md:995`, `black-holes.md:180` (`docs/first-run.html:134`, `docs/fluids.html:929`, `docs/black-holes.html:192`)
- **The site says:** "Two black holes on four refinement levels of 65³ points: 28.8 s for one coarse time step on a laptop's processor." "The same time step of two black holes: 0.58 s on an RTX 4090, about 50 times faster." The guide: "about 40 times faster than eight processor threads", "40–50 times"
- **Release 0.17.0 / the record:** The source (`context_ai_assisted_development/08_documentation/roadmap_progress.md:781-782`) is of 12 December, version 0.5. The 28.8 s are of a laptop with 8 threads, the 0.58 s of another computer, whose own processor took 24.0 s with 16 threads: "40–50×" in the source. Both sides have changed since: on the RTX 4090 a binary's step became 1.36 times quicker in 0.14 and 1.16 times in 0.17; on the processor this very example is 1.44 times quicker with 0.17.0 than with 0.16.1 (19.3 instead of 27.7 s, measured here). So 50 may still be about right, or not: no record of the repository has both sides since. Neither page names version, date or threads.
- **Why it matters:** It is the only figure on the site for what a graphics card brings, and a reader will repeat it.
- **Proposed change:** Measure `cargo run --release -p roemer-gpu --example refined_speed -- 65 4 4 both` with 0.17.0 on the computer that holds the RTX 4090 (some minutes), and write both times with version, date, processor and number of threads; take the guide's three places from it. Until then add "(12 December 2026, version 0.5; the processor was that of a laptop with 8 threads)".
- **Earlier review:** W-10 asked that every speed carry hardware, size, version and date; it was not among the items accepted in D83. (An earlier state of this folder said that 0.17 had made the number wrong. The measurement above does not bear that out.)
- **Ask the Author:** "WS-1: The factor "about 50 times faster" is from version 0.5 and two different computers. May it be measured again with 0.17 on the RTX 4090's own computer, and carry version, date and hardware?"

### <a id="ws-3"></a>WS-3. "Measured performance" says that no run used several cards and that this is "still to be measured"; three other pages report such runs

**Medium** · CHECKED: `benchmarks/runs/several_cards/results/README.md`, `verification/cosmology-fine-grid/results/README.md`, `benchmarks/runs/black_holes_0004/results_two_computers/README.md`, `benchmarks/runs/covered_pair/results/README.md` · effort 2 hours · **NOT APPROVED**

- **Where:** `scalability/measurements.html:56`, `:87-91`; data `data/measurements.json`
- **The site says:** "None uses domain decomposition yet." "Still to be measured: The time to solution of one problem on several cards, not only the kernel speed. How much faster one run gets with more GPUs, once domain decomposition works."
- **Release 0.17.0 / the record:** Domain decomposition has worked since 0.15 (25 December), and both were measured from 23 to 25 December: `multi-gpu.html:528-536` (one to four A100: black holes, stars, boson and Proca stars, cosmology), `black-holes-0.004.html` (whole runs of grid A to D on one, two and four cards, and on two computers), `verification/scalar-induced-gw/index.html:80, 133` (the judged run on 512³ points: two hours on four A100). None of them is among the 155 runs; the newest run of the list is of 23 December. The line for cosmology still shows the run on 256³ points at A = 10⁻⁶, the easy case, not the one that decided the check.
- **Why it matters:** The page that claims to list every run leaves out the ones that show the site's third selling point, and denies that they exist.
- **Proposed change:** Add the runs of 23 to 25 December to `data/measurements.json`: cosmology on 512³ (6,628 s on four A100, 3,929 s of it evolution), the runs on one to four cards, those at 0.004 M, the two on two computers (3.68 h and 23.95 h). Replace the list "Still to be measured" by what is open: a run on several cards with 0.17, and stars on two computers.
- **Ask the Author:** "WS-3: May the runs on several cards of 23 to 25 December enter Measured performance, and the sentences "None uses domain decomposition yet" and "once domain decomposition works" go?"

### <a id="ws-4"></a>WS-4. The calculated hours for several cards take an H100 as 4.3 times an RTX 4090, from a comparison with release 0.12; the site's own measurements now say about 3

**Medium** · RUN: the page's hours come out of the stored file with the project's script, digit for digit; the planner of 0.17.0 was run on the same layouts (`evidence/scalability/planned_hours.txt`). CHECKED: the plan and `gpu/devices.json` · effort 1 hour · **NOT APPROVED**

- **Where:** `scalability/multi-gpu.html:457-489` (two tables of calculated run times)
- **The site says:** "All times are calculated by the part of Roemer that plans the cuts"; one H100 needs 0.9 h where one RTX 4090 needs 4.0 h (smaller run), and 6.9 h where two RTX 4090 need 15 to 19 h (larger run)
- **Release 0.17.0 / the record:** The factor is 22.5/5.2 = 4.33, "(assumed)" in the plan (`context_ai_assisted_development/08_documentation/plan_multi_gpu.md:65-68, 1014`): 22.5 ns per point and stage of an RTX 4090 with release 0.12, against 5.2 ns estimated from two runs on an H100. The page names one assumption about the H100 ("gain as much from blocks as the RTX 4090 does"), and in another place (`:369`) "about four times as fast as an RTX 4090 (c = 3.3 ns, assumed)", but not at the tables, and not where it comes from. The RTX 4090 has become much faster in such runs since: `black-holes-0.004.html:116-123` gives 14 to 17 ns, so the H100 is 2.8 to 3.2 times as fast, and the site's table of cards says the same (4.6 against 13.3 ns: 2.9 times). With 2.9 the H100 needs about 1.4 h, not 0.9, and 10 h, not 6.9. The tables are of planner 0.13.0 (`benchmarks/results/multi_gpu/planned_times.json`, field `version`); 0.17.0's own planner, run here, gives a quarter less: 3.1 h instead of 4.0 on one RTX 4090, 11.1 h instead of 15.1 on two (25 Gbit/s), but 18.4 instead of 19.5 on two with a 2.5 Gbit/s cable, where the network now sets the pace. A second card over that cable brings 1.20 times instead of 1.53, as the sentence at `:489` expects.
- **Why it matters:** The table is there to help a reader decide which cards to rent. The H100 comes out a third cheaper than the site's own measurements say.
- **Proposed change:** Calculate the tables again with 0.17.0 (eight minutes on a processor; the hours for the RTX 4090 are in the evidence file) and with the measured 4.6 ns for the H100, and say "H100: taken from the speed of one kernel, not measured for a run". Or cut the H100's rows until a run on it is measured.
- **Ask the Author:** "WS-4: May the calculated tables for several cards be made again with the planner of 0.17.0 and with the measured speed of the H100 (2.9 times an RTX 4090 instead of 4.3)?"

### <a id="ws-5"></a>WS-5. The speeds of the cards are those of versions 0.2 to 0.6, and the Scalability page quotes 13.3 ns without saying so; with 0.17 the RTX 4090 needs 9.3 ns

**Medium** · CHECKED: `gpu/devices.json`, `context_ai_assisted_development/08_documentation/rebuild_equations_card.md:60-95` · effort 30 minutes · **NOT APPROVED**

- **Where:** `scalability.html:270`; `scalability/gpus.html:95-142`; `gpu/devices.json` in the code
- **The site says:** "One evaluation of Einstein's equations takes, per grid point, from 3.4 ns on the NVIDIA B200 to 104.6 ns on the NVIDIA RTX A2000; 13.3 ns on the NVIDIA GeForce RTX 4090, the card that runs every release's tests."
- **Release 0.17.0 / the record:** All 33 speeds were measured from 11 to 13 December with versions 0.2 to 0.6. The card's page gives the date in each fold-out line, the Scalability page gives neither date nor version, and "the card that runs every release's tests" suggests that the number is current. For 0.17's kernel the project measured on 27 December, on the same RTX 4090: 9.33 ns (129³ points) and 9.29 ns (193³), before 12.95 and 12.93; on the RX 9070 XT 13.55 and 13.58 ns, before 21.20 and 21.12.
- **Why it matters:** The list ranks cards for people who choose one. Two of the 33 have new numbers, in opposite proportion (1.4 and 1.6 times), so the order may change: with 0.17 the RX 9070 XT is as fast as the RTX 4090 was.
- **Proposed change:** `scalability.html`: "(December 2026, versions 0.2 to 0.6; since 0.17 an RTX 4090 needs 9.3 ns and an RX 9070 XT 13.6)". On the card's page a column "with 0.17" that is filled where measured. Later, when cards are rented anyway, measure the five or six most used ones again.
- **Ask the Author:** "WS-5: May the Scalability page say that the cards' speeds are of December's versions 0.2 to 0.6, and may the 0.17 numbers of the RTX 4090 (9.3 ns) and the RX 9070 XT (13.6 ns) stand beside them?"

### <a id="ws-6"></a>WS-6. "The code is mostly limited by memory speed": for 24 of the 33 cards it is the arithmetic in double precision, as the project's own study found

**Medium** · CHECKED: `context_ai_assisted_development/08_documentation/rebuild_equations_card.md:31`, `benchmarks/results/gpu_devices/runpod_survey_20261212.md:56` · effort 5 minutes · **NOT APPROVED**

- **Where:** `build/build.py:295`, shown under the table on `scalability/gpus.html:142`
- **The site says:** "The code is mostly limited by memory speed, so double-precision throughput alone does not rank the cards."
- **Release 0.17.0 / the record:** The study behind 0.17's kernels says of the RTX 4090: "Today's kernel of a stage does 9,632 operations in double precision at a point … which makes about 15 ns; measured are 13.7 ns … So this number, and not memory or spilling, sets the speed there" (`rebuild_equations_card.md:31`). It is why 0.17, which cut these operations to about 5,740, is faster at all. The survey of December says of the B300, "4.7 times slower than the B200": "far less double-precision throughput, which the Z4c kernel needs". Only the nine cards with full double precision (B200, H200, two H100, two A100, V100, MI300X, MI350X) can be limited by memory. Among fourteen consumer and workstation cards the published double-precision rate ranks the site's own speeds almost perfectly (correlation 0.99 on logarithmic scales; the rates were entered by the reviewer from the makers' data sheets and need a second look).
- **Why it matters:** It is advice for buying a card, and it points the wrong way for the cards that most readers can afford.
- **Proposed change:** "On consumer and workstation cards the speed follows the card's throughput in double precision; on data-centre cards with full double precision the memory's speed matters more."
- **Ask the Author:** "WS-6: The page on graphics cards says that memory speed limits the code; the project's own study says that on consumer cards it is double-precision arithmetic. May the sentence be corrected?"

### <a id="ws-7"></a>WS-7. The page on several cards contradicts itself and its neighbours: "emulated only", "not run on two computers yet"

**Medium** · CHECKED: the records of 23 to 25 December · effort 30 minutes · **NOT APPROVED**

- **Where:** `scalability/multi-gpu.html:37`, `:285`, `:457`, `:486`, `:489`, `:539`
- **The site says:** `:285` "Boson stars, Proca stars and light … In 0.15, emulated only". `:486` "These pieces have not been run on two computers yet." `:457` "On two computers other runs are measured, not this one." `:37` "Since 0.15 for black holes on two computers." `:489` "All times on this page are of versions before 0.17 … It is not measured anew yet."
- **Release 0.17.0 / the record:** `:528` of the same page: "Black holes, neutron stars with magnetic fields and neutrinos, boson and Proca stars and cosmology ran on one to four cards. No value differs"; only light is left (`:539`). The two computers ran the pieces of grid A and B on 25 December, within 2 % and 1 % of the calculation (`black-holes-0.004.html:251-255`; `results_two_computers/README.md`). The introduction can be read as if several cards in one computer did not work since 0.15. The one sentence that dates all the times stands below the last table.
- **Proposed change:** `:285`: "On several cards since 0.15 (light: emulated only)". `:486` and `:457`: "Run on two computers on 25 December: 3.7 h and 23.9 h, calculated 3.8 and 23.1", with the link. `:37`: "Since 0.15: on several cards of one computer for everything but light, on two computers for black holes." Move the sentence of `:489` to the top.
- **Ask the Author:** "WS-7: May the page on several cards be brought in line with the measurements of 25 December, and may the sentence that all times are from before 0.17 stand at its top?"

### <a id="ws-8"></a>WS-8. What 0.17 made faster and smaller is missing from the performance pages, which tell of 0.14 instead

**Medium** · CHECKED: `CHANGELOG.md:96-160`; `benchmarks/release_records/0.16.1.json`, `0.17.0.json` · effort 1 hour · **NOT APPROVED**

- **Where:** `scalability/gpus.html:57-69`; `scalability.html`; `scalability/measurements.html`
- **The site says:** "No idle threads in the bands … (since 0.14) … fell from 8.74 s to 6.42 s, 1.36 times quicker … The processor was busy with other work during the measurement … Not measured on an AMD card." Of 0.17 only "289³ points take 17.3 GB"
- **Release 0.17.0 / the record:** Release 0.17.0 records, with nothing else on the cards: a vacuum step 1.16 to 1.28 times as fast on the RTX 4090 and 1.31 to 1.45 times on the RX 9070 XT; 17.3 instead of 25.8 GB at 289³ points and 56.6 instead of 78.5 GB for a binary with 62 million points; a star's step 13 and 15 % less; the processor's Z4c 3.6 times as fast on one core. That last figure is the right-hand side alone: whole steps are 1.4 times (two holes on four levels) to 2.2 times (one box) as fast, a small star's run 1.3 times, measured here with both releases (`evidence/scalability/processor_speed.txt`). The release's integration test shows it on whole runs: the binary r1 took 3,787 s instead of 4,990 s with 0.16.1, the star 217 instead of 348 s. That binary is the same run in every record since 0.13.0, on the same card: 5,287, 5,661, 5,552, 6,770, 4,990 and 3,787 s. No page sets these side by side, and the records do not say what else the computer was doing, so a single value is worth little.
- **Why it matters:** It is the largest gain in speed and memory since the first releases. A reader who comes for performance finds it only in the changelog.
- **Proposed change:** A short table "What 0.17 changed" on `gpus.html` or on the Scalability page (five rows: processor, two cards, memory, star, the binary of the release test, each with before, after, hardware and record; for the processor a whole step beside the right-hand side, since a reader's run gains what the step gains), under it the times of the release test's binary from 0.13.0 on, with the load of the computer in future records, and the paragraph on 0.14 cut to one line.
- **Ask the Author:** "WS-8: May the Scalability section get a small table of what 0.17 made faster and smaller, with the measured numbers of the changelog and the release records?"

## Low

### <a id="ws-9"></a>WS-9. RAM expansion "takes about 2.7 times as long": no record, date or version, and probably no longer true

**Low** · CHECKED: searched the repository for the measurement · effort 30 minutes with the card · **NOT APPROVED**

- **Where:** `data/scaling_levels.json:50` (`scalability.html:71`), `scalability/gpus.html:69`, `data/measurements.json:348`; `docs/guide/src/gpu.md:51`
- **The site says:** "A time step takes about 2.7 times as long as it would if the grid fitted on the card (RTX 4090, PCIe Gen 3)."
- **Release 0.17.0 / the record:** The only source is the guide's own sentence ("measured at n = 201"); no log, record or commit is named anywhere in the repository. Since 0.17 the computing on the card is faster and the copying is not, so the factor should now be larger. The "38 million points" beside it cannot be had from a run file ([WD-15](10_docs.md#wd-15)).
- **Proposed change:** Measure once with 0.17 (minutes on the RTX 4090) and store the log, or say "measured in December 2026 before 0.17".
- **Ask the Author:** "WS-9: May the factor 2.7 for RAM expansion be measured again with 0.17 and get a record?"

### <a id="ws-10"></a>WS-10. Small slips in the big table and the list of cards

**Low** · CHECKED: names against the source of v0.17.0, the rest against the records · effort 1 hour · **NOT APPROVED**

- **Where:** `scalability.html` ("What scales how"), `:247`; `context_ai_assisted_development/08_documentation/scaling_matrix.json` in the code; `scalability/gpus.html` (fold-out lines); `data/measurements.json` (`gpus`)
- **The site says:** See the list
- **Release 0.17.0 / the record:** See the list
- **Proposed change:** As in the list.
- **Ask the Author:** "WS-10: May the small slips of the scaling table and the card list be repaired as listed?"

- Harmonic and scalar Gauss–Bonnet runs, column "Two computers": "Same results; how much time a network costs is measured." stands under **Planned**, but reads like a result. Better: "Planned: check that the results are the same, and measure what the network costs."
- `:247`, initial data with the XCTS solver: "From 0.14 on … also gives the same bits". Since 0.15 all sums are added in one fixed order (`CHANGELOG.md:485`); say "since 0.15" or nothing.
- Three tests named in `scaling_matrix.json` do not exist in v0.17.0: `checkpoint_resume_matches_straight_run` (now `stop_and_resume_equals_a_straight_run`, `solver/src/run/runner.rs:1913`), `gpu_equals_processor`, `regridding_matches_one_card` (now `regridding_matches_one_card_whole_matrix`, `gpu/src/multi/tests.rs:513`). A build check could compare the names with the source.
- RTX 4090, "GPU tests, time: not recorded": the record of 0.17.0 has it, 22,702 s for 303 tests. Memory "not recorded" for the RX 9070 XT (16 GB, used on `black-holes-0.004.html`), MI300X (192 GB) and MI350X (288 GB).
- A100 80 GB SXM: "13 tests, 12 Dec". The release test of 0.15.0 ran on four of them on 25 December.

