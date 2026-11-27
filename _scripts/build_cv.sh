#!/usr/bin/env bash
# Builds the CV from the website data with Typst (https://typst.app).
#   _scripts/build_cv.sh            CV         -> _cv/Boon_CV.pdf (not committed, not on the site)
#   _scripts/build_cv.sh --private  with email, phone and address from _cv/private.yml
#                                   -> _cv/Boon_CV_private.pdf (not committed)
# Run from the website root. Needs Ruby and typst on the PATH.
set -euo pipefail
cd "$(dirname "$0")/.."
ruby _cv/papers.rb
if [[ "${1:-}" == "--private" ]]; then
  typst compile --root . --input private=_cv/private.yml _cv/cv.typ _cv/Boon_CV_private.pdf
  echo "Wrote _cv/Boon_CV_private.pdf"
else
  typst compile --root . _cv/cv.typ _cv/Boon_CV.pdf
  echo "Wrote _cv/Boon_CV.pdf"
fi
