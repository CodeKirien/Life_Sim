# The "Late Train" look: warm blurred scenes, light leaks, glass panels, scanlines, a thin frame,
# big Oswald headings with a slight color fringe, Space Mono captions, Inter for reading.
# Colors and fonts live here; the textures are drawn by tools/make_theme_art.py into gui/d/.

define LS_INK = "#120b1c"
define LS_INK2 = "#1d1329"
define LS_INK3 = "#2b1f3a"
define LS_HOT = "#ff5aa5"
define LS_MINT = "#7ff0e6"
define LS_SUN = "#ffc56b"
define LS_PAPER = "#fff4e6"
define LS_DIM = "#a99fb8"
define LS_FAINT = "#6d6380"
define LS_LINE = "#fff4e638"

init -20 python:
    def ls_fontgroup(main):
        """Our fonts for Latin text; DejaVu Sans for symbols they don't have (♥ ★ ▸ ☀ ...). Emoji use Ren'Py's emoji font."""
        g = FontGroup()
        for a, b in ((0x20, 0x7e), (0xa0, 0x17f), (0x2010, 0x2027), (0x2030, 0x203a), (0x20ac, 0x20ac)):
            g.add(main, a, b)
        g.add("DejaVuSans.ttf", None, None)
        return g

    LS_F_HEAD = ls_fontgroup("fonts/Oswald-Bold.ttf")
    LS_F_MONO = ls_fontgroup("fonts/SpaceMono-Regular.ttf")
    LS_F_BODY = ls_fontgroup("fonts/Inter-Regular.ttf")
    LS_F_BODY_B = ls_fontgroup("fonts/Inter-SemiBold.ttf")

    # The color fringe on headings: a pink copy nudged left, a cyan copy nudged right.
    def ls_fringe(n=3):
        return [(0, "#ff3c78a0", -n, 0), (0, "#3ce6ff88", n, 0)]

    LS_GLOW = [(6, "#ff5aa526", 0, 0), (3, "#ff5aa540", 0, 0)]

    def ls_glass(dark=False):
        return Frame("gui/d/glass_dark.png" if dark else "gui/d/glass.png", 8, 8)

    # Screens run again on every hover. A displayable built fresh each time is drawn from scratch each time,
    # so the costly ones (blurs, masks, tints) are built once and reused.
    LS_MEMO = {}

    def ls_memo(key, make):
        d = LS_MEMO.get(key)
        if d is None:
            d = LS_MEMO[key] = make()
        return d

    def ls_dark(img):
        """A person you haven't met: their sprite as a black silhouette."""
        return ls_memo(('dark', img), lambda: Transform(img, matrixcolor=BrightnessMatrix(-1.0)))

    def ls_leak(kind, x, y, w, h):
        """A soft light leak, added on top of what's under it."""
        return ls_memo(('leak', kind, x, y, w, h), lambda: Transform("gui/d/leak_%s.png" % kind, xpos=x, ypos=y, xysize=(w, h), blend="add"))

    def ls_cap(t):
        """Captions are spaced-out capitals."""
        return ls_q(t).upper()


# ── Text styles ─────────────────────────────────────────

# ♥ ★ ☀ and friends are drawn as text symbols; only real emoji (💗 🎂) use the emoji font.
# (prefer_emoji is Ren'Py 8.2+; older versions skip it.)
init 1 python:
    try:
        style.default.prefer_emoji = False
    except Exception:
        pass


style ls_text is text:
    font LS_F_BODY
    size 24
    color LS_PAPER
style ls_head is text:
    font LS_F_HEAD
    size 46
    color LS_PAPER
    outlines ls_fringe(2)
    kerning 1
style ls_mono is text:
    font LS_F_MONO
    size 16
    color LS_DIM
    kerning 3
style ls_body is ls_text
style ls_small is ls_text:
    size 20
    color LS_DIM
style ls_label is ls_mono:
    color LS_HOT


# ── Effects layered over every screen: scanlines, vignette, the thin inset frame ──

screen ls_fx():
    zorder 150
    add "gui/d/scan_full.png"
    add "gui/d/vignette.png"
    add Solid(LS_LINE) xpos 28 ypos 28 xsize 1864 ysize 1
    add Solid(LS_LINE) xpos 28 ypos 1051 xsize 1864 ysize 1
    add Solid(LS_LINE) xpos 28 ypos 28 xsize 1 ysize 1024
    add Solid(LS_LINE) xpos 1891 ypos 28 xsize 1 ysize 1024

define config.always_shown_screens += ["ls_fx"]


# Light leaks for a scene: warm from the top left, a little pink low right.
screen ls_leaks(warm=True, pink=True, teal=False):
    if warm:
        add ls_leak('warm', -260, -260, 1000, 760)
    if pink:
        add ls_leak('pink', 1180, 640, 900, 620)
    if teal:
        add ls_leak('teal', 300, 760, 1100, 560)


transform ls_float(delay=0.0):
    alpha 0.0
    pause delay
    block:
        linear 2.0 alpha 0.9 yoffset -8
        linear 2.0 alpha 0.4 yoffset 0
        repeat

screen ls_dust(points):
    for i, (x, y, s) in enumerate(points):
        add "gui/d/dust.png" xpos x ypos y zoom s at ls_float(i * 0.7)


# A caption over a thin rule, used all over: "LARKSPUR · MORNING".
screen ls_rule(w=420, c=LS_LINE):
    add Solid(c) xsize w ysize 2


# A caption-style button: spaced capitals, pink when hovered or selected.
screen ls_link(t, action, size=16, sel=False, color=LS_DIM):
    textbutton ls_cap(t):
        action action
        padding (6, 6)
        background None
        text_style "ls_mono"
        text_size size
        text_color (LS_HOT if sel else color)
        text_hover_color LS_HOT
        text_insensitive_color "#4d4560"
        substitute False


# A big heading button (▸ GO TO JUNIPER CAFÉ).
screen ls_go(t, action, size=36, sensitive=True):
    button:
        action action
        sensitive sensitive
        padding (0, 4)
        background None
        text ("▸ " + ls_q(t).upper()):
            style "ls_head"
            size size
            color LS_HOT
            hover_color LS_PAPER
            insensitive_color LS_FAINT
            outlines LS_GLOW
            hover_outlines ls_fringe(2)
            substitute False


# An outlined heading button (ASK OUT, BREAK UP, PHONE).
screen ls_obutton(t, action, primary=False, size=24, sensitive=True):
    button:
        action action
        sensitive sensitive
        padding (18, 6)
        background Frame("gui/d/outline_pink.png" if primary else "gui/d/outline.png", 4, 4)
        hover_background Frame("gui/d/outline_pink.png", 4, 4)
        insensitive_background Frame("gui/d/dashed.png", 4, 4)
        text (("▸ " if primary else "") + ls_q(t).upper()):
            style "ls_head"
            size size
            color (LS_HOT if primary else LS_PAPER)
            hover_color LS_HOT
            insensitive_color LS_FAINT
            substitute False
