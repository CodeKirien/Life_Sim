#!/usr/bin/env bash
# Packages the game for itch.io: a zip with index.html at the root. Upload it as an HTML game.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
rm -f dist/life-sim.zip
zip -qr dist/life-sim.zip index.html css js -x '*.DS_Store'
echo "Built dist/life-sim.zip ($(du -h dist/life-sim.zip | cut -f1))"
