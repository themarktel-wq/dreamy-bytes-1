#!/bin/bash
# Runs every product test (desktop + phone). Usage: bash tests/all.sh
cd "$(dirname "$0")/.."
export NODE_PATH=${NODE_PATH:-$(npm root -g)}
fail=0
for f in dist/p*.html; do
  n=$(basename "$f" .html)
  node tests/run.js "$n" || fail=1
done
echo "ALLDONE fail=$fail"
