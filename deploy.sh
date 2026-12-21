#!/bin/bash
# Build the site from its single sources, check it, and publish it.
#   ./deploy.sh              build, check, upload
#   ./deploy.sh --dry-run    build and check only
#   TESTS=1 ./deploy.sh      also recount the tests in the code repository (slow)
# Single sources: see build/build.py. The code repository is expected at ../tensor, the release guide's
# worktree at ../tensor-guide (created here if missing).
set -euo pipefail
cd "$(dirname "$0")"
SITE=$PWD
python3 -I build/facts.py ${TESTS:+--tests}
python3 -I build/build.py
python3 -I build/sitemap.py
# The guide describes the latest release: it is built from a worktree of the code repository's branch
# guide-release (the release tag plus documentation fixes, which are merged into main as well). At a release:
#   git -C ../tensor branch -f guide-release vX.Y.Z   (after merging any fixes on it into main)
GUIDE=../tensor-guide
[ -d "$GUIDE" ] || git -C ../tensor worktree add "$PWD/$GUIDE" guide-release
TAG=$(git -C ../tensor describe --tags --abbrev=0 --match 'v*' main)
git -C "$GUIDE" merge-base --is-ancestor "$TAG" HEAD || { echo "the guide branch is older than $TAG: move guide-release to it"; exit 1; }
(cd "$GUIDE/docs/guide" && ~/.cargo/bin/mdbook build >/dev/null 2>&1 && python3 -I "$SITE/../tensor/docs/guide/site_build.py" book "$SITE" "$PWD")
python3 -I build/build.py --check
python3 -I build/check_links.py
[ "${1:-}" = "--dry-run" ] && { echo "dry run: nothing uploaded"; exit 0; }
aws s3 sync . s3://numericalsolution.com --region eu-north-1 --only-show-errors \
  --exclude "*" --include "*.html" --include "assets/*" --include "img/*" --include "papers/*" \
  --include "docs/*" --include "studies/*" --include "research/*" --include "verification/*" --include "scalability/*" --include "key/*" --include robots.txt --include sitemap.xml --include favicon.ico
aws s3 sync docs s3://numericalsolution.com/docs --region eu-north-1 --only-show-errors --delete
aws cloudfront create-invalidation --distribution-id E25TF7XESKX9OZ --paths "/*" --query 'Invalidation.Status' --output text
