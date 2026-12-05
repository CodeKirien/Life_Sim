"""Draws the city map: a night city seen from above at an angle, one landmark per place, in the game's colors.

    python3 tools/make_map.py            # writes game/images/map/city-{day,evening,night}.webp
    python3 tools/make_map.py --pins     # also prints each place's pin position (percent), for locations.py

The layout is a street grid. Each place owns a block and has a landmark drawn at the front of it; the rest of
the blocks get dimmer filler buildings so the landmarks read first. The pin sits where the landmark meets the
street. Everything is drawn at 2x and scaled down.
"""
import math
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageChops

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(ROOT, 'game', 'images', 'map')
W, H = 1300, 940
S = 2  # supersampling

# Streets. Avenues run up and down, streets across; blocks sit between them. Row 4 is the riverfront.
AVES = [40, 215, 385, 555, 725, 895, 1060, 1230]
STS = [95, 245, 395, 540, 685]
ROAD = 24
RIVER_Y = (775, 850)  # the river's banks

# Each place: (column, row) of its block. The landmark stands at the front of that block.
PLACES = {
    'garden': (0, 1), 'larkspur': (1, 0), 'cafe': (1, 1), 'home': (2, 1), 'rooftop': (3, 1),
    'library': (4, 0), 'college': (5, 0), 'university': (5, 1), 'diner': (6, 2), 'nightmarket': (4, 1), 'lantern': (4, 2),
    'records': (3, 2), 'downtown': (6, 1), 'museum': (1, 2), 'oldharbor': (0, 3), 'park': (2, 3),
    'gym': (5, 3), 'dellwood': (6, 3), 'river': (3, 4), 'beach': (0, 4),
}
# Blocks a landmark spreads over (left to right), when one block isn't enough.
SPAN = {'park': 2}

# The palette: the game's inks, pinks, teals and sodium yellows.
P = {
    'night': dict(ground=(26, 20, 40), block=(40, 31, 58), walk=(58, 46, 80), road=(17, 13, 27), line=(92, 70, 110),
                  water=(18, 34, 64), water_hi=(60, 120, 190), grass=(26, 52, 52), tree=(30, 74, 70), tree_hi=(60, 120, 104),
                  sand=(92, 74, 82), lit=0.42, glow=1.0, sky=(255, 90, 165), wall=0.0),
    'evening': dict(ground=(44, 30, 50), block=(64, 44, 70), walk=(86, 62, 92), road=(28, 20, 34), line=(130, 90, 120),
                    water=(40, 52, 96), water_hi=(255, 150, 140), grass=(44, 66, 60), tree=(50, 90, 76), tree_hi=(110, 150, 110),
                    sand=(140, 100, 100), lit=0.25, glow=0.75, sky=(255, 140, 120), wall=0.12),
    'day': dict(ground=(86, 78, 112), block=(112, 102, 140), walk=(140, 130, 166), road=(58, 52, 78), line=(170, 160, 196),
                water=(70, 120, 170), water_hi=(190, 230, 255), grass=(84, 132, 108), tree=(76, 140, 104), tree_hi=(140, 200, 150),
                sand=(214, 190, 170), lit=0.0, glow=0.0, sky=(255, 220, 200), wall=0.35),
}

WARM, PINK, TEAL, SUN, RED, VIOLET = (255, 211, 138), (255, 90, 165), (60, 230, 255), (255, 197, 107), (255, 79, 90), (176, 120, 255)


def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c)


def block_rect(col, row, span=1):
    x0 = AVES[col] + ROAD // 2
    x1 = AVES[col + span] - ROAD // 2
    y0 = STS[row] + ROAD // 2 if row < len(STS) else STS[-1] + ROAD // 2
    y1 = STS[row + 1] - ROAD // 2 if row + 1 < len(STS) else RIVER_Y[0] - 6
    return x0, y0, x1, y1


