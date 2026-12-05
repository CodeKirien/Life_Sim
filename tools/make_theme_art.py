"""Draws the UI textures for the "Late Train" theme into game/gui/d/.

Run from the repo root:  python3 tools/make_theme_art.py   (needs Pillow)
Everything here is plain shapes and gradients, so it can be regenerated any time.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(__file__), '..', 'game', 'gui', 'd')
os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080


def save(im, name):
    im.save(os.path.join(OUT, name), optimize=True)


def radial(size, color, inner=0.0, power=1.6):
    """A soft round blob: full color in the middle, fading to nothing at the edge."""
    w, h = size
    im = Image.new('RGBA', size)
    px = im.load()
    r, g, b, a = color
    for y in range(h):
        for x in range(w):
            d = math.hypot((x + 0.5 - w / 2) / (w / 2), (y + 0.5 - h / 2) / (h / 2))
            t = 0 if d >= 1 else (1 if d <= inner else (1 - (d - inner) / (1 - inner)))
            px[x, y] = (r, g, b, int(a * (t ** power)))
    return im


# Scanlines: a faint light line every 4px. Full-screen, because tiling a tiny image costs thousands of draws a frame.
scan = Image.new('RGBA', (1920, 1080))
for y in range(1080):
    if y % 4 < 2:
        scan.paste((255, 255, 255, 8), (0, y, 1920, y + 1))
save(scan, 'scan_full.png')

# Vignette: dark edges, clear middle.
vig = Image.new('RGBA', (W // 4, H // 4))
px = vig.load()
for y in range(vig.height):
    for x in range(vig.width):
        dx = (x + 0.5) / vig.width * 2 - 1
        dy = (y + 0.5) / vig.height * 2 - 1
        d = math.hypot(dx * 0.92, dy)
        t = max(0.0, min(1.0, (d - 0.62) / 0.75))
        px[x, y] = (6, 2, 10, int(190 * t ** 1.5))
save(vig.resize((W, H), Image.BICUBIC), 'vignette.png')

# Light leaks (added on top with additive blending).
save(radial((512, 512), (255, 160, 90, 150)), 'leak_warm.png')
save(radial((512, 512), (255, 90, 165, 120)), 'leak_pink.png')
save(radial((512, 512), (127, 240, 230, 70)), 'leak_teal.png')

# A dark blob that sits behind text on busy backgrounds.
save(radial((512, 256), (14, 8, 22, 200), inner=0.2, power=1.2), 'shade.png')

# Dust mote and the selected map pin's glow.
save(radial((32, 32), (255, 246, 216, 255), inner=0.15, power=2.2), 'dust.png')
save(radial((96, 96), (255, 90, 165, 200), inner=0.1, power=1.8), 'glow.png')


def circle(d, fill=None, outline=None, width=1, scale=4):
    big = Image.new('RGBA', (d * scale, d * scale))
    dr = ImageDraw.Draw(big)
    dr.ellipse((width * scale // 2, width * scale // 2, d * scale - 1 - width * scale // 2, d * scale - 1 - width * scale // 2),
               fill=fill, outline=outline, width=width * scale)
    return big.resize((d, d), Image.LANCZOS)


save(circle(16, fill=(255, 244, 230, 255)), 'pin.png')
save(circle(16, fill=(255, 244, 230, 110)), 'pin_dim.png')
save(circle(26, fill=(255, 90, 165, 255)), 'pin_on.png')
save(circle(60, outline=(255, 90, 165, 150), width=2), 'ring.png')
save(circle(30, fill=(255, 244, 230, 255)), 'face_mask.png')


def panel(size, fill, line, radius=0, width=2, scale=4):
    w, h = size
    big = Image.new('RGBA', (w * scale, h * scale))
    dr = ImageDraw.Draw(big)
    box = (width * scale // 2, width * scale // 2, w * scale - 1 - width * scale // 2, h * scale - 1 - width * scale // 2)
    if radius:
        dr.rounded_rectangle(box, radius=radius * scale, fill=fill, outline=line, width=width * scale)
    else:
        dr.rectangle(box, fill=fill, outline=line, width=width * scale)
    return big.resize((w, h), Image.LANCZOS)


# Glass panel (9-slice with Frame(..., 8, 8)), and its hover/selected look.
save(panel((32, 32), (22, 14, 32, 190), (255, 244, 230, 56)), 'glass.png')
save(panel((32, 32), (22, 14, 32, 235), (255, 244, 230, 70)), 'glass_dark.png')
save(panel((32, 32), (0, 0, 0, 0), (255, 244, 230, 255)), 'outline.png')
save(panel((32, 32), (255, 90, 165, 40), (255, 90, 165, 255)), 'outline_pink.png')
save(panel((32, 32), (0, 0, 0, 0), (255, 244, 230, 60), width=2), 'dashed.png')
# The phone: rounded, with a faint pink edge glow baked in.
save(panel((128, 128), (18, 11, 28, 232), (255, 244, 230, 80), radius=44), 'phone.png')

# Selected row: a pink fade from the left (stretch it to the row's size).
row = Image.new('RGBA', (256, 4))
for x in range(256):
    a = int(56 * (1 - x / 255) ** 1.2)
    for y in range(4):
        row.putpixel((x, y), (255, 90, 165, a))
save(row, 'row_on.png')

# Gradients: the dialogue box (dark at the bottom), the top bar, the left side of a location.
def vgrad(w, h, stops):
    im = Image.new('RGBA', (w, h))
    px = im.load()
    for y in range(h):
        t = y / (h - 1)
        for i in range(len(stops) - 1):
            (t0, c0), (t1, c1) = stops[i], stops[i + 1]
            if t0 <= t <= t1:
                k = (t - t0) / (t1 - t0) if t1 > t0 else 0
                c = tuple(int(c0[j] + (c1[j] - c0[j]) * k) for j in range(4))
                break
        for x in range(w):
            px[x, y] = c
    return im


save(vgrad(4, 400, [(0, (14, 8, 22, 0)), (0.3, (14, 8, 22, 170)), (1, (14, 8, 22, 242))]), 'textbox.png')
save(vgrad(4, 170, [(0, (14, 8, 22, 220)), (1, (14, 8, 22, 0))]), 'topbar.png')
save(vgrad(4, 260, [(0, (14, 8, 22, 0)), (1, (14, 8, 22, 230))]), 'bottombar.png')
save(vgrad(760, 4, [(0, (0, 0, 0, 0)), (1, (0, 0, 0, 0))]).transpose(Image.TRANSPOSE), 'blank.png')
left = Image.new('RGBA', (760, 4))
for x in range(760):
    a = int(200 * (1 - x / 759) ** 1.3)
    for y in range(4):
        left.putpixel((x, y), (14, 8, 22, a))
save(left, 'shade_left.png')
os.remove(os.path.join(OUT, 'blank.png'))

# The day card's background: a warm purple glow on near-black.
day = Image.new('RGBA', (W // 4, H // 4))
px = day.load()
for y in range(day.height):
    for x in range(day.width):
        d = math.hypot((x / day.width - 0.5) * 1.5, (y / day.height - 0.6) * 1.6)
        t = max(0.0, min(1.0, d / 0.75))
        c0, c1 = (42, 24, 56), (12, 7, 18)
        px[x, y] = tuple(int(c0[j] + (c1[j] - c0[j]) * t) for j in range(3)) + (255,)
save(day.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(2)), 'night.png')
print('wrote', sorted(os.listdir(OUT)))

# Alpha mask for the city map: solid, fading out over its right 320px (the map is drawn 1521x1100).
mw, mh = 1521, 1100
mask = Image.new('RGBA', (mw, 1))
for x in range(mw):
    a = 255 if x < mw - 320 else int(255 * ((mw - 1 - x) / 319) ** 1.4)
    mask.putpixel((x, 0), (255, 255, 255, a))
save(mask.resize((mw, mh)), 'mapmask.png')
