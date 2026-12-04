# Design decisions

How the design doc's open questions were answered for this first version. Every number lives in `js/data/config.js` or the other data files, so each one can be changed without touching code.

## Settled with Matthew

- **Look:** Persona-inspired, with an original palette (ink, coral, mint, sun yellow), slanted panels, a big date stamp, and the phone as an overlay.
- **Scope:** the full first version, with all systems and five people who each have Rank 1–10 arcs.
- **Player character:** new in town. The player arrives the night before Day 1 with one month of rent and no job or friends. They choose their own name.
- **Routines:** every slot is picked by hand. There's no auto-play.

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

### The five people

| Person | Stat | Wants | Spots |
| --- | --- | --- | --- |
| Rosa Delgado, café owner | Discipline | honesty, never flattery | café Tue–Sat afternoons, Monday supper, Sunday market |
| Theo Park, neighbor in 4A | Courage | support, never pressure | rooftop Sun–Wed late, open mic Thu, records night Fri |
| Nia Okafor, PhD candidate (and the landlord's daughter) | Knowledge | wit early, then challenge from Rank 4, then support at Rank 8 | library weekday afternoons, dumplings Wed, laundromat Sun |
| Marcus Bell, gym regular and single dad | Fitness | jokes early, then being called out, then support at Rank 8 | gym Mon/Wed/Fri mornings, open gym Tue/Thu evenings, courts Sat |
| June Whitaker, retired botanist in 2B | Creativity | patience early, then honesty about her memory from Rank 6 | garden Mon/Wed/Sat mornings, tea Tue/Thu afternoons; never evenings |

### Year in review

It shows money earned and spent by category, final stat ranks, everyone's rank (with an ending line for anyone at Rank 10), where the time went, the most-done activities, slots lost to the phone, holidays attended, and the moments attended or missed. A one-line verdict sums up the year based on where most of the time went.

## Not in this version

- **Health and energy:** cut on purpose, as the doc says.
- **Romance:** not a separate system. Scenes are written so they can read as close friendship or something more.
- **A desktop wrapper (Electron or Tauri):** still optional, for later.
