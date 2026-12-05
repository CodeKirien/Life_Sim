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
| Apartment 2B | `apt2b-day.webp`, `apt2b-evening.webp`, `apt2b-night.webp` | June's place. Plants everywhere and a kettle always on. |
| Juniper Café | `cafe-day.webp`, `cafe-evening.webp`, `cafe-night.webp` | Brick walls, mismatched mugs, the best cinnamon rolls on the block. |
| Larkspur Square | `larkspur-day.webp`, `larkspur-evening.webp`, `larkspur-night.webp` | Market stalls on weekends, little shops all week, a laundromat that never closes. |
| Community Garden | `garden-day.webp`, `garden-evening.webp`, `garden-night.webp` | Raised beds, a tool shed, and plot 14 with the strange purple tomatoes. |
| Eastside Library | `library-day.webp`, `library-evening.webp`, `library-night.webp` | A radiator that ticks, a window table, a lot of quiet. |
| Harbor College | `college-day.webp`, `college-evening.webp`, `college-night.webp` | Brick buildings, a quad, and night classes for people with day jobs. |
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

## Character sprites: 8 people × 6 expressions (48 files)

Each folder holds `neutral`, `happy`, `sad`, `angry`, `surprised` and `blush`, as `.webp` or `.png` (the game checks `.webp` first). Seven of the eight are done (December 2026), fitted from the sprite packs in the Life Sim Drive folder. Only June is still on her placeholder: none of the packs has anyone near 74.

The finished sprites are 950×1075, framed waist-up with the eyes 380 px from the top and the faces scaled to match. If you swap one in, keep that framing so people stand at the same size.

| Person | Folder | Look (from the sprite) | Source |
| --- | --- | --- | --- |
| Rosa Delgado | `game/images/sprites/rosa/` | Late 20s. Blonde bob, pink cami, denim shorts. | spr2 pack: body 1 with the face overlays |
| Theo Park | `game/images/sprites/theo/` | Mid 20s. Messy dark hair, grey overshirt over a white tee, backpack strap. | Slice of Life pack: Haru's expression busts |
| Nia Okafor | `game/images/sprites/nia/` | Late 20s. Big natural curls, black bodysuit, olive cargo pants. | spr4 pack: body 1 with the face overlays |
| Marcus Bell | `game/images/sprites/marcus/` | Early 30s. Wavy brown hair, glasses, black turtleneck, long coat, ring on a chain. | Slice of Life pack: Ryo's expression busts |
| June Whitaker | `game/images/sprites/june/` | Seventy-four. Still the placeholder. | none yet |
| Kai Moreno | `game/images/sprites/kai/` | Late 20s. Long crimson hair, tan skin, choker, purple plaid crop shirt, black skirt, fishnets. | NekoPix "Gothic Girl" |
| Elena Voss | `game/images/sprites/elena/` | Late 20s. Wild red hair over her eyes, ear piercings, grey turtleneck under a black crop top. | Maihi by AR_0, "casual" outfit |
| Jordan Hale | `game/images/sprites/jordan/` | Mid 20s. Short blonde curls, sleeveless black turtleneck, red camera-bag strap. | spr3 pack, folder 2: body 10 with the face overlays |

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

Not used: spr1 (red bob), the summer sprite, Nina, Sora, Mira and Kaede from the Slice of Life pack, KURO (non-commercial only), and the SCHOOL series (school uniforms; this cast is adults). They're still in Drive if someone new joins the cast.

Their colors (used for name tags and highlights): Rosa orange, Theo mint, Nia yellow, Marcus periwinkle, June lavender, Kai pink, Elena lime, Jordan sky blue. Matching an outfit accent to the color helps.

## Key art (CGs): optional, 21 files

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

To add a CG anywhere else, put `$ ls_cg('some-id')` in a scene in `game/story/` and `game/images/cg/some-id.webp` in the folder. `$ ls_cg(None)` hides it again. A CG whose file is missing is skipped.

## The city map: optional

`game/images/map/city-day.webp`, `city-evening.webp`, `city-night.webp`, or a single `city.webp`. The location pins sit on top at the positions in `game/lifesim/data/locations.py` (`x` and `y`, in percent of the map's width and height), so an illustrated map should either follow the placeholder's layout or have those numbers adjusted to match it.

## Free and cheap sources

- Backgrounds: free visual novel background packs on itch.io (search "visual novel backgrounds", filter by free and check the license allows commercial use). Photos run through a painterly filter also work.
- Sprites: character creator tools and free sprite packs on itch.io. Check each license, and credit the artists in the itch.io page.
