# Art slots. Drop a file in and it's used; anything missing falls back to the drawn placeholder.
# See docs/ART_LIST.md for the full list and sizes.
#
#   images/bg/<location>-<day|evening|night>.webp   then images/bg/<location>.webp
#   images/sprites/<person>/<expression>.webp|.png  then images/sprites/<person>/neutral.webp|.png
#   images/cg/<id>.webp                             full-screen key art, shown by $ ls_cg("<id>") in a scene
#   images/map/city-<day|evening|night>.webp        then images/map/city.webp
#
# Images are named "bg <location> <tod>" and "<person> <expression>", so scenes can say `show rosa happy`.

# Ren'Py would otherwise also name every file in images/ after itself (e.g. "rosa-happy"). We define names here instead.
define config.images_directory = None

init -5 python:
    LS_TODS = ['day', 'evening', 'night']
    LS_EXPRESSIONS = ['neutral', 'happy', 'sad', 'angry', 'surprised', 'blush']

    def ls_first(*paths):
        for p in paths:
            if renpy.loadable(p):
                return p
        return None

    for _loc in E.LOCS:
        for _t in LS_TODS:
            renpy.image(('bg', _loc, _t), ls_first('images/bg/%s-%s.webp' % (_loc, _t), 'images/bg/%s.webp' % _loc,
                                                   'images/placeholder/bg/%s-%s.jpg' % (_loc, _t)))

    for _pid in E.PEOPLE:
        for _ex in LS_EXPRESSIONS:
            _f = ls_first('images/sprites/%s/%s.webp' % (_pid, _ex), 'images/sprites/%s/%s.png' % (_pid, _ex),
                          'images/sprites/%s/neutral.webp' % _pid, 'images/sprites/%s/neutral.png' % _pid,
                          'images/placeholder/sprites/%s-%s.png' % (_pid, _ex))
            # Real sprites can be any size: they're scaled to stand about 860px tall.
            renpy.image((_pid, _ex), Transform(_f, fit='contain', xysize=(760, 860)))

    for _t in LS_TODS:
        renpy.image(('city', _t), ls_first('images/map/city-%s.webp' % _t, 'images/map/city.webp', 'images/placeholder/map/city-%s.jpg' % _t))

    def ls_face(pid):
        """A small head-and-shoulders crop of someone's neutral sprite, for map pins and the phone."""
        return Transform('%s neutral' % pid, crop=(0.22, 0.1, 0.56, 0.5), crop_relative=True, fit='contain', xysize=(64, 64))

    def ls_stage(loc, tod=None, pid=None, mood='neutral'):
        """Set the scene: a location's background, and optionally one person at center."""
        global ls_tod
        ls_tod = tod or ls_tod
        loc = loc if loc in E.LOCS else 'home'
        renpy.scene()
        renpy.show(('bg', loc, ls_tod))
        if pid:
            renpy.show((pid, mood), at_list=[ls_c])
        renpy.with_statement(dissolve)

    def ls_bg(loc, tod=None):
        """Change the background mid-scene (keeps the people)."""
        renpy.show(('bg', loc if loc in E.LOCS else 'home', tod or ls_tod))
        renpy.with_statement(dissolve)

    def ls_cg(cg_id):
        """Full-screen key art, if it exists. ls_cg(None) takes it away. Missing art is skipped."""
        if cg_id is None:
            if renpy.showing('cg', layer='master'):
                renpy.hide('cg')
                renpy.with_statement(dissolve)
            return
        f = ls_first('images/cg/%s.webp' % cg_id, 'images/cg/%s.png' % cg_id, 'images/cg/%s.jpg' % cg_id)
        if f:
            renpy.show('cg', what=Transform(f, fit='cover', xysize=(1920, 1080)), zorder=50)
            renpy.with_statement(dissolve)

    def ls_banner(b, pid=None):
        """The slanted title banner at the start of a scene."""
        renpy.show_screen('scene_banner', b=b, color=E.PEOPLE[pid]['color'] if pid else '#ff4f6d')

# Sprite positions: one person stands at center, two at left/right, three across.
transform ls_c:
    yalign 1.0
    easein 0.25 xalign 0.5
transform ls_l:
    yalign 1.0
    easein 0.25 xalign 0.2
transform ls_r:
    yalign 1.0
    easein 0.25 xalign 0.8
