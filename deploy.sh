#!/bin/bash
# Build the site from its single sources, check it, and publish it.
#   ./deploy.sh              build, check, upload
#   ./deploy.sh --dry-run    build and check only
#   TESTS=1 ./deploy.sh      also recount the tests in the code repository (slow)
# Single sources: see build/build.py. The code repository is expected at ../tensor.
set -euo pipefail
cd "$(dirname "$0")"
SITE=$PWD
python3 -I build/facts.py ${TESTS:+--tests}
python3 -I build/build.py
(cd ../tensor/docs/guide && ~/.cargo/bin/mdbook build >/dev/null 2>&1 && python3 -I site_build.py book "$SITE")
python3 -I build/build.py --check
python3 -I build/check_links.py
[ "${1:-}" = "--dry-run" ] && { echo "dry run: nothing uploaded"; exit 0; }
aws s3 sync . s3://numericalsolution.com --region eu-north-1 --only-show-errors \
  --exclude "*" --include "*.html" --include "assets/*" --include "img/*" --include "papers/*" \
  --include "docs/*" --include "studies/*" --include "key/*"
aws s3 sync docs s3://numericalsolution.com/docs --region eu-north-1 --only-show-errors --delete
aws cloudfront create-invalidation --distribution-id E25TF7XESKX9OZ --paths "/*" --query 'Invalidation.Status' --output text
