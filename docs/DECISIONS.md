# Design decisions

How the design doc's open questions were answered for this first version. Every number lives in `game/lifesim/data/config.py` or the other data files, so each one can be changed without touching code.

## Settled with Matthew

- **Look:** Persona-inspired, with an original palette (ink, coral, mint, sun yellow), slanted panels, a big date stamp, and the phone as an overlay. No Persona specifics (no Shadows, Arcana, Personas, Velvet Room, characters, music or exact UI).
- **Version 2: a visual novel dating sim.** The big option menu is gone. You pick a place on a clickable city map, and each place is a screen with a background, the people there as sprites, and what you can do there.
- **Art:** drawn placeholders now. Real art drops into fixed file slots later with no code changes (see `ART_LIST.md`).
- **Rating:** mature but not explicit. Kisses on screen, nights together fade to black, and the next scene is the morning after.
- **Romance:** the player picks a gender. Each love interest is into certain genders. Everyone stays a possible friend. One partner at a time, with real consequences: jealousy and breakups.
- **Scope:** the full first version, with all systems, plus three new love interests (Kai, Elena, Jordan). Eight people, each with Rank 1–10 arcs.
- **Player character:** new in town. The player arrives the night before Day 1 with one month of rent and no job or friends. They choose their own name.
- **Routines:** every slot is picked by hand. There's no auto-play.
- **Version 3: Ren'Py.** The browser version is replaced by a Ren'Py 8 project that builds for Windows, Mac, Linux, the web and Android. Dialogue is native Ren'Py script (`game/story/`). The rules stayed in plain Python (`game/lifesim/`), ported line by line from the JavaScript engine, and the simulator gives the same results as before.

## Ren'Py specifics

- **Saves:** Ren'Py's own save slots and quick save. The whole game state is one dictionary, `gs`, saved with everything else.
- **Rollback:** allowed for rereading dialogue, but blocked at every point where the engine has acted (a slot spent, an option picked, a date planned). Otherwise you could undo getting caught, or reroll a date.
- **Randomness:** through `renpy.random`, so rollback and reload never change an outcome.
- **Screens:** the map, the locations, the phone and the cards are custom screens at 1920×1080. Ren'Py's own menus (save, load, settings, history) use its standard screens in the game's colors. The quick menu is hidden on the map and at locations, where the ☰ button opens the game menu.
- **Who sees which options:** 💗 choices and the Rank 9 confession are filtered by `ls_show()`, which asks the engine, so the rules stay in one place.

## The map