class Map:
    def __init__(self, tod):
        self.tod = tod
        self.p = P[tod]
        self.rng = random.Random(7)
        self.img = Image.new('RGB', (W * S, H * S), self.p['ground'])
        self.glow = Image.new('RGB', (W * S, H * S), (0, 0, 0))
        self.d = ImageDraw.Draw(self.img)
        self.g = ImageDraw.Draw(self.glow)
        self.items = []  # (sort y, draw function): painter's order, back to front
        self.pins = {}

    # ── primitives, in map pixels ──
    def rect(self, x0, y0, x1, y1, c, glow=None):
        self.d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=c)
        if glow:
            self.g.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=glow)

    def poly(self, pts, c, glow=None):
        q = [(x * S, y * S) for x, y in pts]
        self.d.polygon(q, fill=c)
        if glow:
            self.g.polygon(q, fill=glow)

    def ell(self, x, y, rx, ry, c, glow=None):
        self.d.ellipse([(x - rx) * S, (y - ry) * S, (x + rx) * S, (y + ry) * S], fill=c)
        if glow:
            self.g.ellipse([(x - rx) * S, (y - ry) * S, (x + rx) * S, (y + ry) * S], fill=glow)

    def line(self, pts, c, w=1, glow=None):
        q = [(x * S, y * S) for x, y in pts]
        self.d.line(q, fill=c, width=max(1, int(w * S)))
        if glow:
            self.g.line(q, fill=glow, width=max(1, int(w * S * 3)))

    def light(self, x, y, c, r=2.0, k=1.0):
        """A point light: a bright dot and a soft halo on the glow layer."""
        if self.p['glow'] <= 0:
            return
        self.ell(x, y, r * 0.6, r * 0.6, mix(c, (255, 255, 255), 0.4))
        self.g.ellipse([(x - r * 3) * S, (y - r * 3) * S, (x + r * 3) * S, (y + r * 3) * S], fill=shade(c, 0.55 * k * self.p['glow']))

    # ── a building: a box seen from the front and above ──
    def box(self, x, y, w, d, h, col, roof=None, windows=True, win_colors=(WARM,), lit=None, rows=None, rim=PINK):
        """Footprint (x, y, w, d) on the ground, height h. Draws the front wall and the roof."""
        p = self.p
        front = shade(col, 0.72 + p['wall'])
        top = roof or shade(col, 1.15 + p['wall'] * 0.4)
        fy0, fy1 = y + d - h, y + d
        self.rect(x, fy0, x + w, fy1, front)
        self.rect(x, y - h, x + w, fy0, top)
        # Rim light on the roof's front edge, from the city glow.
        self.line([(x, fy0), (x + w, fy0)], mix(top, rim, 0.45), 1)
        if windows and h >= 16:
            lit = p['lit'] if lit is None else lit
            nrows = rows or max(1, int((h - 8) // 11))
            ncols = max(1, int((w - 6) // 9))
            ww = (w - 6) / float(ncols)
            wh = (h - 8) / float(nrows)
            for r in range(nrows):
                for c in range(ncols):
                    wx = x + 3 + c * ww + ww * 0.22
                    wy = fy0 + 4 + r * wh + wh * 0.2
                    on = self.rng.random() < lit
                    if on:
                        wc = self.rng.choice(win_colors)
                        self.rect(wx, wy, wx + ww * 0.56, wy + wh * 0.5, wc, glow=shade(wc, 0.5 * p['glow']))
                    else:
                        self.rect(wx, wy, wx + ww * 0.56, wy + wh * 0.5, shade(front, 0.7) if p['lit'] else mix(front, (200, 220, 255), 0.25))

    def tree(self, x, y, r=7):
        self.ell(x, y + r * 0.5, r * 1.0, r * 0.45, shade(self.p['ground'], 0.7))
        self.ell(x, y - r * 0.4, r, r, self.p['tree'])
        self.ell(x - r * 0.3, y - r * 0.75, r * 0.45, r * 0.4, self.p['tree_hi'])

    def later(self, y, fn):
        self.items.append((y, len(self.items), fn))

    # ── the city ──
    def ground(self):
        p = self.p
        # Blocks with a sidewalk rim.
        for c in range(len(AVES) - 1):
            for r in range(len(STS)):
                x0, y0, x1, y1 = block_rect(c, r)
                self.rect(x0, y0, x1, y1, p['walk'])
                self.rect(x0 + 4, y0 + 4, x1 - 4, y1 - 4, p['block'])
        # Roads, with faint lane dashes.
        for x in AVES:
            self.rect(x - ROAD / 2, 0, x + ROAD / 2, RIVER_Y[0] - 6, p['road'])
            for yy in range(0, RIVER_Y[0] - 20, 26):
                self.rect(x - 0.8, yy, x + 0.8, yy + 12, p['line'])
        for y in STS:
            self.rect(0, y - ROAD / 2, W, y + ROAD / 2, p['road'])
            for xx in range(0, W, 26):
                self.rect(xx, y - 0.8, xx + 12, y + 0.8, p['line'])
        # Streetlights at the corners.
        for x in AVES:
            for y in STS:
                for dx, dy in ((-1, -1), (1, 1)):
                    self.light(x + dx * (ROAD / 2 + 3), y + dy * (ROAD / 2 + 3), SUN, 1.6, 0.8)
        # The riverbank promenade, the river, and the sea in the bottom-left corner.
        self.rect(0, RIVER_Y[0] - 6, W, RIVER_Y[0] + 4, p['walk'])
        self.rect(0, RIVER_Y[0] + 4, W, RIVER_Y[1], p['water'])
        self.rect(0, RIVER_Y[1], W, H, p['ground'])
        self.rect(0, RIVER_Y[1], W, RIVER_Y[1] + 8, p['walk'])
        # Light on the water: short shimmering streaks.
        rng = random.Random(3)
        for i in range(140):
            x = rng.uniform(0, W)
            y = rng.uniform(RIVER_Y[0] + 10, RIVER_Y[1] - 6)
            c = rng.choice([p['water_hi'], PINK, SUN]) if p['glow'] else p['water_hi']
            self.line([(x, y), (x + rng.uniform(6, 18), y)], mix(p['water'], c, 0.45), 1, glow=shade(c, 0.18 * p['glow']) if p['glow'] else None)
        # The far bank: low silhouettes.
        for i in range(40):
            x = i * 34 + rng.uniform(-6, 6)
            h = rng.uniform(10, 34)
            self.rect(x, RIVER_Y[1] + 8, x + rng.uniform(18, 30), RIVER_Y[1] + 8 + h, shade(p['block'], 0.8))
            if p['glow'] and rng.random() < 0.6:
                self.light(x + 10, RIVER_Y[1] + 14 + rng.uniform(0, h - 8), rng.choice([WARM, PINK, TEAL]), 1.1, 0.6)
        # A bridge over the river.
        bx = AVES[5]
        self.rect(bx - 16, RIVER_Y[0] - 6, bx + 16, RIVER_Y[1] + 8, shade(p['road'], 1.4))
        for yy in range(int(RIVER_Y[0]), int(RIVER_Y[1]), 14):
            self.light(bx - 17, yy, SUN, 1.2, 0.7)
            self.light(bx + 17, yy, SUN, 1.2, 0.7)

    def fillers(self, taken):
        """Ordinary buildings on every block that isn't a landmark's."""
        rng = random.Random(11)
        p = self.p
        # The strip above the first street, cut off by the map's top edge.
        for c in range(len(AVES) - 1):
            x0, x1 = AVES[c] + ROAD // 2, AVES[c + 1] - ROAD // 2
            self.rect(x0, 0, x1, STS[0] - ROAD // 2, p['walk'])
            self.rect(x0 + 4, 0, x1 - 4, STS[0] - ROAD // 2 - 4, p['block'])
            self.lot(x0 + 8, 6, x1 - 8, STS[0] - ROAD // 2 - 8, rng, dim=0.7)
        kinds = {}
        for c in range(len(AVES) - 1):
            for r in range(len(STS)):
                if (c, r) in taken:
                    continue
                x0, y0, x1, y1 = block_rect(c, r)
                k = rng.random()
                if k < 0.18 and r < 4:
                    self.green(x0, y0, x1, y1, rng)
                elif k < 0.32:
                    self.parking(x0, y0, x1, y1, rng)
                    self.lot(x0 + 8, y0 + 8, x1 - 8, (y0 + y1) / 2 - 6, rng, dim=0.75)
                else:
                    self.lot(x0 + 8, y0 + 8, x1 - 8, y1 - 8, rng, dim=0.8)

    def green(self, x0, y0, x1, y1, rng):
        p = self.p
        self.later(0, lambda: self.rect(x0 + 6, y0 + 6, x1 - 6, y1 - 6, p['grass']))
        for k in range(10):
            tx, ty = rng.uniform(x0 + 14, x1 - 14), rng.uniform(y0 + 18, y1 - 10)
            self.later(ty, lambda tx=tx, ty=ty, r=rng.uniform(6, 9): self.tree(tx, ty, r))

    def parking(self, x0, y0, x1, y1, rng):
        p = self.p
        ym = (y0 + y1) / 2

        def draw():
            self.rect(x0 + 6, ym, x1 - 6, y1 - 6, shade(p['road'], 1.5))
            for x in range(int(x0 + 12), int(x1 - 12), 14):
                self.line([(x, ym + 6), (x, ym + 20)], p['line'], 1)
                if rng.random() < 0.5:
                    c = rng.choice([(150, 60, 80), (60, 110, 150), (200, 200, 210), (90, 80, 120)])
                    self.rect(x + 3, ym + 8, x + 11, ym + 18, shade(c, 0.8))
            self.light(x0 + 16, y1 - 14, SUN, 1.6)
            self.light(x1 - 16, y1 - 14, SUN, 1.6)
        self.later(0, draw)

    def lot(self, x0, y0, x1, y1, rng, tall=False, dim=0.85):
        """Fill an area with a few buildings in two rows, back row first."""
        p = self.p
        rows = 2 if y1 - y0 > 90 else 1
        rh = (y1 - y0) / float(rows)
        for r in range(rows):
            x = x0
            while x < x1 - 20:
                w = min(rng.uniform(26, 52), x1 - x)
                d = rh - rng.uniform(4, 12)
                h = rng.uniform(40, 110) if tall else rng.uniform(16, 46)
                col = shade(rng.choice([(96, 76, 118), (84, 70, 110), (110, 80, 112), (76, 74, 112)]), dim)
                yy = y0 + r * rh
                dd = d * 0.5
                # The footprint is the front half of the row; taller buildings rise over whatever is behind them.
                self.later(yy + d, lambda x=x, y=yy + d - dd, w=w, dd=dd, h=h, col=col: self.box(x, y, w - 4, dd, h, col, lit=p['lit'] * 0.7))
                x += w
            # trees along the front
            for tx in range(int(x0 + 8), int(x1), 34):
                if rng.random() < 0.35:
                    self.later(y0 + (r + 1) * rh, lambda tx=tx, ty=y0 + (r + 1) * rh - 2: self.tree(tx, ty, 5))

    # ── landmarks: each returns the pin point (front centre, at street level) ──
    def landmark(self, pid, x0, y0, x1, y1):
        p = self.p
        cx = (x0 + x1) / 2.0
        fy = y1 - 6  # front of the block
        rng = random.Random(hash(pid) & 0xffff)
        L = self.later

        def bld(x, y, w, d, h, col, **kw):
            L(y + d, lambda: self.box(x, y, w, d, h, col, **kw))

        def sign(x, y, w, c, k=1.0):
            L(9999, lambda: (self.rect(x - w / 2, y - 3, x + w / 2, y + 3, mix(c, (255, 255, 255), 0.25)),
                             self.g.rectangle([(x - w / 2 - 6) * S, (y - 8) * S, (x + w / 2 + 6) * S, (y + 8) * S], fill=shade(c, 0.6 * p['glow'] * k)) if p['glow'] else None))

        if pid == 'home':
            bld(cx - 50, y0 + 70, 100, 50, 92, (124, 88, 112), win_colors=(WARM, WARM, PINK), lit=max(p['lit'], 0.0) + (0.2 if p['lit'] else 0))
            L(9998, lambda: self.light(cx + 18, fy - 40, PINK, 2.4))  # your window
            self.lot(x0 + 6, y0 + 6, cx - 56, y1 - 10, rng, dim=0.7)
        elif pid == 'rooftop':
            bld(cx - 46, y0 + 72, 92, 46, 112, (98, 84, 124))
            # string lights across the roof
            def lights():
                top = y0 + 72 - 112
                for i in range(12):
                    t = i / 11.0
                    self.light(cx - 44 + 88 * t, top + 10 + math.sin(t * math.pi) * 6, rng.choice([SUN, PINK, TEAL]), 1.6)
                for i in range(12):
                    t = i / 11.0
                    self.light(cx - 44 + 88 * t, top + 28 + math.sin(t * math.pi) * 6, rng.choice([SUN, PINK]), 1.4)
            L(9998, lights)
        elif pid == 'cafe':
            bld(cx - 42, y0 + 70, 84, 40, 38, (150, 110, 96), win_colors=(WARM,), lit=0.8 if p['lit'] else 0)
            def awning():
                y = fy - 22
                for i in range(8):
                    c = (60, 200, 200) if i % 2 == 0 else (240, 230, 210)
                    self.poly([(cx - 44 + i * 11, y), (cx - 33 + i * 11, y), (cx - 33 + i * 11, y + 7), (cx - 44 + i * 11, y + 7)], shade(c, 0.85 if p['lit'] else 1))
                self.light(cx - 30, fy - 6, WARM, 1.6)
                self.light(cx + 30, fy - 6, WARM, 1.6)
            L(9997, awning)
            sign(cx, y0 + 70 - 38 + 40 - 30, 34, TEAL)
            for tx in (x0 + 16, x1 - 16):
                L(fy, lambda tx=tx: self.tree(tx, fy - 4, 7))
        elif pid == 'larkspur':
            def plaza():
                self.ell(cx, (y0 + y1) / 2 + 6, 62, 40, p['walk'])
                self.ell(cx, (y0 + y1) / 2 + 6, 20, 13, shade(p['water'], 1.3))
                self.ell(cx, (y0 + y1) / 2 + 2, 5, 4, p['water_hi'], glow=shade(TEAL, 0.4 * p['glow']) if p['glow'] else None)
                for a in range(0, 360, 30):
                    self.light(cx + math.cos(math.radians(a)) * 56, (y0 + y1) / 2 + 6 + math.sin(math.radians(a)) * 36, SUN, 1.5)
            L(0, plaza)
            for i in range(9):
                a = i / 9.0 * math.pi * 2
                tx, ty = cx + math.cos(a) * 86, (y0 + y1) / 2 + 8 + math.sin(a) * 50
                if x0 + 8 < tx < x1 - 8 and y0 + 12 < ty < y1:
                    L(ty, lambda tx=tx, ty=ty: self.tree(tx, ty, 8))
        elif pid == 'garden':
            def plots():
                for r in range(3):
                    for c in range(3):
                        x = x0 + 22 + c * 44
                        y = y0 + 34 + r * 30
                        self.rect(x, y, x + 34, y + 20, (70, 52, 50))
                        for k in range(4):
                            self.ell(x + 5 + k * 8, y + 10, 3.4, 3, p['tree_hi'])
            L(0, plots)
            bld(x1 - 40, y1 - 46, 28, 22, 20, (120, 96, 80), windows=False)
            L(9998, lambda: self.light(x1 - 26, y1 - 30, WARM, 1.6))
        elif pid == 'library':
            bld(cx - 66, y0 + 56, 132, 54, 52, (128, 112, 140), windows=False)
            def columns():
                for i in range(7):
                    x = cx - 56 + i * 18.5
                    self.rect(x, fy - 46, x + 6, fy - 4, shade((230, 220, 240), 0.8 if p['lit'] else 1))
                    if p['glow']:
                        self.rect(x + 7, fy - 40, x + 12, fy - 8, WARM, glow=shade(WARM, 0.35 * p['glow']))
                self.poly([(cx - 70, fy - 52), (cx + 70, fy - 52), (cx, fy - 70)], (150, 132, 160))
            L(9997, columns)
        elif pid == 'college':
            bld(x0 + 10, y0 + 24, 66, 40, 46, (120, 82, 86))
            bld(x1 - 76, y0 + 24, 66, 40, 46, (120, 82, 86))
            bld(cx - 11, y0 + 56, 22, 22, 86, (140, 100, 96), windows=False)
            L(9998, lambda: (self.ell(cx, fy - 76, 6, 6, (240, 230, 200), glow=shade(WARM, 0.6 * p['glow']) if p['glow'] else None)))
            def quad():
                self.rect(x0 + 14, y1 - 36, x1 - 14, y1 - 10, p['grass'])
            L(0, quad)
        elif pid == 'university':
            # A domed main hall between two wings, with a lawn and lamps in front.
            bld(x0 + 6, y0 + 40, 40, 40, 44, (120, 108, 150), win_colors=(WARM,))
            bld(x1 - 46, y0 + 40, 40, 40, 44, (120, 108, 150), win_colors=(WARM,))
            bld(cx - 36, y0 + 36, 72, 44, 54, (146, 134, 172), windows=False)

            def hall():
                top = y0 + 36 - 54
                self.ell(cx, top + 4, 22, 18, (176, 170, 206))
                self.ell(cx - 6, top - 2, 8, 6, (214, 210, 236))
                self.rect(cx - 2, top - 24, cx + 2, top - 12, (214, 210, 236))
                self.light(cx, top - 26, SUN, 1.8, 1.1)
                fy0 = y0 + 36 + 44 - 54
                for i in range(5):
                    x = cx - 30 + i * 14
                    self.rect(x, fy0 + 8, x + 5, fy0 + 52, (226, 220, 240) if not p['lit'] else (184, 176, 206))
                    if p['glow']:
                        self.rect(x + 6, fy0 + 14, x + 11, fy0 + 48, WARM, glow=shade(WARM, 0.35 * p['glow']))
            L(y0 + 81, hall)

            def lawn():
                self.rect(x0 + 10, y0 + 86, x1 - 10, y1 - 8, p['grass'])
                self.line([(cx, y0 + 86), (cx, y1 - 8)], p['walk'], 5)
                self.line([(x0 + 12, y1 - 12), (x1 - 12, y1 - 12)], p['walk'], 3)
                for x in (x0 + 18, x1 - 18):
                    self.light(x, y0 + 96, SUN, 1.6)
            L(0, lawn)
            for tx in (x0 + 34, x1 - 34):
                L(y1 - 14, lambda tx=tx: self.tree(tx, y1 - 18, 7))
        elif pid == 'diner':
            bld(cx - 50, y0 + 74, 100, 40, 30, (170, 176, 196), win_colors=(WARM, TEAL), lit=0.9 if p['lit'] else 0, rim=TEAL)
            sign(cx, fy - 44, 60, PINK, 1.3)
            L(9999, lambda: self.light(cx + 38, fy - 52, SUN, 2.6, 1.2))
            self.lot(x0 + 6, y0 + 6, x1 - 6, y0 + 60, rng, dim=0.7)
        elif pid == 'nightmarket':
            def stalls():
                for r in range(2):
                    for c in range(4):
                        x = x0 + 18 + c * 36
                        y = y0 + 52 + r * 46
                        col = [RED, SUN, TEAL, VIOLET][(r + c) % 4]
                        self.rect(x, y, x + 28, y + 16, shade(p['block'], 1.2))
                        self.poly([(x - 3, y), (x + 31, y), (x + 14, y - 12)], shade(col, 0.7 if p['lit'] else 0.9))
                for r in range(3):
                    y = y0 + 36 + r * 40
                    for i in range(10):
                        self.light(x0 + 14 + i * 15, y + math.sin(i) * 2, RED if i % 2 else SUN, 1.6)
            L(y1 - 4, stalls)
        elif pid == 'lantern':
            bld(cx - 44, y0 + 70, 88, 40, 48, (92, 52, 64), win_colors=(RED, WARM))
            L(9998, lambda: [self.light(cx - 30 + i * 20, fy - 8, RED, 2.4, 1.2) for i in range(4)])
            sign(cx, fy - 54, 40, RED, 1.2)
            self.lot(x0 + 6, y0 + 6, x1 - 6, y0 + 58, rng, dim=0.7)
        elif pid == 'records':
            bld(cx - 36, y0 + 74, 72, 36, 36, (78, 66, 110), win_colors=(VIOLET, PINK), lit=0.6 if p['lit'] else 0, rim=VIOLET)
            def disc():
                self.ell(cx, fy - 46, 11, 11, (20, 16, 26), glow=shade(VIOLET, 0.7 * p['glow']) if p['glow'] else None)
                self.ell(cx, fy - 46, 3, 3, VIOLET)
            L(9999, disc)
            self.lot(x0 + 6, y0 + 6, x1 - 6, y0 + 62, rng, dim=0.7)
        elif pid == 'downtown':
            for (dx, w, h, c) in ((-58, 40, 150, (70, 80, 130)), (-14, 46, 200, (86, 92, 150)), (36, 38, 130, (96, 80, 140))):
                bld(cx + dx, y0 + 70 + (0 if h > 160 else 10), w, 36, h, c, win_colors=(TEAL, WARM, (200, 220, 255)), lit=p['lit'] + 0.1 if p['lit'] else 0, rim=TEAL)
            L(9999, lambda: self.light(cx + 9, y0 + 70 - 200 + 2, RED, 2.2, 1.2))
        elif pid == 'museum':
            bld(cx - 66, y0 + 60, 132, 50, 44, (150, 140, 160), windows=False)
            def front():
                for i in range(6):
                    x = cx - 54 + i * 22
                    self.rect(x, fy - 40, x + 8, fy - 4, (226, 220, 236) if not p['lit'] else (170, 160, 190))
                self.poly([(cx - 70, fy - 44), (cx + 70, fy - 44), (cx, fy - 64)], (170, 160, 186))
                if p['glow']:
                    for i in range(6):
                        self.g.ellipse([(cx - 54 + i * 22 - 6) * S, (fy - 14) * S, (cx - 54 + i * 22 + 14) * S, (fy + 4) * S], fill=shade(TEAL, 0.35 * p['glow']))
            L(9997, front)
        elif pid == 'oldharbor':
            for i, c in enumerate([(110, 74, 70), (96, 80, 92)]):
                x = x0 + 10 + i * 70
                bld(x, y0 + 40, 62, 50, 40, c, windows=False)
                def saw(x=x):
                    for k in range(4):
                        self.poly([(x + k * 15.5, y0 + 40 - 40), (x + k * 15.5 + 15.5, y0 + 40 - 40), (x + k * 15.5 + 15.5, y0 + 40 - 52)], (140, 110, 120))
                L(y0 + 91, saw)
            def boxes():
                for k in range(6):
                    col = [RED, TEAL, SUN, VIOLET][k % 4]
                    self.rect(x0 + 16 + k * 22, y1 - 28, x0 + 34 + k * 22, y1 - 16, shade(col, 0.55))
            L(y1 - 10, boxes)
            L(9998, lambda: [self.light(x0 + 20 + k * 30, y0 + 102, SUN, 1.6) for k in range(5)])
        elif pid == 'park':
            def lawn():
                self.rect(x0 + 6, y0 + 6, x1 - 6, y1 - 6, p['grass'])
                self.line([(x0 + 10, y1 - 20), (cx, (y0 + y1) / 2), (x1 - 10, y0 + 24)], p['walk'], 4)
                self.line([(x0 + 20, y0 + 20), (x1 - 30, y1 - 14)], p['walk'], 4)
                self.ell(cx + 40, (y0 + y1) / 2 + 12, 34, 16, shade(p['water'], 1.2))
                for k in range(8):
                    self.light(x0 + 30 + k * 38, y0 + 30 + (k % 3) * 34, SUN, 1.5)
            L(0, lawn)
            for k in range(26):
                tx = rng.uniform(x0 + 14, x1 - 14)
                ty = rng.uniform(y0 + 20, y1 - 10)
                if abs(tx - (cx + 40)) < 44 and abs(ty - ((y0 + y1) / 2 + 12)) < 26:
                    continue
                L(ty, lambda tx=tx, ty=ty: self.tree(tx, ty, rng.uniform(7, 10)))
        elif pid == 'gym':
            bld(cx - 52, y0 + 66, 104, 44, 42, (80, 96, 120), win_colors=(TEAL, (200, 240, 255)), lit=0.85 if p['lit'] else 0, rows=2, rim=TEAL)
            sign(cx, fy - 50, 50, TEAL, 1.1)
            self.lot(x0 + 6, y0 + 6, x1 - 6, y0 + 50, rng, dim=0.7)
        elif pid == 'dellwood':
            def court():
                x, y, w, h = x0 + 18, y0 + 26, x1 - x0 - 36, y1 - y0 - 46
                self.rect(x - 4, y - 4, x + w + 4, y + h + 4, shade(p['walk'], 0.9))
                self.rect(x, y, x + w, y + h, (150, 82, 70) if not p['lit'] else (112, 62, 64))
                lc = (240, 230, 220)
                self.line([(x + w / 2, y), (x + w / 2, y + h)], lc, 1)
                self.d.ellipse([(x + w / 2 - 12) * S, (y + h / 2 - 12) * S, (x + w / 2 + 12) * S, (y + h / 2 + 12) * S], outline=lc, width=S)
                self.d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], outline=lc, width=S)
                if p['glow']:
                    self.g.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=shade(WARM, 0.18 * p['glow']))
                for fx in (x - 6, x + w + 6):
                    for fy_ in (y - 6, y + h + 6):
                        self.light(fx, fy_, (230, 240, 255), 2.6, 1.0)
            L(0, court)
        elif pid == 'river':
            def path():
                for k in range(14):
                    x = x0 - 40 + k * 22
                    self.light(x, RIVER_Y[0] - 2, SUN, 1.5)
                for k in range(4):
                    x = x0 + 10 + k * 40
                    self.rect(x, RIVER_Y[0] - 16, x + 16, RIVER_Y[0] - 12, (110, 86, 80))
            L(9996, path)
            for k in range(6):
                tx = x0 + 6 + k * 30
                L(RIVER_Y[0] - 20, lambda tx=tx: self.tree(tx, RIVER_Y[0] - 22, 7))
        elif pid == 'beach':
            def shore():
                # Sand along a curving shore, the sea beyond it in the bottom-left corner.
                def curve(off):
                    return [(x, 700 + off + (x / 300.0) ** 1.6 * 240 + math.sin(x / 26.0) * 5) for x in range(0, 340, 6)]
                sand = curve(-46)
                self.poly(sand + [(340, H), (0, H)], p['sand'])
                sea = curve(0)
                self.poly(sea + [(340, H), (0, H)], p['water'])
                for k in range(6):
                    self.line(curve(8 + k * 16), mix(p['water'], p['water_hi'], 0.35 - k * 0.04), 1)
                # a lifeguard stand and a bonfire on the sand
                self.rect(170, 752, 184, 768, (200, 180, 160))
                self.rect(167, 748, 187, 752, (230, 90, 90))
                self.light(80, 728, (255, 150, 80), 3.6, 1.4)
            L(1, shore)
        return cx, fy

    def draw(self):
        self.ground()
        taken = set()
        for pid, (c, r) in PLACES.items():
            for k in range(SPAN.get(pid, 1)):
                taken.add((c + k, r))
        self.fillers(taken)
        for pid, (c, r) in PLACES.items():
            if r >= len(STS) or pid in ('river', 'beach'):
                # the riverfront: a strip along the bank instead of a block
                x0, x1 = AVES[c] + 12, AVES[c + 1] - 12
                y0, y1 = STS[-1] + 12, RIVER_Y[0] - 6
                self.pins[pid] = self.landmark(pid, x0, y0, x1, y1)
                if pid == 'river':
                    self.pins[pid] = ((x0 + x1) / 2.0, RIVER_Y[0] - 4)
                else:
                    self.pins[pid] = (118, 742)
            else:
                self.pins[pid] = self.landmark(pid, *block_rect(c, r, SPAN.get(pid, 1)))
        for _, _, fn in sorted(self.items, key=lambda t: (t[0], t[1])):
            fn()

    def finish(self):
        img = self.img
        if self.p['glow']:
            g1 = self.glow.filter(ImageFilter.GaussianBlur(6 * S))
            g2 = self.glow.filter(ImageFilter.GaussianBlur(22 * S))
            img = ImageChops.add(img, g1)
            img = ImageChops.add(img, g2.point(lambda v: v * 0.8))
        # A wash of sky color from the top right, like the light leaks in the UI.
        wash = Image.new('RGB', img.size, self.p['sky'])
        g = Image.radial_gradient('L').resize((img.size[0] * 2, img.size[1] * 2))  # 0 in the middle, 255 outside
        g = g.crop((0, img.size[1], img.size[0], img.size[1] * 2))  # centred on the top-right corner
        mask = g.point(lambda v: int(max(0, 255 - v) * 0.16))
        img = Image.composite(wash, img, mask)
        return img.resize((W, H), Image.LANCZOS)


def main():
    os.makedirs(OUT, exist_ok=True)
    pins = None
    for tod in ('night', 'evening', 'day'):
        m = Map(tod)
        m.draw()
        m.finish().save(os.path.join(OUT, 'city-%s.webp' % tod), quality=90)
        pins = m.pins
        print('wrote city-%s.webp' % tod)
    if '--pins' in sys.argv:
        for pid, (x, y) in pins.items():
            print("%-12s 'x': %d, 'y': %d," % (pid, round(x / W * 100), round(y / H * 100)))


if __name__ == '__main__':
    main()
