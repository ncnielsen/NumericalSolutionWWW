# NumericalSolutionWWW

The website numericalsolution.com: the numerical-relativity software, its docs, verification,
research and roadmap.

## One source for every piece of information

Information that appears on more than one page lives in exactly one place, and `build/build.py`
writes it into the pages (between `<!-- gen:NAME -->` and `<!-- /gen:NAME -->`; do not edit
inside those markers):

| Information | Single source |
|---|---|
| `<head>` links, navigation, footer | `partials/head.html`, `header.html`, `footer.html` |
| Version, test counts, releases and commit counts | `data/facts.json`, written by `build/facts.py` from the code repository |
| Speeds and memory quoted in more than one place, with version, date and hardware | `data/facts.json`, "quoted": `quoted_NAME`, `quoted_NAME_when` (kept by hand) |
| How we test and judge | `verification.html`; other pages link to `#how`, `#passed`, `#regression` |
| What the software does (Features table, Comparison, Home cards) | `data/capabilities.json` |
| Milestones of the versions (the column "Milestones" on the Roadmap) | `data/roadmap.json` |
| News and history (Home, Roadmap) | `data/news.json` |
| Releases (Releases tab) | `CHANGELOG.md` in the code repository |
| Test records of the releases (Verification, Releases: `verification/releases/<version>.html` and the overview) | `benchmarks/release_records/<version>.json` in the code repository, or the folder in `RELEASE_RECORDS`; do not edit the pages |
| The version under way (Releases tab, Roadmap versions) | `data/versions.json` (status "In progress") |
| The user guide (`docs/`) | `docs/guide/` of the latest release: branch `guide-release` of the code repository, in the worktree `../tensor-guide`, built by main's `site_build.py` (documentation fixes go on that branch and are merged into main) |
| Results and log of a research project or a reproduction | its own `results.html` / `progress.html` (`research/<name>/` or `verification/<name>/`); other pages link to them |

Everything else on a page is written once, on that page; other pages link to it.

## Sentences that can grow old

A typed sentence that states the verdict of a check carries it: `data-check="stars-2:fail"` on its element or on a `<span>`
(several with spaces; the verdict as in `data/verification.json`, hyphens for spaces; `fluid/exact:pass` for all checks of one
area and kind). The build stops when the data say otherwise: correct the sentence, then the attribute.
`build/old_sentences.py` stops the build at a plan for a version that is already out. A dry run also lists the
sentences with "not yet", "is planned" and the like: read them once at each release.

## How the texts are written

Read this before writing for the site, also for `data/news.json` and for sentences made by `build/build.py`.

- **Whole sentences.** No fragment after the full stop or after a colon ("The check.", "Details: X."), and no empty word in brackets
  ("(details)", "(why)"). Where no words of the sentence fit the link, write a short new sentence: "The changelog lists everything that changed."
- **Failures with their context.** Beside a count of failed checks stands what "failed" means. Explain; do not excuse.
- **Claims with a number.** A claim such as "hardware anyone can buy" has one measured example near it: the run, the time, the card.
- **Code examples.** A comment has a line of its own, short enough not to wrap on a phone or in print.
- **Brackets** begin with a small letter, the same way in every card.

## Links

A link sits on the words of the sentence that name the thing. `build/bare_links.py` stops the build at a link that stands alone
("The run fails. The check.", "Details: the guide."); a dry run also lists links in brackets whose word says nothing ("(details)", "(why)").

## A new research project

Each research project lives in `research/<name>/` with its own pages (at least an overview, Results and Log) and a card in
`data/studies.json`; a reproduction of a published paper lives in `verification/<name>/`. Its Results page ends with a section **"What we learned, and how the software changed"**
(see `verification/unstable-star-collapse/results.html`) when, and only when, the work led to changes in the
software: the lessons, and the fixes and features it brought. Work that changed nothing in the software
leaves the section out. `studies/` holds only redirect stubs for the old addresses.

## Deploying

```sh
./deploy.sh --dry-run    # build and check (pages up to date, every link and image resolves)
./deploy.sh              # build, check, upload to S3, invalidate CloudFront
TESTS=1 ./deploy.sh      # also recount the tests (slow)
```

The code repository is expected next to this one (`../tensor`). Old addresses (`programme.html`,
`studies.html`, …) are redirect stubs; leave them.
