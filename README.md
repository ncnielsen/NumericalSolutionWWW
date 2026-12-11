# NumericalSolutionWWW

The website numericalsolution.com: the numerical-relativity package, its docs, verification,
studies and roadmap.

## One source for every piece of information

Information that appears on more than one page lives in exactly one place, and `build/build.py`
writes it into the pages (between `<!-- gen:NAME -->` and `<!-- /gen:NAME -->`; do not edit
inside those markers):

| Information | Single source |
|---|---|
| `<head>` links, navigation, footer | `partials/head.html`, `header.html`, `footer.html` |
| Version, test counts | `data/facts.json`, written by `build/facts.py` from the code repository |
| Features (Package list, Home cards) | `data/features.json` |
| Roadmap steps and status (Roadmap table, Package status, comparison cells) | `data/roadmap.json` |
| News and history (Home, Roadmap) | `data/news.json` |
| Releases (Package page) | `CHANGELOG.md` in the code repository |
| The user guide (`docs/`) | `docs/guide/` in the code repository, built by its `site_build.py` |
| Study results and log | the study's own `results.html` / `progress.html` (`studies/<name>/`); other pages link to them |

Everything else on a page is written once, on that page; other pages link to it.

## Deploying

```sh
./deploy.sh --dry-run    # build and check (pages up to date, every link and image resolves)
./deploy.sh              # build, check, upload to S3, invalidate CloudFront
TESTS=1 ./deploy.sh      # also recount the tests (slow)
```

The code repository is expected next to this one (`../tensor`). Old addresses (`goal.html`,
`programme.html`, …) are redirect stubs; leave them.