- **20 places** in 7 districts (`game/lifesim/data/locations.py`). Every activity, event, job and hangout spot belongs to one, matched by its `place` label or an explicit `loc`.
- **Pins** show faces for people who are there (a "?" for someone you haven't met), ★ for holiday events, invites, interviews and moments, $ for your shift, and ♥ for a date. Places with nothing on are dimmed.
- **Calling out:** if you have a shift, its pin is outlined, and picking anything elsewhere asks first, because it's a strike.
- **Oversleeping** skips the map and puts you straight into your apartment.

## Chosen during the build (easy to change)

### Money

| Item | Amount | When |
| --- | --- | --- |
| Starting cash | $1,600 | Day 1 |
| Rent | $1,100 | end of the 1st |
| Transit pass | $60 | the 1st |
| Utilities | $70 | the 15th |
| Phone | $45 | the 15th |
| Groceries | $55 | every Monday |

That comes to about $1,520 a month. The café job alone (5 mornings a week) earns about $1,600–1,900 a month, so part-time keeps rent tight, as the doc asks. The office job (10 slots a week) pays the bills easily.

If rent can't be covered, the game charges a $75 late fee and you go into debt. Three missed rents in a row means eviction, which ends the year early and goes straight to the year in review.

### Jobs

| Job | Shifts | Slots/week | Needs |
| --- | --- | --- | --- |
| Barista, Juniper Café | Tue–Sat Morning | 5 | none |
| Sales Associate, Brightline Outlet | Wed/Fri Evening, Sat/Sun Afternoon + Evening | 6 | none |
| Night Stocker, Midtown Grocer | Mon/Wed/Fri Late Night (lose next Morning) | 3 (+3 lost) | none |
| Front Desk, Calder & Webb Law | Mon–Fri Morning + Afternoon, paid holidays | 10 | Knowledge 2, Discipline 2 |
| Tutor, Brightpath Learning | Tue/Thu Evening | 2 | Knowledge 3 |
| Personal Trainer, Ironside Gym | Mon/Wed/Fri/Sat Morning | 4 | Fitness 3 |
| Bartender, The Lantern | Thu–Sat Evening, Fri/Sat Late Night | 5 | Charm 3, Courage 2 |
| Junior Designer, Fieldnote Studio | Mon–Thu Afternoon, paid holidays | 4 | Creativity 4, Knowledge 2 |

- **Getting hired:** apply in the phone's Jobs tab, then do the interview in a weekday Morning or Afternoon slot. Some interviews need Courage. You can hold up to two jobs.
- **Strikes:** skipping or oversleeping through a shift is a strike, and three strikes gets you fired. One strike falls off after 30 days.
- **Flexibility:** you can request 2 days off a month per job, at least 3 days ahead. Coworkers sometimes text to offer extra shifts.
- **Pay:** holiday pay is time-and-a-half on federal holidays. Retail has mandatory Black Friday and Christmas Eve crunch shifts. Charm raises tips, and long service plus a stat rank earns a promotion.

### Stats

Five ranks per stat. Points needed: 0 / 50 / 150 / 300 / 500.

In simulated years, a balanced player maxes 2–3 stats and gets the rest to Rank 3–4. Bonus days:

- Rain doubles Knowledge.
- Snow doubles Creativity.
- Clear weekends double outdoor Fitness.
- Federal holidays double Charm and Courage.
- New Year's Day doubles Discipline.
- Tax Day doubles Discipline.
- The DST "extra hour" doubles Late Night gains.

**Phone temptation:** a solo "focus" activity (studying, guitar, budgeting) can turn into scrolling. The chance is 30% at Discipline 1, falling to 0% at Discipline 5.

### Affection

Total points needed for each rank: 0 / 15 / 35 / 60 / 95 / 135 / 185 / 245 / 315 / 400 (Ranks 1–10).

| Source | Points |
| --- | --- |
| Hanging out at their spot | 3 |
| Inviting them along | 7 if they love it, 4 if they like it, 2 if neutral, −3 if they hate it |
| Accepting their invitation | +3 extra |
| Holidays together | +2 |
| Their birthday | +6 |
| A gift (on a birthday, Christmas or Valentine's Day) | +6 |
| Shared shifts | +1 |
| Rank-up scene choices | great +8, okay +3, bad −2 |

- **Gates:** each person's Ranks 4, 7 and 9 need their stat at Rank 2, 3 and 4. When the meter is full but a stat gate isn't met, they text you about it.
- **Drifting:** after 21 days apart, someone at Rank 2+ stops sending invitations.
- **Missed moments:** each person has one dated moment. If you don't show up, it's gone, and the year in review lists it as missed.

In simulated years, a balanced player gets 1–2 people near the top. A player who spends most of their free time on people maxes about three.

### The eight people

| Person | Stat | Wants | Spots |
| --- | --- | --- | --- |
| Rosa Delgado, café owner | Discipline | honesty, never flattery | café Tue–Sat afternoons, Monday supper, Sunday market |
| Theo Park, neighbor in 4A | Courage | support, never pressure | rooftop Sun–Wed late, open mic Thu, records night Fri |
| Nia Okafor, PhD candidate (and the landlord's daughter) | Knowledge | wit early, then challenge from Rank 4, then support at Rank 8 | library weekday afternoons, dumplings Wed, laundromat Sun |
| Marcus Bell, gym regular and single dad | Fitness | jokes early, then being called out, then support at Rank 8 | gym Mon/Wed/Fri mornings, open gym Tue/Thu evenings, courts Sat |
| June Whitaker, retired botanist in 2B | Creativity | patience early, then honesty about her memory from Rank 6 | garden Mon/Wed/Sat mornings, tea Tue/Thu afternoons; never evenings |
| Kai Moreno, bartender at The Lantern | Charm | fun early, then patience about his past (don't pry), then honesty | Lantern Tue/Wed/Sun late, Gull Point Sun afternoons (Night Market in winter); your coworker if you tend bar |
| Elena Voss, ER night nurse | Courage | dark humor and nerve, never pity; sitting with her in the hard moments | Starlite Diner Thu–Sat late, Hollins Park Sun afternoons, river path Thu mornings |
| Jordan Hale, street photographer (they/them) | Creativity | curiosity, noticing small things, honesty about their work | Old Harbor Wed/Sat/Sun afternoons, Night Market Fri evenings, river path Tue mornings |

## The phone

- The phone uses the Midnight skin from "Ren'Py Phone Skins" (game/phone_skins/, by Julius Schmidt): its device, status bar, header, cards, bubbles, badges, icons, colors and Liberation Sans. Our apps are laid out in its 460x920 screen; the eight apps are a tab bar along the bottom.
- The calendar is a grid of day cells with colored dots (tap a day for the details); the week planner is one card per day.
- Opening a chat with unread texts plays them in one at a time after the typing dots (space, enter or a click on the dots skips).
- New texts show the skin's notification banner when you're back on the map or at a place.
- Telling someone how you feel, or breaking up, from the phone starts with a call (the skin's call screen). Hang up before they answer and nothing happens; once they pick up, the scene plays in person.
- The skin's license allows shipping it inside the game but not sharing the files on their own. Matthew chose to keep it in the public repo anyway (December 2026). Credit is optional; it's in the About screen and the README.

## Characters and sprites

- June stays friend-only: she's 74, and nobody else in the cast is close to her age (settled December 2026).
- Matthew is getting sprites first; the cast gets fitted to them afterwards (looks, ages, and, if a sprite calls for it, gender, pronouns and who they're into). Nothing about appearance is fixed in the scripts yet, so that's cheap. A gender change means rewording that person's pronouns in game/story/ and other people's lines about them.
- The sprites came in (December 2026) and the cast was fitted to them. Who got which pack, and why:
  - Kai is a woman now, from the NekoPix "Gothic Girl" pack: a bartender at a bar with a stage suits that look, and the pack's tan skin and Latina read keep Kai Moreno's Miami family. Her lines, bio and ending were reworded to she/her, and her sister Mari now calls her "my sister". She's still into men and nonbinary people, so every player still has at least four possible partners.
  - Nia keeps everything: the spr4 pack is a Black woman with big natural curls, which already fit Nia Okafor.
  - Rosa (spr2), Jordan (spr3) and Elena (Maihi) keep their names, genders and stories. Elena's ER career is six years instead of eleven, so it fits a woman in her late 20s.
  - Theo and Marcus use the only two grown men in the packs, Haru and Ryo from Slice of Life. Marcus is no longer "a big guy": he's lean, wears glasses, and still has the knee brace, the bus depot and Kiara.
  - June stays on her placeholder: nobody in the packs is near 74.
  - Left out: KURO (non-commercial only), the SCHOOL series (they're in school uniforms, and this cast is adults), and the spare spr1, summer, Nina, Sora, Mira and Kaede sprites.
  - All seven are framed the same way (waist-up, faces the same size), so people don't change size from scene to scene. The busts (Theo, Marcus) reach the bottom of the frame and fade out at the sides, where the dialogue box mostly covers them.

## Romance

### Who's into whom

The player is a woman, a man or nonbinary, chosen with their name. Every choice has at least four possible partners.

| Person | Into |
| --- | --- |
| Rosa | men, nonbinary people |
| Theo | everyone |
| Nia | women, nonbinary people |
| Marcus | women |
| Kai | men, nonbinary people |
| Elena | women, nonbinary people |
| Jordan | everyone |
| June | nobody: friend only |

Edit `interestedIn` in a person's file to change this.

### Getting together

- **Flirting:** some choices (marked 💗, two per love interest, at Ranks 5 and 7) are flirty. They only appear for players that person could be into. Each one is remembered.
- **Rank 9:** their Rank 9 scene adds a fourth option: tell them how you feel. It only shows if they're into you and you're single. If the Rank 9 scene has passed, the phone's LOVE tab has the same option any time after.
- **The confession always works,** since they're already into you. Flirting at least twice beforehand starts the relationship warmer (closeness 65 instead of 50) and adds a line to their answer.
- **Rank 10:** if you're dating them, their Rank 10 scene is a romance version, and their year-end line changes too.

### Closeness

A 0–100 meter for the relationship, shown in the top bar and the LOVE tab.

| What happens | Closeness |
| --- | --- |
| Start dating | 50 (65 if you flirted twice) |
| Seeing them at their usual spot | +4 |
| A date: great / okay / bad choice | +14 / +8 / +2 |
| A date spot they love / hate | +6 / −6 |
| More than 10 days apart | −3 a day, plus a text |
| Cancelling a date | −6 |
| Standing them up | −25 |
| Getting caught cheating | −30 |

Below 20, they end it. Your partner also sends the occasional sweet text, and a birthday text.

### Dates

- **Planning:** from the LOVE tab, pick a spot and a time in the next week (`game/lifesim/data/dates.py`: nine spots, each tied to a place, slots, days and seasons). Times when you work are left out, and so are times your partner is busy. One planned date at a time.
- **Going:** the date shows as a ♥ pin on the map. It's a short scene: a shared opening, a line from your partner, one choice, then their reaction.
- **Milestones,** each with its own scene per person: the first date, the first kiss (from the 2nd date, at closeness 60+) and a night together (from the 4th date, at closeness 78+, after the kiss). The night fades to black.
- **Holidays:** Valentine's Day (evening) and New Year's Eve (late night) dates appear by themselves when you're with someone.

### Cheating

- **While you're with someone,** a 💗 choice in someone else's scene has a 30% chance of getting back to your partner.
- **A secret date** is possible with anyone at Rank 7+ who's into you. It has a 45% chance of getting caught, or 60% at a busy public spot (the night market, The Lantern, the rink, Valentine's dinner).
- **Caught once:** a jealousy scene and −30 closeness. **Caught twice,** or closeness under 20, and they break up with you.
- **Exes** can't be dated again that year, lose 20 affection, and can still reach a friend Rank 10.
- **Breaking up yourself** is a button in the LOVE tab, with its own scene.

### In simulated years

| Strategy | Result |
| --- | --- |
| Focus on one person, faithful | 19 of 20 get together, on average around day 154 (early September). All 19 are still together at the end, and reach every milestone. |
| The same, plus flirting and secret dates on the side | 15 of 19 couples break up after getting caught. |
| Random choices | about 1 in 4 stumble into a relationship late in the year. |

Money is the real limit on how often you date: most spots cost $8–45.

### Year in review

It shows money earned and spent by category, final stat ranks, everyone's rank (with an ending line for anyone at Rank 10, or your partner's romance ending), where the time went, the most-done activities, slots lost to the phone, holidays attended, and the moments attended or missed.

A LOVE section shows who you ended the year with, the days together, the dates and the closeness, plus any exes and who ended it. A one-line verdict sums up the year based on where most of the time went.

### The look ("Late Train")

Chosen from four title-screen mockups, then mocked up screen by screen before building. Everything uses the full width; nothing is split into a left menu and a right panel.

- **Type:** Oswald Bold for headings, with a slight pink/cyan color fringe; Space Mono, in spaced capitals, for captions and hints; Inter for anything you read. Symbols the fonts lack (♥ ★ ☀) fall back to DejaVu Sans, and real emoji (💗 🎂) use Ren'Py's emoji font.
- **Color:** cream text, pink for whatever is selected or romantic, teal for stat gains, warm gold for money.
- **Surfaces:** dark glass panels with a hairline edge, light leaks, scanlines, a vignette and a thin inset frame drawn over every screen (`ls_fx` in `theme.rpy`).
- **Map:** the map art is drawn at 1.17x so every pin clears the side card, and a blurred copy fills in behind the card. Pins near the card put their label on the left.
- **Name tags** are cream for everyone, with the person's role beside the name, so `characters.rpy` no longer sets colors. Rerunning `tools/to_renpy.js` would put them back.

## Not in this version

- **Health and energy:** cut on purpose, as the doc says.
- **Explicit content:** none, by design.
- **Polyamory or multiple partners:** one partner at a time is a deliberate rule for this version.
- **Real art:** placeholders only. `ART_LIST.md` is the shopping list.
- **Voice and music:** none yet. Ren'Py's `play music` and `voice` statements can go straight into the story labels later.
