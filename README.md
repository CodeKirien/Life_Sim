# Life Sim

A text-based life sim about one year of daily life in a new city. It plays in the browser and is built to ship on itch.io.

You get four slots a day for 365 days. Pay rent, keep a job, grow six social stats, and get close to five people with their own stories. On Day 365 you get a year in review.

## Play

Open `index.html` in a browser. There's no build step or server, and it works offline.

- **Controls:** ↑ ↓ to move, Enter or Space to pick, P for the phone, Esc to close or go back. The mouse works too.
- **Saves:** automatic, in the browser's local storage.

## Ship to itch.io

```
./tools/build-itch.sh
```

Upload `dist/life-sim.zip` as an HTML game. Check "This file will be played in the browser". The same zip also works as an offline download.

## Project layout

```
index.html            loads everything in order
css/style.css         the Persona-inspired look
js/data/              content only, no logic
  config.js           economy and tuning numbers (rent, thresholds, bonus days…)
  calendar.js         the year: key dates from the Year Calendar sheet, seasons, weather odds
  stats.js            six stats and their rank titles
  jobs.js             jobs, shifts, pay, requirements
  activities.js       everyday activities
  events.js           one-day holiday activities
  texts.js            phone contacts, system texts, opening and ending
  people/*.js         one file per person: schedule, likes, scenes for Ranks 1–10, dated moments
js/engine.js          game rules, with no DOM (also runs headless in Node)
js/ui.js              screens, phone, scenes, input
tools/simulate.js     plays whole years headless to catch errors and check balance
tools/build-itch.sh   packages the zip
docs/DECISIONS.md     how the design doc's open questions were answered
```

Adding content never touches the engine. To add an activity, a job, a holiday or a person, add an entry to the matching data file. A new person needs a new `<script>` line in `index.html`.

## Balance check

```
node tools/simulate.js 20            # all strategies
node tools/simulate.js 20 social     # one strategy: mixed | worker | social | slacker
```

The simulator prints, for each strategy, how often a year ends in eviction, plus average money, stat ranks, how far people get, and where the time went.
