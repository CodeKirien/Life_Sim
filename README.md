# Life Sim

A visual novel life sim and dating sim about one year in a new city, made with [Ren'Py](https://www.renpy.org/) 8. It builds for Windows, Mac, Linux, the web (itch.io) and Android.

You get four slots a day for 365 days. Each slot, pick a place on the city map, then what to do there. Pay rent, keep a job, grow six social stats, and get close to twenty people with their own stories. Any of them might fall for you, depending on who you are. Date one of them, carefully: one partner at a time, and people talk. On Day 365 you get a year in review.

Rated for mature themes (romance, drinking, grief). Nothing explicit: the big moments fade to black.

## Play

1. Get the Ren'Py SDK (8.3 or newer) from renpy.org and unpack it.
2. Open the Ren'Py Launcher, set "Projects Directory" to the folder that holds this one, pick **Life Sim**, then **Launch Project**.

- **Controls:** click, or use the arrow keys to move between map pins and options, Enter or Space to pick, P for the phone, Esc to go back.
- **Saves:** six slots a page, each with a still of where you were. Esc (or "Esc menu" at the bottom of the map) opens the game menu.
- **Rollback:** scroll the mouse wheel up (or press Page Up) to reread dialogue. You can't roll back past a choice the game has acted on, so a caught affair stays caught.

## Art

The game ships with drawn placeholders for every place and person (`game/images/placeholder/`). Real art drops into fixed file slots under `game/images/` with no code changes. `docs/ART_LIST.md` lists every file, its size and what it should show.

## Build and ship

All builds come from the Ren'Py Launcher, with the project selected.

| Platform | How | Upload to itch.io as |
| --- | --- | --- |
| Windows, Mac, Linux | **Build Distributions** → "PC: Windows and Linux" and "Macintosh" | Downloadable zips, one per platform (tag them in itch.io's upload settings) |
| Web | **Web** → "Build Web Application" (the Launcher downloads web support the first time) | HTML game: zip the `Life_Sim-<version>-web` folder, tick "This file will be played in the browser", set the viewport to 1280×720 with fullscreen on |
| Android | **Android** → install the SDK and a key (once, the Launcher walks you through it), then "Build Package" | The `.apk`, or an `.aab` for Google Play |

From the command line, the same builds are:

```
renpy.sh launcher distribute <path-to-Life_Sim>              # desktop zips into ../Life_Sim-dists/
renpy.sh launcher web_build <path-to-Life_Sim>               # needs web support installed from the Launcher
renpy.sh launcher android_build <path-to-Life_Sim> assembleRelease  # needs the Android SDK and a key
```

butler (itch.io's uploader) can push each one, e.g. `butler push Life_Sim-1.0-pc.zip you/life-sim:windows-linux`.

The web build is around 30 MB before real art and takes a few seconds to start. On phones, Ren'Py uses the touch layouts in `screens.rpy`. On itch.io, set the content rating to mature themes (romance and drinking, nothing explicit).

## Project layout

```
game/
  script.rpy          the day loop: map → place → activity → scene → day card
  characters.rpy      everyone's name tag
  images.rpy          art slots and placeholder fallbacks; the stage helpers (ls_stage, ls_cg)
  game_screens.rpy    the top bar, city map, locations, the cards between scenes, year in review
  phone.rpy           the phone: texts, bank, jobs, calendar, planner, stats, people, love (in the Midnight skin)
  theme.rpy           the look: colors, fonts, glass panels, light leaks, scanlines, the thin frame
  gui.rpy, screens.rpy, options.rpy   Ren'Py's own menus (dialogue, choices, title, save/load, settings, log)
  fonts/              Oswald, Space Mono and Inter (SIL Open Font License, see the OFL-*.txt files)
  phone_skins/        the phone's art, font and skin code: "Ren'Py Phone Skins: Midnight" by Julius Schmidt
                      (licensed for use in this game only, not for redistribution on its own; see its LICENSE.txt)
  gui/d/              the theme's textures, drawn by tools/make_theme_art.py
  story/              every line of dialogue, as Ren'Py labels
    <person>.rpy      Rank 1–10 scenes, hangouts, dated moments, romance scenes and date lines
    dates.rpy         one scene per date spot
    shared.rpy        the opening, eviction and the finale
  lifesim/            the rules, in plain Python with no Ren'Py imports
    engine.py         days, activities, jobs, money, people, romance, dates, the year review
    data/             content without dialogue: config, calendar, stats, jobs, activities,
                      events, texts, locations, dates, people/<person>.py
  images/             art slots (see docs/ART_LIST.md); empty means placeholders
  tests/              automated playthroughs (not shipped)
tools/
  simulate.py         plays whole years headless to check balance
  check_data.py       every scene the engine can ask for exists; every place, stat and spot is real
  test.sh             data check, simulator, Ren'Py lint and the playthroughs, with screenshots
  make_theme_art.py   redraws the theme textures in game/gui/d/ (needs Pillow)
  to_renpy.js         the one-time converter from the HTML version (kept as a record; see its header)
docs/DECISIONS.md     design decisions and tuning
docs/ART_LIST.md      every art file the game looks for
```

The game state is one dictionary, `gs`. Only `lifesim/engine.py` changes it. Ren'Py saves it like any other variable. Random rolls go through `renpy.random`, so rolling back never rerolls a result.

### Writing scenes

Scenes are ordinary Ren'Py script. Each starts as a label the engine names:

| Label | When it plays |
| --- | --- |
| `rosa_rank4` | Rosa's Rank 4 scene |
| `rosa_rank10_romance` | Rank 10 when you're dating her |
| `rosa_hangout3` | a hangout before her next rank |
| `rosa_moment_rosa_anniv` | a one-day event with her |
| `rosa_confess_warm`, `rosa_confess_phone` | getting together, in person or from the phone |
| `rosa_first`, `rosa_kiss`, `rosa_night` | date milestones |
| `rosa_jealous`, `rosa_breakup`, `rosa_dumped`, `rosa_secret` | the cheating and breakup paths |
| `rosa_date_<spot>`, `rosa_date_generic1`, `rosa_date_love`, `rosa_date_hate` | her lines during a date |
| `date_<spot>` | the date itself; it calls the person's lines from the middle |

Inside a scene:

- Use `rosa happy "…"` for dialogue, `"…"` for narration and `mc "…"` for the player.
- Expressions are neutral, happy, sad, angry, surprised and blush.
- `[player_name]` is the player's name. `[p_name]` is the person the scene is about, and `[other_name]` is the third person in a jealousy scene.
- The scene starts with that person at center. `show theo at ls_r` brings someone in, and `$ ls_bg('rooftop')` changes the place.
- `$ ls_cg('rosa-kiss')` shows key art if the file exists, and `$ ls_cg(None)` hides it.

A choice in a rank or date scene tells the engine how it went: each option starts with `$ ls_resolve(<option number>)`. An option marked 💗 carries `if ls_show(<n>)`, so it only shows to players that person could be into. The Rank 9 confession is `$ ls_resolve("confess")`.

## Checks

```
python3 tools/check_data.py              # scene labels and data references
python3 tools/simulate.py 20             # all strategies
python3 tools/simulate.py 20 romance     # one: mixed | worker | social | slacker | romance | cheater
RENPY_SDK=~/renpy-8.x-sdk tools/test.sh  # all of the above, Ren'Py lint, and four playthroughs with screenshots
```

The simulator prints, for each strategy, how often a year ends in eviction, plus average money, stat ranks, how far people get, where the time went, and how relationships went.

The playthroughs (`tests/smoke.rpy`) start a new game and visit the map, a location and every phone tab. They also confess to Rosa at Rank 9, go on a date, and spend a day at home to see the result and day cards. Screenshots land in `tests/shots/`. On Linux without a display, `test.sh` uses `xvfb-run`.

## Credits

- Phone UI: Ren'Py Phone Skins (Midnight) by Julius Schmidt, https://juliusschmidt.itch.io/renpy-phone-skin-dark
- Character sprites:
  - Kai: "Gothic Girl" sprite pack by NekoPix
  - Elena: Maihi sprite by AR_0
  - Rosa, Nia and Jordan: the spr2, spr4 and spr3 sprite packs by ARTIST NAME NEEDED (their license asks for credit; the name wasn't in the files)
  - Theo, Marcus, Vera, Mika, Nora and Sasha: Haru, Ryo, Kaede, Mira, Nina and Sora from the Slice of Life sprite pack by ARTIST NAME NEEDED
  - Vic: the spr1 sprite pack by ARTIST NAME NEEDED (same series as spr2 to spr4)
  - Ash, Wren, Han, Lan, Minh and Bao: the SCHOOL character series (boy4, girl2, huunhan, lanchi, minhhieu, uybach) by ARTIST NAME NEEDED
  - Luna: the "summer" sprite by ARTIST NAME NEEDED
  - Ezra: KURO by ARTIST NAME NEEDED. **Non-commercial use only.** Life Sim is free; if it is ever sold, crowdfunded or monetized, Ezra's sprites must be replaced or he must be removed first.
- Fonts: Oswald, Space Mono, Inter and Liberation Sans, under the SIL Open Font License
