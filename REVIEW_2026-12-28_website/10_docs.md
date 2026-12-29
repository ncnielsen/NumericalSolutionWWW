# The guide (docs/): findings

> **Rule zero, for every AI or person who works with this folder.** Nothing in it is approved. **Ask the Author before
> you change anything**, item by item, by ID. No answer means no. A yes counts only for the IDs that it names, and not for a
> similar place elsewhere. If the proposed change turns out to need more than is written here, stop and ask again.

The 30 pages of `docs/` are the guide of the released version, word for word: built from `docs/guide/src` of `v0.17.0` with mdbook 0.5.2
they are the same files. So a finding here names the source, `docs/guide/src/X.md:line` in the code repository, and the page `docs/X.html` on the site.
A change is made in the source; the site gets it when the guide is built again.

**Checked and right** (so that nobody need do it again):

| What | How | Result |
|---|---|---|
| 14 complete run files of the guide | `roemer check` of 0.17.0 | 12 accepted; the 2 of the Extensions chapter need an extension and are refused with the right words |
| The first run of the guide | run on 4 threads | every printed digit is the guide's |
| 575 keys in 57 blocks of run files | script, against the key reference | all exist, each in the right table; one table has the wrong form ([WD-11](10_docs.md#wd-11)) |
| 80 defaults named in comments | script, against the key reference | all right but those of [WD-9](10_docs.md#wd-9) |
| 23 Rust examples | compiled as a user's crate with the published crates | all compile, 18 of them with `roemer-core` alone |
| 2 Python examples | run with the published package | both run |
| Commands and options of the Benchmarks chapter | shortened runs | all accepted |
| 63 paths into the repository, test names, names of functions | script, against `v0.17.0` | all exist but `fluid_budget_pending` ([WD-13](10_docs.md#wd-13)) |
| Memory of a universe of 512³ points: 195 GB on the processor, 121 GB on one card, 31.1, 21.2, 15.8 GB on each of 4, 6, 8 | `roemer check --gpus` | right |
| Memory of the frontier run with RAM expansion | `roemer check` | every number of the quoted output is the same |
| "Seven of the 37" quantities of the integration test are a paper's | `benchmarks/regression/reference.toml` | right |
| Results told in the text: robust stability (1.6·10⁻⁶ and 2.7·10⁻⁸), Gowdy against the paper (2.0 to 2.6 and 1.3 to 1.4 times its errors), the leakage at three spacings (13 to 20, 59 to 64, 79 to 87 %), the merger (7.92 ms, 1309 Hz; 8.01, 8.08, 7.92 ms) | against the result files under `verification/` | right |

| ID | Severity | Finding | Evidence |
|---|---|---|---|
| [WD-1](#wd-1) | High | `machine = "ours.toml"` is refused; the key is `machine_file` | RUN |
| [WD-10](#wd-10) | High | `roemer cce` does not find a worldtube whose observer has a `name`, and two worldtubes must have names | RUN |
| [WD-11](#wd-11) | High | The star of `kind = "xcts"` is written `[initial_data.star]`, which the program refuses | RUN |
| [WD-12](#wd-12) | High | The run file of the LORENE chapter sets `rho_atm = 1e-11`, with which the same chapter says the binary fails | RUN |
| [WD-24](#wd-24) | High | The guide's first run loses 13 % of its central density, and the guide names the wrong cause: it is the small box, not the coarse grid | RUN |
| [WD-2](#wd-2) | Medium | Several `fields` observers: the file names in the guide are those of the old format | RUN |
| [WD-3](#wd-3) | Medium | "unless their entry declares GPU support": there is no such declaration any more | CHECKED |
| [WD-6](#wd-6) | Medium | The FUKA example draws the program's own warning about its horizon box | RUN |
| [WD-9](#wd-9) | Medium | The guide names defaults for keys that have none since 0.17 (`rho_atm`, `eta`) | RUN |
| [WD-13](#wd-13) | Medium | The attribute `fluid_budget_pending` does not exist any more | CHECKED |
| [WD-14](#wd-14) | Medium | "With several threads, parallel sums can differ in the last digit from run to run anyway": they do not, and the site's main promise says so | RUN |
| [WD-15](#wd-15) | Medium | Memory figures of the GPU chapter are from before 0.17, and two of them never fitted together | RUN |
| [WD-20](#wd-20) | Medium | Two chapters disagree on whether the edge `outer_boundary = "gradient"` has run in a binary, and neither says that the test failed | CHECKED |
| [WD-21](#wd-21) | Medium | The magnetised star of 1.755 solar masses: the guide says the cause is "likely, not shown", the verification data say "The cause is shown" | CHECKED |
| [WD-25](#wd-25) | Medium | `keep_last` for a universe: the guide offers it, `roemer check` accepts it, the run says "roemer run --from continues it", and `--from` then refuses | RUN |
| [WD-26](#wd-26) | Medium | Two Proca stars with `[grid.chains]`: the key page says that each box follows its star, `roemer check` accepts it, and the boxes stay where they are | RUN |
| [WD-4](#wd-4) | Low | "The software is four crates": the table has three, and so has crates.io | CHECKED |
| [WD-5](#wd-5) | Low | The table of commands leaves out `roemer assist`, `check --full` and two options of `run` | CHECKED |
| [WD-7](#wd-7) | Low | "Cell-centred" grid: the coordinates given are vertex-centred | READ |
| [WD-8](#wd-8) | Low | The introduction describes an order of chapters that the guide does not have | READ |
| [WD-16](#wd-16) | Low | "For stars … it also prints the card's memory": since 0.17 `roemer check` prints it for every run | RUN |
| [WD-17](#wd-17) | Low | Null infinity: "2l_max + 1 points" a ring; the default is 2 l_max + 2 | CHECKED |
| [WD-18](#wd-18) | Low | A sentence of the GPU chapter that does not parse | READ |
| [WD-22](#wd-22) | Low | Cosmology: "Not yet" lists as open what the same page reports as passed | READ |
| [WD-23](#wd-23) | Low | "Validated" is still used in three chapters, though the Author accepted W-20 | CHECKED |
| [WD-27](#wd-27) | Low | Four small slips in the guide | CHECKED |

## High

### <a id="wd-1"></a>WD-1. `machine = "ours.toml"` is refused; the key is `machine_file`

**High** · RUN: `roemer check` of 0.17.0 on a file with this line · effort 1 minute · **NOT APPROVED**

- **Where:** `docs/guide/src/gpu.md:246-247`, `docs/gpu.html` ("Planning for cards you don't have")
- **The site says:** "`roemer check --measure ours.toml` writes the numbers of this computer's cards to a file, which `machine = "ours.toml"` under `[device]` reads instead."
- **Release 0.17.0 / the record:** The program refuses it: `[device] machine must be a table (got "ours.toml")`. The key that takes a file is `machine_file`, as `run-files.md:96` and `run-file-keys.md:337` say.
- **Why it matters:** It is the only way a reader without the cards can plan a run, and the sentence is the only description of it in the chapter.
- **Proposed change:** Write `machine_file = "ours.toml"`.
- **Ask the Author:** "WD-1: May the GPU chapter say `machine_file = "ours.toml"` instead of `machine = "ours.toml"`?"

### <a id="wd-10"></a>WD-10. `roemer cce` does not find a worldtube whose observer has a `name`, and two worldtubes must have names

**High** · RUN: two short runs of 0.17.0 (one named worldtube, two named worldtubes), then `roemer cce` without options, with `--radius` and with `--series` · effort guide 10 minutes; program about 1 hour with a test · **NOT APPROVED**

- **Where:** `docs/guide/src/null-infinity.md:42-43` (advice to record two radii), `:54` (`--series`), `:62` (`--out`), `docs/null-infinity.html`; the cause is in the program: `solver/src/cce/cli.rs:228-235`
- **The site says:** "record two radii (two observers), 30 and 50 M"; `--series`: "`cce_worldtube`, or `cce_worldtube_N` when the run has several observers (N = the observer's place in the run file). Without it the file's single worldtube series is taken; of several, the one recorded at `--radius`; otherwise the command lists them with their radii"
- **Release 0.17.0 / the record:** Since 0.17 two observers of one kind are refused without names, and the series carries the name. `roemer cce` still looks only for `cce_worldtube` and `cce_worldtube_<digits>`. So with one worldtube named `tube`, or two named `inner` and `outer`, it stops: "no worldtube series in the file (a run with a [[observe]] kind = 'cce_worldtube' writes one)", also with `--radius 10`. Only `--series outer` works, and writes `RUN_outer.h5`, not `RUN_cce_N.h5`.
- **Why it matters:** A reader who follows the chapter's own advice (two radii) gets an error that says the file has no worldtube. The project's own run files escape because they name their observers `cce_worldtube_6` and `cce_worldtube_7`.
- **Proposed change:** In the program: recognise a worldtube by its attribute `<series>.radius` (or its columns), not by its name; then `--radius` and the listing work again. In the guide: "the observer's `name`" instead of `cce_worldtube_N` at `:54` and `:62`. Until the program is repaired, the guide should say that `--series NAME` is needed for a named worldtube.
- **Ask the Author:** "WD-10: `roemer cce` cannot find a worldtube with a `name`, and 0.17 demands names for two worldtubes. Shall the program be repaired (find worldtubes by their radius attribute), the guide be changed, or both?"

### <a id="wd-11"></a>WD-11. The star of `kind = "xcts"` is written `[initial_data.star]`, which the program refuses

**High** · RUN: `roemer check` of 0.17.0 on the page's lines, completed with a grid, with one and with two brackets · effort 1 minute · **NOT APPROVED**

- **Where:** `docs/guide/src/initial-data.md:103`, `docs/initial-data.html` ("Instead of black holes, a star")
- **The site says:** `[initial_data.star]      # a TOV star at the centre, the matter source …`
- **Release 0.17.0 / the record:** "[initial_data] star must be a list of tables ([[…]])". With `[[initial_data.star]]` the same file passes `roemer check`.
- **Why it matters:** It is the only example of a star from this solver. All other tables in the guide's 57 blocks have the right form.
- **Proposed change:** Write `[[initial_data.star]]`.
- **Ask the Author:** "WD-11: May the XCTS example say `[[initial_data.star]]`?"

### <a id="wd-12"></a>WD-12. The run file of the LORENE chapter sets `rho_atm = 1e-11`, with which the same chapter says the binary fails

**High** · RUN: `evidence/docs/pair_e11.toml` and `pair_e10.toml` with 0.17.0 (LORENE's own data were not at hand, so the page's file itself was not run) · effort 5 minutes · **NOT APPROVED**

- **Where:** `docs/guide/src/lorene.md:132` against `lorene.md:284-287` and `fluids.md:269-270, 358`; `docs/lorene.html`
- **The site says:** In the run file: `rho_atm = 1e-11        # the atmosphere's density`, `t_end = 200.0`. At the end of the chapter: "With the default treatment use `rho_atm = 1e-10` or more …: with `rho_atm = 1e-11` a surface cell at D ≈ 10⁻⁵ failed after t = 1.5." The Fluids chapter: "10⁻¹¹, MC–HLLE: stops at t = 2.25".
- **Release 0.17.0 / the record:** The file has the default scheme (MC–HLLE) and no `reset_below` or `cold_below`, the very case that the guide says stops. Tried with two moving stars of the same polytrope (K = 123.6, Γ = 2, spacing 0.75, 73³ points, `kind = "stars"`): with `1e-11` the run stops at t = 2.81 with "con2prim did not converge" at D = 1.04·10⁻⁵; with `1e-10` it runs to its end at t = 6.
- **Why it matters:** A reader builds LORENE, exports a million points, starts the example and loses it after three time units of 200.
- **Proposed change:** `rho_atm = 1e-10`, or keep `1e-11` and add `reset_below = 1e-6` and `cold_below = 1e-4`, as the benchmark's run files do. The FUKA examples (`fuka.md:180`, `run-files.md:459`) have the same line. With two moving SLy stars (their matter; spacing 0.6) both values ran to the end of a test at t = 6, so there the line is no fault.
- **Ask the Author:** "WD-12: Shall the LORENE example use `rho_atm = 1e-10`, or keep `1e-11` with `reset_below = 1e-6` and `cold_below = 1e-4`?"

### <a id="wd-24"></a>WD-24. The guide's first run loses 13 % of its central density, and the guide names the wrong cause: it is the small box, not the coarse grid

**High** · RUN: the three runs with 0.17.0, run files and numbers in `evidence/docs/first_run_boxes.txt` · effort 15 minutes · **NOT APPROVED**

- **Where:** `docs/guide/src/first-run.md:107-112`, `docs/first-run.html` ("4. The results"); the same run file on `get-started.html:69-94`
- **The site says:** "The central density … drifts down by 13% over this run, and it's worth knowing why: at a spacing of 0.5 the star's radius spans only 16 grid points, and the truncation error is large. Halve the spacing (`spacing = 0.25`, `points = 81` …) to see how much of the drift is numerical."
- **Release 0.17.0 / the record:** Tried. Halving the spacing, as the guide proposes, leaves 11.0 % of the 13.5 %; making the box twice as wide at the same spacing leaves 0.7 % at the end and 1.5 % at most (table below). The box ends at ±10, 1.2 star radii from the centre, and the drift begins at t ≈ 15 in both boxes of that size. The project measured the same on 23 December, for this star at this spacing: with a half-width of 12 and of 24 the central density agrees to 0.013 % until t = 16 and is 5.2 % apart by t = 21.5; "the star's centre was reached" at 1.4 half-widths, here t = 14 (`context_ai_assisted_development/08_documentation/plan_outer_boundaries.md:338, 349`; also row `stars-2`).
- **Why it matters:** It is the first lesson that the guide teaches, and the reader who follows it computes 16 times as long (eight times the points, twice the steps) and finds four fifths of the drift still there.
- **Proposed change:** Give the example `points = 81` at `spacing = 0.5` (box ±20): the density then stays within 1.6 % to t = 50, and the run takes eight times as long as now. Or keep the quick run and say: "it drifts down by 13 % because the box ends close to the star: with `points = 81`, a box twice as wide, it stays within 1.6 %."
- **Ask the Author:** "WD-24: May the guide's first run get a wider box, or at least name the near boundary as the cause of the 13 % and not the grid spacing?"

Change of the central density since t = 0:

| t | 10 | 15 | 20 | 25 | 30 | 40 | 50 |
|---|---|---|---|---|---|---|---|
| The guide's file: spacing 0.5, box ±10 (41³ points) | −0.25 % | −0.26 % | −3.51 % | −7.03 % | −9.77 % | −13.06 % | −13.52 % |
| As the guide recommends: spacing 0.25, box ±10 (81³) | −0.08 % | −0.11 % | −2.00 % | −5.01 % | −7.41 % | −10.25 % | −11.03 % |
| Wider box: spacing 0.5, box ±20 (81³) | −0.25 % | −0.28 % | −0.28 % | −0.26 % | −0.34 % | −1.45 % | −0.73 % |

## Medium

### <a id="wd-2"></a>WD-2. Several `fields` observers: the file names in the guide are those of the old format

**Medium** · RUN: a run with two `fields` observers, first without names (refused), then with · effort 10 minutes · **NOT APPROVED**

- **Where:** `docs/guide/src/outputs.md:150-152` and `:169`, `docs/outputs.html`; the same old form at `outputs.md:232` (`tracers_<k>`) and `null-infinity.md:54` and `:62` (`cce_worldtube_N`, see [WD-10](10_docs.md#wd-10))
- **The site says:** "several `fields` observers write `<name>_fields_1.xmf`, `<name>_fields_2.xmf`, …" and "the observer's series `fields` (or `fields_<k>` when a file has several)"
- **Release 0.17.0 / the record:** Two observers of one kind without a `name` are refused since 0.17, and the files carry the name: with `name = "whole"` the run wrote `<run>_whole.xmf`, `<run>_whole/000000.h5` and the series `whole` and `whole_blocks`.
- **Proposed change:** Say: "a second observer of the same kind needs a `name`; its files are then `<run>_<name>.xmf` and `<run>_<name>/`, its series `<name>` and `<name>_blocks`". In the same section `follow` should be `[grid.follow]`, as the table beside it is written `[grid.chains]`.
- **Ask the Author:** "WD-2: May the Outputs chapter describe the files of several `fields` observers by their `name`, as 0.17 writes them?"

### <a id="wd-3"></a>WD-3. "unless their entry declares GPU support": there is no such declaration any more

**Medium** · CHECKED: no such function in `solver/src/run/extension.rs`; the changelog of 0.17 lists it as gone · effort 5 minutes · **NOT APPROVED**

- **Where:** `docs/guide/src/run-files.md:525-526`, `docs/run-files.html` (paragraph "GPU.")
- **The site says:** "An extension's initial-data kinds run on the processor unless their entry declares GPU support."
- **Release 0.17.0 / the record:** `InitialDataEntry::gpu` was removed in 0.17. What decides is the matter: vacuum, built-in matter and every `PointMatter` run on a card, a `Matter` with functions of its own does not (`extensions.md:273` and `:476` say this rightly).
- **Proposed change:** "An extension's initial data run on the card when their matter is vacuum, built in or a `PointMatter` ([Extensions](extensions.md))."
- **Ask the Author:** "WD-3: May the sentence on extensions and the GPU in the run-file chapter be brought in line with the Extensions chapter?"

### <a id="wd-6"></a>WD-6. The FUKA example draws the program's own warning about its horizon box

**Medium** · RUN: `roemer check` of 0.17.0 on the file of the page · effort 15 minutes; a short run on a card if the level is changed · **NOT APPROVED**

- **Where:** `docs/guide/src/fuka.md:224`, `docs/fuka.html` (the run file of the hole of spin 0.84)
- **The site says:** `levels = 9   # finest spacing 0.024; its box reaches to 0.768`; and above it: "Read the horizon on a `level` whose box reaches at least 1.5 times as far as the horizon"
- **Release 0.17.0 / the record:** `roemer check` answers with a warning: the box is less than twice the radius of about 0.8 that a horizon of this mass reaches. The Black-holes chapter asks for twice (`black-holes.md`, "Give the horizon a box that reaches at least twice its radius"), the FUKA chapter for 1.5 times.
- **Why it matters:** A reader who follows the guide to the letter is warned by the program and cannot tell who is right.
- **Proposed change:** Either let the example's `horizon` observer read a coarser `level` (level 8, reach 1.536, meets both rules), or explain below the file why the warning can be ignored here. Use one rule in both chapters.
- **Ask the Author:** "WD-6: Should the FUKA example read the horizon on level 8, or should the chapter say why the warning can be ignored? And is the rule 1.5 or 2 times?"

### <a id="wd-9"></a>WD-9. The guide names defaults for keys that have none since 0.17 (`rho_atm`, `eta`)

**Medium** · RUN: `roemer check` of 0.17.0 on a star's file without the three keys · effort 15 minutes · **NOT APPROVED**

- **Where:** `docs/guide/src/fluids.md:285` ("the floor density (default 1e-10)"), `:372-373` and `:385` ("at the default floor", "with the default η = 2"), `:623` ("the default `rho_atm`"); `lorene.md:284` ("`rho_atm = 1e-10` or more (the default)"); `fuka.md:178` ("refuses the default 2 at this spacing"); `first-run.md:67` ("Any key you leave out keeps its default")
- **The site says:** `rho_atm` has the default 1e-10, `eta` the default 2.
- **Release 0.17.0 / the record:** Both keys, and `[evolution.damping] kappa1`, are required in format 4. A star without them is refused: "[gauge] eta is required … [evolution.damping] kappa1 is required … [fluid.atmosphere] rho_atm is required". `run-file-keys.md:290,319,435` say so rightly.
- **Why it matters:** A reader who trusts the comment leaves the line out and gets an error; and "at the default floor" no longer says which floor was used.
- **Proposed change:** Name the value instead of "the default": "at `rho_atm = 1e-10`", "with η = 2". In `fluids.md:285` write "the floor density (required)".
- **Ask the Author:** "WD-9: May the guide stop calling 1e-10 and η = 2 defaults, now that 0.17 requires both keys?"

### <a id="wd-13"></a>WD-13. The attribute `fluid_budget_pending` does not exist any more

**Medium** · CHECKED: searched the whole source; `CHANGELOG.md:1778` · effort 5 minutes · **NOT APPROVED**

- **Where:** `docs/guide/src/outputs.md:48-49`, `docs/guide/src/fluids.md:654-655`; `docs/outputs.html`, `docs/fluids.html`
- **The site says:** "While the run goes on, the attribute `fluid_budget_pending` holds the counters of the last checkpoint, for a resume."
- **Release 0.17.0 / the record:** The counters are in the checkpoint's section `fluid.budget`; the changelog says the attribute went. No source file of 0.17.0 writes it.
- **Proposed change:** "Checkpoints keep the counters (section `fluid.budget`), so a resumed run writes the rows of one run straight through."
- **Ask the Author:** "WD-13: May the two sentences about `fluid_budget_pending` name the checkpoint's section `fluid.budget` instead?"

### <a id="wd-14"></a>WD-14. "With several threads, parallel sums can differ in the last digit from run to run anyway": they do not, and the site's main promise says so

**Medium** · RUN: six runs, compared value by value · effort 1 minute · **NOT APPROVED**

- **Where:** `docs/guide/src/gpu.md:312-314`, `docs/gpu.html` ("Several runs in a row")
- **The site says:** "The results are computationally equivalent to running the files one after another with one processor thread (with several, parallel sums can differ in the last digit from run to run anyway)."
- **Release 0.17.0 / the record:** Initial data for moving punctures solved with 1, 3 and 4 threads, by finite differences and by the spectral solver: every value of the output is identical. The only parallel reduction left in the source takes a maximum; the changelog tells the change under 0.15.0 (`CHANGELOG.md:485`). The same chapter says twenty lines above that "the dot products are added up in one fixed order".
- **Why it matters:** "The same numbers to the last bit, whatever the machine" is the claim the project stands on. This sentence takes it back.
- **Proposed change:** Cut the bracket and "with one processor thread".
- **Ask the Author:** "WD-14: May the sentence that parallel sums can differ from run to run be cut? It has not been true since 0.15."

### <a id="wd-15"></a>WD-15. Memory figures of the GPU chapter are from before 0.17, and two of them never fitted together

**Medium** · RUN: `roemer check` of 0.17.0 on the examples; (a) counted from the source, not measured on a card · effort 1 to 2 hours with the script, 20 minutes by hand · **NOT APPROVED**

- **Where:** `docs/guide/src/gpu.md:25-26` ("up to about 38 million points (a 335³ grid) with the low-storage integrator"); `docs/guide/src/fluids.md:860-864` ("about 1.7 kB [a point] … 0.8 kB with the spacetime fixed … around 13 million points"); `docs/guide/src/neutrinos.md:180-181`; `docs/guide/src/magnetic-fields.md:221-224`; `docs/gpu.html`, `docs/fluids.html`, `docs/neutrinos.html`, `docs/magnetic-fields.html`; the 38 million also on `scalability.html:67` and in `data/measurements.json:344`
- **The site says:** 38 million points on 24 GB with the low-storage integrator; coupled stars 1.7 kB a point; the neutrinos' transport "18 values per cell … plus about 130 per cell of the largest box as work space during a step (on the GPU too)"
- **Release 0.17.0 / the record:** (a) The low-storage integrator holds 2 × 22 fields and one weight = 360 bytes a point (`gpu/src/lib.rs:882-884, 1020-1030`), so 24 GB hold about 64 million points (400³), not 38. The 38 million are not right for the classical integrator either: 17.3 GB for 289³, the chapter's own figure, gives about 32 million. (b) `roemer check` of the chapter's own example (129³ root, chains of 121³ on three levels, 12.78 million points) says 19.89 GB: 1.56 kB a point, and 0.86 kB with the spacetime fixed. (c) M1 on the card: the frontier file needs 12.16 GB with it and 7.78 GB without, 4.38 GB for 3.46 million points, 1.27 kB a point as the Fluids chapter says; 18 values a cell and 130 a cell of the largest box would be 1.6 GB. (d) The same example, which the chapter gives for a 24 GB card, needs up to 135.05 GB "when the stars' boxes merge" (an upper limit: the largest cube that the tree makes of two boxes); the project's own binary of 45 km goes from 24.79 to 39.69 GB. So the run starts on the card and may not get through the merger, which the chapter does not say. (e) `magnetic-fields.md:221-224`: the magnetic field takes "about 31 more doubles" a point "and 35 shared by all boxes". Since 0.17 the boxes share the Runge–Kutta states: 15 a point (23 in a box with a finer one inside) and 43 shared (`solver/src/run/residency.rs:94-133`); three boxes of 201³ take 6.73 GB more, not 8.3.
- **Why it matters:** These are the numbers by which a reader decides which card to buy or rent.
- **Proposed change:** Let `roemer check` be the source: give a small table "grid, run, memory" printed by a script at each release, with the version in its heading, and point the four chapters and the scalability page to it. For a binary give both numbers, at the start and once the boxes have merged.
- **Ask the Author:** "WD-15: May the memory figures (38 million points, 1.7 kB, 13 million points, the neutrinos' 18 + 130 and the magnetic field's 31 + 35 values) be replaced by what `roemer check` of 0.17 prints, in one table that all pages point to?"

### <a id="wd-20"></a>WD-20. Two chapters disagree on whether the edge `outer_boundary = "gradient"` has run in a binary, and neither says that the test failed

**Medium** · CHECKED: `results/binary.txt` and `results/card.txt` on that branch · effort 15 minutes · **NOT APPROVED**

- **Where:** `docs/guide/src/validation.md:223-226` against `docs/guide/src/magnetic-fields.md:194-195`; `docs/validation.html`, `docs/magnetic-fields.html`
- **The site says:** Known limitations: "`"gradient"` … has run on real cards only in a short test and not in a binary, so it is not the default." Magnetic fields: "On an RTX 4090, to t = 560 … `"gradient"` 1.4 × 10⁻¹⁶. In a neutron-star binary to t = 1600 the two edges give a largest field that differs by 0.5 %"
- **Release 0.17.0 / the record:** The second is right: six runs on an RTX 4090, two of them a binary to t = 1600 (branch `verify/gradient-edge-0.16`). The judge committed before the runs says FAIL for the binary: magnetic energy differs by 2.2·10⁻³ (10⁻⁴ allowed), largest field 4.6·10⁻³ (10⁻³), rest mass 9.3·10⁻⁶ (10⁻⁶), largest density 1.8·10⁻⁴ (10⁻⁴). Neither chapter says that criteria were set and missed.
- **Why it matters:** A reader with matter near the edge must choose between the default that makes a false field and this option. The reason why it is not the default is given twice, in two ways.
- **Proposed change:** Keep the text of the Magnetic-fields chapter, add "it missed four of its criteria, set before the runs, in the binary", and let the known limitation point to it.
- **Ask the Author:** "WD-20: May the known limitation about the magnetic outer boundary be brought in line with the Magnetic-fields chapter, and may both say that the binary's test with `"gradient"` missed its criteria?"

### <a id="wd-21"></a>WD-21. The magnetised star of 1.755 solar masses: the guide says the cause is "likely, not shown", the verification data say "The cause is shown"

**Medium** · CHECKED: `results/card.txt` on the branch `verify/gradient-edge-0.16` (runs `star_one_*`) · effort 15 minutes · **NOT APPROVED**

- **Where:** `docs/guide/src/magnetic-fields.md:189-191`, `docs/guide/src/validation.md` ("A second magnetised star"), and the site's `data/check_explanations.json:261` against `data/verification.json:976`
- **The site says:** Guide: "That this boundary is the cause is likely, not shown for this star." Check page: "Most likely this is the known fault of the outer boundary …; runs with it are to show whether that is so." Verification table: "The cause is shown: it is the known fault of the outer boundary".
- **Release 0.17.0 / the record:** The runs were made: the same star on one level at h = 0.25 keeps at most 1.4·10⁻¹⁶ of the magnetic energy outside with `"gradient"` and 0.59 with the default. So the table is right and the other three places are out of date.
- **Proposed change:** Say "shown" in all four places, with the two numbers.
- **Ask the Author:** "WD-21: May the guide and the check page say that the cause of the magnetised star's false field is shown, as the verification table does?"

### <a id="wd-25"></a>WD-25. `keep_last` for a universe: the guide offers it, `roemer check` accepts it, the run says "roemer run --from continues it", and `--from` then refuses

**Medium** · RUN: a small universe with 0.17.0, `evidence/docs/keep_last_cosmology.txt` · effort 10 minutes (guide) · **NOT APPROVED**

- **Where:** `docs/guide/src/run-files.md:716-722`, `run-file-keys.md:393` (`docs/run-files.html`, `docs/run-file-keys.html`)
- **The site says:** "A completed run removes its checkpoints, unless the run file says `[checkpoint] keep_last = true`: then it keeps one checkpoint … Continue it to a later time with a run file whose `t_end` is later"
- **Release 0.17.0 / the record:** With `system = "cosmology"` the kept checkpoint cannot be used: "roemer run --from: branching is not available for cosmological runs; start a new run from the run file" (`solver/src/spacetime/cosmology/run.rs:602`). `cosmology.md:214` (under "Not yet") and `features.html:70` ("not for cosmology runs") know it; the two places where the key is explained do not, and the run's own last line promises the opposite.
- **Why it matters:** A run on 512³ points takes hours on four rented cards. Who sets the key in order to go on later finds out afterwards that it was in vain.
- **Proposed change:** Guide: "(not for `system = \"cosmology\"`: such a run cannot be branched yet)" in both places. Code, a separate question: let `roemer check` refuse the key for cosmology, or leave out the words "roemer run --from continues it".
- **Ask the Author:** "WD-25: May the guide say at `keep_last` that a universe cannot be continued? And should `roemer check` refuse the key there (a change of the code)?"

### <a id="wd-26"></a>WD-26. Two Proca stars with `[grid.chains]`: the key page says that each box follows its star, `roemer check` accepts it, and the boxes stay where they are

**Medium** · RUN: `roemer check` and a run of two moving Proca stars with 0.17.0, `evidence/docs/proca_chains.txt` · effort 10 minutes in the guide; an hour with the message and a test · **NOT APPROVED**

- **Where:** `docs/guide/src/run-file-keys.md:46`, `docs/run-file-keys.html` ("One box per body on the finer levels, each following it"); `proca-stars.md:119-120` ("boxes that follow the stars … are not done yet")
- **The site says:** The page of keys: the boxes follow. The chapter on Proca stars, under "Open items": they do not
- **Release 0.17.0 / the record:** The chapter is right. `roemer check` lays out "one box of 25³ per puncture" for two Proca stars and warns of nothing. In a run to t = 30 the stars moved by 6.5 and their boxes not at all: only data with a tracking density are followed, and only the complex scalar field has one (`solver/src/run/registry/boson_star.rs:57`, `solver/src/run/systems/vacuum_tree.rs:341-346`). The observer `track` accepts the run too and writes nothing but the times.
- **Why it matters:** A star that moves leaves its fine box without a message. The same happened to the boson stars on 21 December 2026, as the comment at the head of `solver/src/run/systems/star_tracking.rs` tells.
- **Proposed change:** In the guide: one line under `[grid.chains]` in the Proca chapter. Better, in the program: `roemer check` refuses `[grid.chains]`, `[grid.follow]` and `track` for data whose bodies it cannot follow, or says so.
- **Ask the Author:** "WD-26: May the guide say in the Proca chapter that `[grid.chains]` leaves the boxes in place, and shall `roemer check` say it too (a change of the program)?"

## Low

### <a id="wd-4"></a>WD-4. "The software is four crates": the table has three, and so has crates.io

**Low** · CHECKED: table, `Cargo.toml`, crates.io · effort 1 minute · **NOT APPROVED**

- **Where:** `docs/guide/src/library.md:37`, `docs/library.html:72`
- **The site says:** "The software is four crates. Most programs need only the core, or `roemer`", followed by a table of three
- **Release 0.17.0 / the record:** Three published crates: `roemer`, `roemer-core`, `roemer-gpu`. (The workspace has two more members, `python` and `research/moving-excision`, which are not published.)
- **Proposed change:** "The software is three crates."
- **Ask the Author:** "WD-4: May "four crates" become "three crates"?"

### <a id="wd-5"></a>WD-5. The table of commands leaves out `roemer assist`, `check --full` and two options of `run`

**Low** · CHECKED against `roemer --help` · effort 10 minutes · **NOT APPROVED**

- **Where:** `docs/guide/src/library.md:45-58`, `docs/library.html`
- **The site says:** "The program's commands": a table of 11 rows
- **Release 0.17.0 / the record:** `roemer --help` of 0.17.0 also has `roemer assist` (the other computer of a run on several computers), `check --full`, `run --gpus`, `--computers`, `--prepare-ahead` and `--rerun`. `assist` is a command of its own, so a table that says it lists the commands should have it.
- **Proposed change:** Add a row for `roemer assist` with a link to the GPU chapter, and `--full` in the row of `check`.
- **Ask the Author:** "WD-5: May the table of commands get a row for `roemer assist` and mention `check --full`?"

### <a id="wd-7"></a>WD-7. "Cell-centred" grid: the coordinates given are vertex-centred

**Low** · READ · effort 2 minutes · **NOT APPROVED**

- **Where:** `docs/guide/src/conventions.md:53`, `docs/conventions.html:94`
- **The site says:** "**Cell-centred cubic grid:** n points per side (n odd), coordinates x_i = (i − (n − 1)/2)·h"
- **Release 0.17.0 / the record:** This grid has a point at the origin and its outermost points on the faces: that is a grid of vertices (points). The fluid is the part that lives in cells between them on refined grids (`outputs.md`: "the mean of the eight cells about a point").
- **Proposed change:** "**Cubic grid of points:** n points per side (n odd) …; on refined grids the fluid lives in the cells between the points."
- **Earlier review:** Named in W-26, still as it was.
- **Ask the Author:** "WD-7: May the conventions say "grid of points" instead of "cell-centred", and that the fluid of refined grids lives in the cells between them?"

### <a id="wd-8"></a>WD-8. The introduction describes an order of chapters that the guide does not have

**Low** · READ · effort 2 minutes · **NOT APPROVED**

- **Where:** `docs/guide/src/introduction.md:18-19`, `docs/index.html`
- **The site says:** "the later chapters show how, and the last ones explain how it is built inside"
- **Release 0.17.0 / the record:** The last chapters are not about the inside: "Design" and "Conventions" stand where the table of contents puts them, and the methods stand in the chapters of the physics.
- **Proposed change:** Name the chapters: "[Design](design.md) explains how it is built inside."
- **Earlier review:** Named in W-29, still as it was.
- **Ask the Author:** "WD-8: May the introduction link to the Design chapter instead of saying "the last ones"?"

### <a id="wd-16"></a>WD-16. "For stars … it also prints the card's memory": since 0.17 `roemer check` prints it for every run

**Low** · RUN: `roemer check` of 0.17.0 on a vacuum run with `kind = "gpu"` · effort 2 minutes · **NOT APPROVED**

- **Where:** `docs/guide/src/gpu.md:265-267`, `docs/gpu.html` ("Choosing")
- **The site says:** "`roemer check` prints the grid size, so you can estimate the memory before running. For stars on refined grids with `[device] kind = 'gpu'` it also prints the card's memory the run needs"
- **Release 0.17.0 / the record:** A vacuum grid gets the line too: "memory of the card: 26.4 MB at the start".
- **Proposed change:** "`roemer check` prints the card's memory that the run needs."
- **Ask the Author:** "WD-16: May the GPU chapter say that `roemer check` prints the card's memory for every run?"

### <a id="wd-17"></a>WD-17. Null infinity: "2l_max + 1 points" a ring; the default is 2 l_max + 2

**Low** · CHECKED against the source · effort 1 minute · **NOT APPROVED**

- **Where:** `docs/guide/src/null-infinity.md:164` against `:204` and `:69`; `docs/null-infinity.html`
- **The site says:** "a Gauss–Legendre × equiangular grid (l_max + 1 rings of 2l_max + 1 …)"
- **Release 0.17.0 / the record:** `CceParams::new` sets `n_phi = 2 * l_max + 2` (`solver/src/cce/evolve.rs:66`), and the chapter's own "1250 angular points" are 25 × 50.
- **Proposed change:** "2l_max + 2".
- **Ask the Author:** "WD-17: May "2l_max + 1" become "2l_max + 2" in the Null-infinity chapter?"

### <a id="wd-18"></a>WD-18. A sentence of the GPU chapter that does not parse

**Low** · READ · effort 1 minute · **NOT APPROVED**

- **Where:** `docs/guide/src/gpu.md:40`, `docs/gpu.html` ("RAM expansion")
- **The site says:** "Run files have it for stars on refinement trees (below) and refuses the key for other runs."
- **Release 0.17.0 / the record:** Meant: the run file offers it for stars on refinement trees; for other runs `roemer` refuses the key.
- **Proposed change:** "In a run file it is there for stars on refinement trees (below, with today's link); for other runs `roemer` refuses the key."
- **Ask the Author:** "WD-18: The GPU chapter has a sentence that does not parse ("Run files have it for stars on refinement trees (below) and refuses the key for other runs"). May it be rewritten as proposed?"

### <a id="wd-22"></a>WD-22. Cosmology: "Not yet" lists as open what the same page reports as passed

**Low** · READ · effort 5 minutes · **NOT APPROVED**

- **Where:** `docs/guide/src/cosmology.md:215-217` against `:200-202`; `docs/cosmology.html`
- **The site says:** Under "Not yet": "The peak structure at k/k⋆ = n/√3 and the suppression at A_ζ ≳ 10⁻² need the production resolution (256³ to 512³), on a GPU."
- **Release 0.17.0 / the record:** Under "Verification", above it: "passed at A_ζ = 0.01 on the paper's own grid of 512³ points", with the peak and the total strength as parts of second-order theory, which is the suppression.
- **Proposed change:** Keep under "Not yet" only what has not been compared (the peak structure at n/√3, amplitudes above 0.01).
- **Ask the Author:** "WD-22: May the "Not yet" list of the Cosmology chapter lose the suppression at A_ζ = 10⁻², which has been compared?"

### <a id="wd-23"></a>WD-23. "Validated" is still used in three chapters, though the Author accepted W-20

**Low** · CHECKED: searched the 30 chapters · effort 5 minutes · **NOT APPROVED**

- **Where:** `docs/guide/src/proca-stars.md:122, 130` ("validated at one configuration"), `generalized-harmonic.md:146` ("validated against the constraint-damping rates … and against exact solutions; excision … fails for moving holes"), `black-holes.md:268` ("validated against the independent solver")
- **The site says:** "validated"
- **Release 0.17.0 / the record:** Decision D83 accepted W-20 of 24 December: one verb, "compared with", and one verdict, "passed" or "failed".
- **Proposed change:** "compared with … : passed, narrowly", "tested against exact solutions", "compared with an independent solver".
- **Earlier review:** W-20, accepted; done on the pages, not in these three chapters.
- **Ask the Author:** "WD-23: May "validated" in the chapters on Proca stars, the harmonic formulation and black holes become "compared with", as W-20 asked?"

### <a id="wd-27"></a>WD-27. Four small slips in the guide

**Low** · CHECKED: the source and the history of the text · effort 20 minutes · **NOT APPROVED**

- **Where:** see the list
- **The site says:** see the list
- **Release 0.17.0 / the record:** (1) `generalized-harmonic.md:170`: for scalar–Gauss–Bonnet "The GPU kernels are the GH system's". They have a file of their own since 0.11, `gpu/src/sgb.cu`, compiled after `gh.cu`. (2) `extensions.md:415-416`: "the Python packages on PyPI": since 0.17 there is one, `roemer`. (3) `black-holes.md:111-114` and `:123-130` give the same advice on ten cells per mass, with the same numbers, twice within twenty lines. (4) `gpu.md:31-32`: "an RTX 4090 needs 6.4 s for a coarse step" was measured on 23 December, before 0.17; it has no version or date.
- **Proposed change:** (1) "Its kernels (`sgb.cu`) use the stencils, boxes and copies of the GH system's." (2) "and so does the Python package". (3) Keep the second passage and link to it. (4) Add "(0.14, December 2026)", or measure again.
- **Ask the Author:** "WD-27: May four small slips in the guide be mended: what the Gauss–Bonnet kernels are, one Python package instead of several, an advice given twice, and a time without its version?"

