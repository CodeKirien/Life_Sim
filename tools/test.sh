#!/usr/bin/env bash
# Lint, the engine simulator, and the automated playthroughs (tests/smoke.rpy, copied into game/ only while they run) with screenshots.
#
#   RENPY_SDK=~/renpy-8.x-sdk tools/test.sh            # everything
#   RENPY_SDK=... tools/test.sh romance                # one playthrough
#
# Needs a display for the playthroughs; on a headless Linux box it uses xvfb-run if it's installed.
# Screenshots land in tests/shots/ (or $SHOTS).
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT="$PWD"
SDK="${RENPY_SDK:?Set RENPY_SDK to your Ren\'Py SDK folder}"
export SHOTS="${SHOTS:-$ROOT/tests/shots}"
export SDL_AUDIODRIVER="${SDL_AUDIODRIVER:-dummy}"
mkdir -p "$SHOTS"

python3 tools/check_data.py
python3 tools/simulate.py 6 > /dev/null && echo "simulate: ok"

# The playthroughs use test syntax from Ren'Py 8.2+, so they live outside game/ and are only copied in here.
cp tests/smoke.rpy game/tests/zz_smoke.rpy
trap 'rm -f game/tests/zz_smoke.rpy game/tests/zz_smoke.rpyc' EXIT

( cd "$SDK" && SDL_VIDEODRIVER=dummy ./renpy.sh "$ROOT" lint ) | tail -5

run() {
  if [ -z "${DISPLAY:-}" ] && command -v xvfb-run > /dev/null; then
    xvfb-run -a -s "-screen 0 2200x1300x24" "$@"
  else
    "$@"
  fi
}

cases=("$@")
[ ${#cases[@]} -eq 0 ] && cases=(new_game romance dating day phone)
fail=0
for c in "${cases[@]}"; do
  # One process per playthrough: each starts from the main menu.
  if ( cd "$SDK" && run ./renpy.sh "$ROOT" test "$c" ) > "$SHOTS/$c.log" 2>&1; then
    echo "test $c: ok"
  else
    echo "test $c: FAILED (see $SHOTS/$c.log)"; tail -20 "$SHOTS/$c.log"; fail=1
  fi
done
echo "screenshots: $SHOTS"
exit $fail
