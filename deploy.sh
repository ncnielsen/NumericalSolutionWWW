#!/bin/bash
# Build the site from its single sources, check it, and publish it.
#   ./deploy.sh              build, check, upload
#   ./deploy.sh --dry-run    build and check only
#   TESTS=1 ./deploy.sh      also recount the tests in the code repository (slow)
#   CODE_REPO=DIR GUIDE_REPO=DIR ./deploy.sh --dry-run    a preview of a release from its worktree, before its tag;
#                            only a dry run: a release is published from ../tensor (main) and ../tensor-guide
# Single sources: see build/build.py. The code repository is expected at ../tensor, the release guide's
# worktree at ../tensor-guide (created here if missing).
set -euo pipefail
cd "$(dirname "$0")"
SITE=$PWD
CODE=${CODE_REPO:-$SITE/../tensor}
if [ -n "${CODE_REPO:-}${GUIDE_REPO:-}" ] && [ "${1:-}" != "--dry-run" ]; then
  echo "CODE_REPO and GUIDE_REPO are for --dry-run only"; exit 1
fi
python3 -I build/facts.py ${TESTS:+--tests}
python3 -I build/build.py
python3 -I build/check_pages.py
python3 -I build/old_sentences.py ${1:+--list}      # stops at plans for a version that is out; a dry run also lists sentences to read again
python3 -I build/bare_links.py ${1:+--list}         # stops at links that stand alone as a sentence; a dry run also lists "(details)" and the like
python3 -I build/sitemap.py
cp 404.html error.html      # visitors get 404.html (CloudFront); the storage itself answers with error.html
# The guide describes the latest release: it is built from a worktree of the code repository's branch
# guide-release (the release tag plus documentation fixes, which are merged into main as well). At a release:
#   git -C ../tensor branch -f guide-release vX.Y.Z   (after merging any fixes on it into main)
GUIDE=${GUIDE_REPO:-../tensor-guide}
[ -d "$GUIDE" ] || git -C ../tensor worktree add "$PWD/$GUIDE" guide-release
TAG=$(git -C ../tensor describe --tags --abbrev=0 --match 'v*' main)
git -C "$GUIDE" merge-base --is-ancestor "$TAG" HEAD || { echo "the guide branch is older than $TAG: move guide-release to it"; exit 1; }
(cd "$GUIDE/docs/guide" && ~/.cargo/bin/mdbook build >/dev/null 2>&1 && python3 -I "$CODE/docs/guide/site_build.py" book "$SITE" "$PWD")
python3 -I build/guide_pages.py
python3 -I build/build.py --check
python3 -I build/check_links.py
# RELEASE-FILL marks a number or a date that only the release itself gives: listed always, refused before an upload
# (deploy.sh, build/, data/ and notes/ are not published and may name the mark)
FILL=$(grep -rnoE --include='*.html' '.{0,60}(RELEASE-FILL|TO FILL|20[0-9]{2}-[0-9]{2}-XX)[^<]{0,60}' . || true)
if [ -n "$FILL" ]; then
  echo "$FILL"; echo "$(echo "$FILL" | wc -l) places still wait for a value (RELEASE-FILL, TO FILL, a date with XX)"
  [ "${1:-}" = "--dry-run" ] || { echo "nothing uploaded"; exit 1; }
fi
[ "${1:-}" = "--dry-run" ] && { echo "dry run: nothing uploaded"; exit 0; }
# What is online but no longer here is removed. More than 20 files at once is more likely a mistake: then nothing is
# uploaded until the list has been read (REMOVE=1 ./deploy.sh).
DELETE=--delete; [ -z "${KEEP:-}" ] || DELETE=      # KEEP=1 ./deploy.sh uploads and removes nothing
upload() {
  aws s3 sync . s3://numericalsolution.com --region eu-north-1 $DELETE "$@" \
    --exclude "*" --include "*.html" --include "assets/*" --include "img/*" --include "papers/*" \
    --include "docs/*" --include "studies/*" --include "research/*" --include "verification/*" --include "scalability/*" --include "performance/*" --include "key/*" --include robots.txt --include sitemap.xml --include favicon.ico
}
[ -f error.html ] || { echo "error.html is missing"; exit 1; }
GONE=$(upload --dryrun | sed -n 's/^(dryrun) delete: //p')
if [ -n "$GONE" ]; then
  echo "$GONE"; echo "$(echo "$GONE" | wc -l) files online are no longer here"
  [ "$(echo "$GONE" | wc -l)" -le 20 ] || [ -n "${REMOVE:-}" ] || { echo "nothing uploaded"; exit 1; }
fi
upload --only-show-errors
aws cloudfront create-invalidation --distribution-id E25TF7XESKX9OZ --paths "/*" --query 'Invalidation.Status' --output text
