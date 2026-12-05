#!/usr/bin/env bash
# Packages the game for itch.io: a zip with index.html at the root. Upload it as an HTML game.
# On itch.io, set the content rating to mature themes (romance and drinking, nothing explicit); see README.md.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
rm -f dist/life-sim.zip
node tools/check-content.js > /dev/null || { echo "Content check failed: run node tools/check-content.js"; exit 1; }
zip -qr dist/life-sim.zip index.html css js assets -x '*.DS_Store' 'assets/*/README.txt'
echo "Built dist/life-sim.zip ($(du -h dist/life-sim.zip | cut -f1))"
