# NumericalSolutionWWW

The website numericalsolution.com: the numerical-relativity software, its docs, verification,
studies and roadmap.

## One source for every piece of information

Information that appears on more than one page lives in exactly one place, and `build/build.py`
writes it into the pages (between `<!-- gen:NAME -->` and `<!-- /gen:NAME -->`; do not edit
inside those markers):

| Information | Single source |
|---|---|
| `<head>` links, navigation, footer | `partials/head.html`, `header.html`, `footer.html` |
| Version, test counts, releases and commit counts | `data/facts.json`, written by `build/facts.py` from the code repository |
| What the software does (Features table, Comparison, Home cards) | `data/capabilities.json` |
| Roadmap steps and status (Roadmap table, comparison cells) | `data/roadmap.json` |
| News and history (Home, Roadmap) | `data/news.json` |
| Releases (Releases tab) | `CHANGELOG.md` in the code repository |
| The version under way (Releases tab, Roadmap versions) | `data/versions.json` (status "In progress") |
| The user guide (`docs/`) | `docs/guide/` of the latest release: branch `guide-release` of the code repository, in the worktree `../tensor-guide`, built by main's `site_build.py` (documentation fixes go on that branch and are merged into main) |
| Study results and log | the study's own `results.html` / `progress.html` (`studies/<name>/`); other pages link to them |

Everything else on a page is written once, on that page; other pages link to it.

## A new study

Each study lives in `studies/<name>/` with its own pages (at least an overview, Results and Log) and a card in
`data/studies.json`. Its Results page ends with a section **"What we learned, and how the software changed"**
(see `studies/unstable-star-collapse/results.html`) when, and only when, the study led to changes in the
software: the lessons, and the fixes and features it brought. A study that changed nothing in the software
leaves the section out.

## Deploying

```sh
./deploy.sh --dry-run    # build and check (pages up to date, every link and image resolves)
./deploy.sh              # build, check, upload to S3, invalidate CloudFront
TESTS=1 ./deploy.sh      # also recount the tests (slow)
```

The code repository is expected next to this one (`../tensor`). Old addresses (`goal.html`,
`programme.html`, …) are redirect stubs; leave them.
