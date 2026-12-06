# Art list

Every image the game looks for, and where to put it. The game runs fine without any of them: anything missing gets a drawn placeholder (a colored backdrop for places, a simple bust for people). Drop a file into its slot and restart the game (Shift+R reloads it while developing). No code changes.

Each placeholder background shows the exact file it's waiting for in its top-right corner.

## Formats and sizes

| Kind | Folder | Format | Size |
| --- | --- | --- | --- |
| Backgrounds | `game/images/bg/` | `.webp` (JPEG quality is fine) | 1920×1080 |
| Character sprites | `game/images/sprites/<person>/` | `.webp` or `.png` with a transparent background | any size; they're scaled to stand about 860 px tall (on a 1080 px screen). About 760×1400 or taller works well. |
| Key art (CGs) | `game/images/cg/` | `.webp` (or `.png`, `.jpg`) | 1920×1080 |
| City map | `game/images/map/` | `.webp` | 1300×940 (it's scaled to fit that box) |

- **Sprites** are drawn bottom-aligned, so crop them at the waist or hips with the body touching the bottom edge. Leave a little space above the head. Keep every expression of one person the same size and position, so they don't jump when the expression changes.
- **Backgrounds** sit behind the dialogue box (bottom quarter) and the action panel on the right of location screens, so keep the interesting parts in the upper left and middle.
- **Fallbacks:** a background can be one file, `<location>.webp`, used at every time of day. A person can start with just `neutral.png`: it's used for every expression until the others exist. The map can be one `city.webp`.

## Backgrounds: 20 places × 3 times of day (60 files)

`day` covers Morning and Afternoon. `evening` is sunset into dusk. `night` is Late Night.

| Location | Files | Look |
| --- | --- | --- |
| Apartment 4B | `home-day.webp`, `home-evening.webp`, `home-night.webp` | Small, faces the river, still smells like someone else's candles. |
| The Rooftop | `rooftop-day.webp`, `rooftop-evening.webp`, `rooftop-night.webp` | A sticky door, a bucket to sit on, and the whole skyline. |
| Juniper Café | `cafe-day.webp`, `cafe-evening.webp`, `cafe-night.webp` | Brick walls, mismatched mugs, the best cinnamon rolls on the block. |
| Larkspur Square | `larkspur-day.webp`, `larkspur-evening.webp`, `larkspur-night.webp` | Market stalls on weekends, little shops all week, a laundromat that never closes. |
| Community Garden | `garden-day.webp`, `garden-evening.webp`, `garden-night.webp` | Raised beds, a tool shed, and plot 14 with the strange purple tomatoes. |
| Eastside Library | `library-day.webp`, `library-evening.webp`, `library-night.webp` | A radiator that ticks, a window table, a lot of quiet. |
| Harbor College | `college-day.webp`, `college-evening.webp`, `college-night.webp` | Brick buildings, a quad, and night classes for people with day jobs. |
| Harbor University | `university-day.webp`, `university-evening.webp`, `university-night.webp` | A domed hall, a lawn nobody is allowed on, and lectures anyone can walk into. |
| Ironside Gym | `gym-day.webp`, `gym-evening.webp`, `gym-night.webp` | Chalk, clanking plates, and a guy in a knee brace coaching strangers. |
| Dellwood Courts | `dellwood-day.webp`, `dellwood-evening.webp`, `dellwood-night.webp` | Outdoor courts, a public pool, a rec center, and a bouldering gym. |
| Hollins Park | `park-day.webp`, `park-evening.webp`, `park-night.webp` | A fountain, a pond, a rink in winter, cherry trees in spring. |
| Riverside Path | `river-day.webp`, `river-evening.webp`, `river-night.webp` | A long path by the water. Smells like rain and diesel. |
| Gull Point Beach | `beach-day.webp`, `beach-evening.webp`, `beach-night.webp` | Where the river meets the bay. Bonfires on summer nights. |
| Old Harbor District | `oldharbor-day.webp`, `oldharbor-evening.webp`, `oldharbor-night.webp` | Cobblestones, old warehouses turned into studios, and the best light for photos. |
| Harbor City Museum | `museum-day.webp`, `museum-evening.webp`, `museum-night.webp` | Maps from before the harbor was filled in. |
| The Lantern | `lantern-day.webp`, `lantern-evening.webp`, `lantern-night.webp` | A bar with a tiny stage. Open mic on Thursdays. |
| Night Market Row | `nightmarket-day.webp`, `nightmarket-evening.webp`, `nightmarket-night.webp` | Food stalls, karaoke upstairs, dumplings until 2am. |
| Spin Cycle Records | `records-day.webp`, `records-evening.webp`, `records-night.webp` | Crates of vinyl and a listening booth that fits two. |
| Starlite Diner | `diner-day.webp`, `diner-evening.webp`, `diner-night.webp` | Open 24 hours. Chrome, neon, pie, and night-shift workers. |
| Downtown | `downtown-day.webp`, `downtown-evening.webp`, `downtown-night.webp` | Office towers, a mall, a big grocery store, and the civic center. |

## Character sprites: 20 people × 6 expressions (120 files)

Each folder holds `neutral`, `happy`, `sad`, `angry`, `surprised` and `blush`, as `.webp` or `.png` (the game checks `.webp` first). All twenty are done (December 2026), fitted from the sprite packs in the Life Sim Drive folder.

The finished sprites are 950×1075, framed waist-up with the eyes 380 px from the top and the faces scaled to match. If you swap one in, keep that framing so people stand at the same size.

| Person | Folder | Look (from the sprite) | Source |
| --- | --- | --- | --- |
| Rosa Delgado | `game/images/sprites/rosa/` | Late 20s. Blonde bob, pink cami, denim shorts. | spr2 pack: body 1 with the face overlays |
| Theo Park | `game/images/sprites/theo/` | Mid 20s. Messy dark hair, grey overshirt over a white tee, backpack strap. | Slice of Life pack: Haru's expression busts |
| Nia Okafor | `game/images/sprites/nia/` | Late 20s. Big natural curls, black bodysuit, olive cargo pants. | spr4 pack: body 1 with the face overlays |
| Marcus Bell | `game/images/sprites/marcus/` | Early 30s. Wavy brown hair, glasses, black turtleneck, long coat, ring on a chain. | Slice of Life pack: Ryo's expression busts |
| Kai Moreno | `game/images/sprites/kai/` | Late 20s. Long crimson hair, tan skin, choker, purple plaid crop shirt, black skirt, fishnets. | NekoPix "Gothic Girl" |
| Elena Voss | `game/images/sprites/elena/` | Late 20s. Wild red hair over her eyes, ear piercings, grey turtleneck under a black crop top. | Maihi by AR_0, "casual" outfit |
| Jordan Hale | `game/images/sprites/jordan/` | Mid 20s. Short blonde curls, sleeveless black turtleneck, red camera-bag strap. | spr3 pack, folder 2: body 10 with the face overlays |
| Ash Moreau | `game/images/sprites/ash/` | 22. Short silver-blue hair with a clip, blue eyes, brown hoodie. | SCHOOL series: boy4 PSD, casual outfit |
| Wren Ashby | `game/images/sprites/wren/` | 24. Black hair in a bun, green glasses, cardigan. | SCHOOL series: girl2 PSD, casual outfit |
| Han Tran | `game/images/sprites/han/` | 22. Pale blue hair, beauty mark, basketball jersey over a white shirt. | SCHOOL series: huunhan PSD, basketball jersey |
| Lan Nguyen | `game/images/sprites/lan/` | 21. Black hair fading to blue, cat-print shirt. | SCHOOL series: lanchi PSD, casual outfit with the cat print |
| Minh Le | `game/images/sprites/minh/` | 22. Dark hair with green-yellow tips, oversized hoodie. | SCHOOL series: minhhieu PSD, jacket |
| Bao Pham | `game/images/sprites/bao/` | 21. Peach-orange hair, tan skin, red open jacket. | SCHOOL series: uybach PSD, casual outfit |
| Vic Castellano | `game/images/sprites/vic/` | 27. Red bob, black tee, high-waisted black jeans. | spr1 pack: body 1 with the face overlays |
| Ezra Vance | `game/images/sprites/ezra/` | 30. Black hair, violet eyes, black turtleneck, long dark coat, amethyst pendant. | KURO by the KURO artist (non-commercial only, see below) |
| Vera Kessler | `game/images/sprites/vera/` | 31. Long dark violet hair, white shirt, black blazer, earrings. | Slice of Life pack: Kaede's expression busts |
| Mika Sato | `game/images/sprites/mika/` | 24. Long pink hair with a black bow, crop top, pink-and-white jacket. | Slice of Life pack: Mira's expression busts |
| Nora Bell | `game/images/sprites/nora/` | 26. Long light brown hair with a braid, cream off-shoulder sweater. | Slice of Life pack: Nina's expression busts |
| Sasha Volkova | `game/images/sprites/sasha/` | 25. Long silver hair, headphones, white tank, black jacket. | Slice of Life pack: Sora's expression busts |
| Luna Reyes | `game/images/sprites/luna/` | 24. Wavy black-purple hair, teal eyes, pink tee. | The summer sprite (summer_main and summer_1 to 8) |

Which source image became which expression:

| Person | neutral | happy | sad | angry | surprised | blush |
| --- | --- | --- | --- | --- | --- | --- |
| Rosa | face smile1 | face happy | face sad1 | face angry1 | face confused1 | face smile3 |
| Theo | Haru_Netural | Haru_Smiling | Haru_Sad | Haru_Annoyed | Haru_Surprised | Haru_Flustered |
| Nia | face smile1 | face happy1 | face sad1 | face angry1 | face confused | face happy2 |
| Marcus | Ryo_Netural | Ryo_Smiling | Ryo_Sad | Ryo_Angry | Ryo_Shocked | Ryo_Flustered |
| Kai | silence | smile | sad | angry | scared | blush |
| Elena | happy brows, neutral mouth | happy brows, grin | sad brows, sad mouth | angry brows, angry mouth | happy brows, "o" mouth | sad brows, smile, blush marks |
| Jordan | face smile7 | face smile10 | face sad3 | face angry4 | face sus1 | face smile9 |
| Ash, Wren, Han, Lan, Minh, Bao | PSD: neutral mouth, eyes, brows | PSD: smile or grin | PSD: sad mouth and brows | PSD: angry mouth and brows | PSD: open mouth | PSD: smile + a drawn blush |
| Vic | face smile1 | face happy1 | face worried1 | face angry1 | face confused1 | face happy2 + drawn blush |
| Ezra | KURO-4 | KURO-1 | KURO-3 | KURO-2 | KURO-3 | KURO-4 + drawn blush |
| Vera | Kaede_Neutral | Kaede_Smiling | Kaede_Sad | Kaede_Angry | Kaede_Surprised | Kaede_Flustered |
| Mika | Mira_Neutral | Mira_Smiling | Mira_Sad | Mira_Annoyed | Mira_Surprised | Mira_Flustered |
| Nora | Nina_Neutral | Nina_Smiling | Nina_Sad | Nina_Annoyed | Nina_Surprised | Nina_Flustered |
| Sasha | Sora_Neutral | Sora_Smiling | Sora_Sad | Sora_Angry | Sora_Shocked | Sora_Flustered (gray backgrounds removed) |
| Luna | summer_main | summer_6 | summer_4 | summer_5 | summer_7 | summer_3 + drawn blush |

Not used: the SCHOOL series mascot (SCHOOL~MASCOT.psd: it's not a person, and it's too big for the Drive connector), and the second set of spr3 bodies (folder 2's bodies 6-17 are Jordan in other outfits, not a new person). Everything else in the folders is now someone in the cast.

**KURO (Ezra) is licensed for non-commercial use only.** The game is free, so he's fine for now. Before any paid release, crowdfunding or sale, replace Ezra's sprites (or remove him): see DECISIONS.md.

Their colors (used for name tags and highlights): Rosa orange, Theo mint, Nia yellow, Marcus periwinkle, Kai pink, Elena lime, Jordan sky blue. Matching an outfit accent to the color helps. New in this version: Ash #aab8ff, Wren #b5f04a, Han #ffb000, Lan #6f8cff, Minh #e6d34a, Bao #ff7a4a, Vic #ff3b5c, Ezra #9a7aff, Vera #c07ad0, Mika #ff9ad5, Nora #e8c49a, Sasha #d8dce8, Luna #3ad6d0.

## Key art (CGs): optional, 60 files

Full-screen images for the big romance moments. They show over the background while the scene plays. Rating: mature but not explicit. The morning-after images should be the morning after, not the night.

| File | Moment |
| --- | --- |
| `rosa-kiss.webp` | Rosa: the first kiss |
| `rosa-morning.webp` | Rosa: the morning after (nothing explicit) |
| `rosa-rank10.webp` | Rosa: the romance Rank 10 scene, "Juniper, Year One" |
| `theo-kiss.webp` | Theo: the first kiss |
| `theo-morning.webp` | Theo: the morning after (nothing explicit) |
| `theo-rank10.webp` | Theo: the romance Rank 10 scene, "4B" |
| `nia-kiss.webp` | Nia: the first kiss |
| `nia-morning.webp` | Nia: the morning after (nothing explicit) |
| `nia-rank10.webp` | Nia: the romance Rank 10 scene, "Dr. Okafor" |
| `marcus-kiss.webp` | Marcus: the first kiss |
| `marcus-morning.webp` | Marcus: the morning after (nothing explicit) |
| `marcus-rank10.webp` | Marcus: the romance Rank 10 scene, "Coach Bell" |
| `kai-kiss.webp` | Kai: the first kiss |
| `kai-morning.webp` | Kai: the morning after (nothing explicit) |
| `kai-rank10.webp` | Kai: the romance Rank 10 scene, "Twelve Seats" |
| `elena-kiss.webp` | Elena: the first kiss |
| `elena-morning.webp` | Elena: the morning after (nothing explicit) |
| `elena-rank10.webp` | Elena: the romance Rank 10 scene, "Pinning" |
| `jordan-kiss.webp` | Jordan: the first kiss |
| `jordan-morning.webp` | Jordan: the morning after (nothing explicit) |
| `jordan-rank10.webp` | Jordan: the romance Rank 10 scene, "Harbor Light" |
| `ash-kiss.webp` | Ash: the first kiss |
| `ash-morning.webp` | Ash: the morning after (nothing explicit) |
| `ash-rank10.webp` | Ash: the romance Rank 10 scene, "Your Shadow" |
| `wren-kiss.webp` | Wren: the first kiss |
| `wren-morning.webp` | Wren: the morning after (nothing explicit) |
| `wren-rank10.webp` | Wren: the romance Rank 10 scene, "The Joke" |
| `han-kiss.webp` | Han: the first kiss |
| `han-morning.webp` | Han: the morning after (nothing explicit) |
| `han-rank10.webp` | Han: the romance Rank 10 scene, "Twelve Minutes" |
| `lan-kiss.webp` | Lan: the first kiss |
| `lan-morning.webp` | Lan: the morning after (nothing explicit) |
| `lan-rank10.webp` | Lan: the romance Rank 10 scene, "Strangers" |
| `minh-kiss.webp` | Minh: the first kiss |
| `minh-morning.webp` | Minh: the morning after (nothing explicit) |
| `minh-rank10.webp` | Minh: the romance Rank 10 scene, "Night Shift" |
| `bao-kiss.webp` | Bao: the first kiss |
| `bao-morning.webp` | Bao: the morning after (nothing explicit) |
| `bao-rank10.webp` | Bao: the romance Rank 10 scene, "Curtain" |
| `vic-kiss.webp` | Vic: the first kiss |
| `vic-morning.webp` | Vic: the morning after (nothing explicit) |
| `vic-rank10.webp` | Vic: the romance Rank 10 scene, "Full Speed" |
| `ezra-kiss.webp` | Ezra: the first kiss |
| `ezra-morning.webp` | Ezra: the morning after (nothing explicit) |
| `ezra-rank10.webp` | Ezra: the romance Rank 10 scene, "The Name" |
| `vera-kiss.webp` | Vera: the first kiss |
| `vera-morning.webp` | Vera: the morning after (nothing explicit) |
| `vera-rank10.webp` | Vera: the romance Rank 10 scene, "Above the Laundromat" |
| `mika-kiss.webp` | Mika: the first kiss |
| `mika-morning.webp` | Mika: the morning after (nothing explicit) |
| `mika-rank10.webp` | Mika: the romance Rank 10 scene, "Save Point" |
| `nora-kiss.webp` | Nora: the first kiss |
| `nora-morning.webp` | Nora: the morning after (nothing explicit) |
| `nora-rank10.webp` | Nora: the romance Rank 10 scene, "Spring" |
| `sasha-kiss.webp` | Sasha: the first kiss |
| `sasha-morning.webp` | Sasha: the morning after (nothing explicit) |
| `sasha-rank10.webp` | Sasha: the romance Rank 10 scene, "Quiet" |
| `luna-kiss.webp` | Luna: the first kiss |
| `luna-morning.webp` | Luna: the morning after (nothing explicit) |
| `luna-rank10.webp` | Luna: the romance Rank 10 scene, "The Same Beach" |

To add a CG anywhere else, put `$ ls_cg('some-id')` in a scene in `game/story/` and `game/images/cg/some-id.webp` in the folder. `$ ls_cg(None)` hides it again. A CG whose file is missing is skipped.

## The city map: optional

`game/images/map/city-day.webp`, `city-evening.webp`, `city-night.webp`, or a single `city.webp`, 1300×940. The current ones are drawn by `tools/make_map.py`: a night city from above at an angle, a landmark building on each place's block. Rerun it after changing the layout, with `--pins` to print the pin positions for `game/lifesim/data/locations.py` (`x` and `y`, in percent of the map's width and height). Hand-drawn art can replace them; move the pins to match.

## Free and cheap sources

- Backgrounds: free visual novel background packs on itch.io (search "visual novel backgrounds", filter by free and check the license allows commercial use). Photos run through a painterly filter also work.
- Sprites: character creator tools and free sprite packs on itch.io. Check each license, and credit the artists in the itch.io page.
