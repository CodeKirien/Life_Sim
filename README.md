# Life Sim

A visual novel life sim and dating sim about one year in a new city. It plays in the browser and is built to ship on itch.io.

You get four slots a day for 365 days. Each slot, pick a place on the city map, then what to do there. Pay rent, keep a job, grow six social stats, and get close to eight people with their own stories. Seven of them might fall for you, depending on who you are. Date one of them, carefully: one partner at a time, and people talk. On Day 365 you get a year in review.

Rated for mature themes (romance, drinking, grief). Nothing explicit: the big moments fade to black.

## Play

Open `index.html` in a browser. There's no build step or server, and it works offline.

- **Controls:** click, or use the arrow keys to move between map pins and options, Enter or Space to pick, P for the phone, Esc to go back. The mouse works everywhere.
- **Saves:** automatic, in the browser's local storage. Saves from the first version still load: the game asks who you are, then carries on.

## Art

The game ships with drawn placeholders for every place and person. Real art drops into fixed file slots in `assets/` with no code changes. `docs/ART_LIST.md` lists every file, its size and what it should show.

## Ship to itch.io

```
./tools/build-itch.sh
```

Upload `dist/life-sim.zip` as an HTML game. Check "This file will be played in the browser". The same zip also works as an offline download. On the itch.io page, set the content rating to mature themes (romance and drinking, nothing explicit). The build script runs the content check first and stops if it fails.

## Project layout

```
index.html            loads everything in order
css/style.css         the look: slanted panels, the map, sprites, scenes
assets/               art slots (see docs/ART_LIST.md); empty means placeholders
js/data/              content only, no logic
  config.js           economy and tuning numbers (rent, thresholds, romance…)
  calendar.js         the year: key dates, seasons, weather odds
  stats.js            six stats and their rank titles
  jobs.js             jobs, shifts, pay, requirements
  activities.js       everyday activities
  events.js           one-day holiday activities
  texts.js            phone contacts, system texts, opening and ending
  locations.js        the city map: places, pin positions, which activities happen where
  dates.js            date spots, plus Valentine's Day and New Year's Eve dates
  people/*.js         one file per person: schedule, likes, Rank 1–10 scenes, dated moment,
                      and for love interests, who they're into and their romance scenes
js/engine.js          game rules, with no DOM (also runs headless in Node)
js/ui/                screens
  core.js             title, new game, top bar, what happens after you pick something
  scene.js            the visual novel player, art slots and placeholders
  map.js              the city map
  location.js         a place: background, people as sprites, what to do there
  phone.js            the phone, including the LOVE tab
  review.js           the end of the year
tools/simulate.js     plays whole years headless to catch errors and check balance
tools/check-content.js checks every scene, speaker, expression, place and romance piece
tools/build-itch.sh   packages the zip
docs/DECISIONS.md     design decisions and tuning
docs/ART_LIST.md      every art file the game looks for
```

Adding content never touches the engine. To add an activity, a job, a holiday, a place or a date spot, add an entry to the matching data file. A new person needs a new `<script>` line in `index.html`.

### Writing scenes

Scene lines are `[speaker, text]`. `''` is narration and `'You'` is the player. A speaker can carry an expression, like `['Rosa:happy', '…']`; the expressions are neutral, happy, sad, angry, surprised and blush. `{name}` is the player's name. Stage directions:

| Line | Does |
| --- | --- |
| `['@bg', 'rooftop']` | change the background to a location |
| `['@enter', 'theo', 'right', 'happy']` | bring someone on (position and expression optional) |
| `['@exit', 'theo']` | take them off |
| `['@fade']` | fade to black and back |
| `['@cg', 'rosa-kiss']` / `['@cgoff']` | show or hide key art, if it exists |

People who speak walk on by themselves, so most scenes need no stage directions. A choice option with `flirt: true` is marked 💗 and only shows to players that person could be into.

## Checks

```
node tools/check-content.js          # every scene line, place and romance piece points at something real
node tools/simulate.js 20            # all strategies
node tools/simulate.js 20 romance    # one strategy: mixed | worker | social | slacker | romance | cheater
```

The simulator prints, for each strategy, how often a year ends in eviction, plus average money, stat ranks, how far people get, where the time went, and how relationships went: how many players ended the year with a partner, when they started dating, and how many breakups.
