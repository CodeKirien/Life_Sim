# The game's own screens: top bar, city map, location, result and day cards, banners, how to play, year in review.
# The phone is in phone.rpy. Ren'Py's standard screens (dialogue, menus, saves, preferences) are in screens.rpy.

# Colors and fonts are in theme.rpy.
define LS_FX = {'cost': "#ff8a8a", 'stat': "#7ff0e6", 'cash': "#ffc56b", 'gold': "#ffc56b", 'love': "#ff8fc8"}
define LS_WX = {'clear': '☀ CLEAR', 'rain': '☂ RAIN', 'snow': '❄ SNOW', 'hot': '☀ HEAT WAVE'}
define LS_SPECIAL = ['date', 'moment', 'invite', 'event', 'interview']
define LS_PEOPLE_KINDS = ['date', 'moment', 'invite', 'hangout', 'meet']

default ls_opts = []
default ls_picking = None

init -5 python:
    def ls_q(t):
        """Text from data, shown literally (no Ren'Py markup)."""
        return str(t).replace('{', '{{').replace('[', '[[')

    def ls_refresh():
        global ls_opts
        if gs and not gs['ended']:
            ls_opts = E.options(gs)

    def ls_by_loc(opts):
        out = {l['id']: [] for l in LD.locations}
        for o in opts:
            out.setdefault(o['loc'], []).append(o)
        return out

    def ls_default_sel(opts):
        for o in opts:
            if o['kind'] == 'shift':
                return o['loc']
        for o in opts:
            if o['kind'] in ('date', 'moment'):
                return o['loc']
        return 'home'

    def ls_nearest(sel, dx, dy, at):
        """Arrow keys on the map: the nearest pin with something on, in that direction."""
        cur = E.LOCS[sel]
        best, bd = sel, None
        for l in LD.locations:
            if l['id'] == sel or not at.get(l['id']):
                continue
            vx, vy = l['x'] - cur['x'], l['y'] - cur['y']
            along = vx * dx + vy * dy
            if along <= 0:
                continue
            d = along + abs(vx * dy - vy * dx) * 2
            if bd is None or d < bd:
                best, bd = l['id'], d
        return best

    def ls_pin_people(lst):
        out = []
        for o in lst:
            if o.get('pid') and o['pid'] not in out:
                out.append(o['pid'])
        return out

    def ls_people_here(here):
        out = []
        for o in here:
            if o.get('pid') and o['kind'] in LS_PEOPLE_KINDS and o['pid'] not in [p for p, _ in out]:
                out.append((o['pid'], o))
        return out[:3]

    def ls_kind_mark(o):
        return '♥ ' if o['kind'] == 'date' else '★ ' if o['kind'] in ('event', 'moment', 'invite', 'interview') else '$ ' if o['kind'] == 'shift' else ''

    def ls_pick(o):
        """The action for picking an option: warn before calling out of a shift, ask who's coming, then do it."""
        if o.get('locked'):
            return NullAction()
        nxt = SetVariable('ls_picking', o) if o.get('companions') else Return(('do', o['key'], None))
        shifts = E.shifts_at(gs, gs['day'], E.SLOTS[gs['slot']])
        if shifts and o['kind'] not in ('shift', 'oversleep'):
            return Confirm("You have a shift at %s right now. Doing this means calling out: that's a strike." % shifts[0]['def']['employer'], yes=nxt)
        return nxt

    def ls_next_bill():
        bills = [b for b in E.upcoming_bills(gs) if b['label'] != 'Groceries']
        if not bills:
            return ''
        b = bills[0]
        n = b['day'] - gs['day']
        return '%s %s' % (b['label'].upper(), 'TONIGHT' if n == 0 else 'TOMORROW' if n == 1 else 'IN %dD' % n)

    LS_MOOD = {
        'loves': u'♥ %s loved that!', 'likes': u'♥ %s enjoyed that.', 'neutral': u'%s had an okay time.', 'hates': u'%s did not enjoy that…',
        'hangout': u'♥ Time with %s', 'group': u'♥ %s was there', 'coworker': u'♥ Worked alongside %s', 'moment': u"♥♥ %s won't forget this.", 'date': u'♥♥ A date with %s',
    }

    def ls_result_chips(res):
        out = []
        for g in res['gains']:
            if g.get('rankUp'):
                out.append(('%s RANK %d · %s' % (g['name'].upper(), g['rankUp'], g['title'].upper()), LS_SUN))
        for g in res['gains']:
            out.append(('%s +%d' % (g['name'].upper(), g['pts']), LS_MINT))
        for m in res['money']:
            out.append(('%s %s%s' % (m['label'].upper(), '' if m['amount'] < 0 else '+', E.money(m['amount'])), LS_HOT if m['amount'] < 0 else LS_SUN))
        scene_pid = res['scene']['pid'] if res['scene'] and res['scene']['type'] == 'rank' else None
        for p in res['people']:
            if p['mood'] == 'date' or p['pid'] == scene_pid:
                continue
            out.append((LS_MOOD.get(p['mood'], LS_MOOD['hangout']) % p['name'], LS_FX['love']))
        return out

    def ls_has_result(res):
        return bool(ls_result_chips(res) or res['notes'])


# ── Small pieces ───────────────────────────────────────

style ls_card is frame:
    background Frame("gui/d/glass_dark.png", 8, 8)
    padding (40, 32)


# A colored caption tag: +2 CHARM, −$40, ROSA ♥ ...
screen ls_chip(t, c=LS_MINT):
    text ls_cap(t) style "ls_mono" size 14 color c substitute False


# Kept for the phone and the review: an outlined heading button.
screen ls_button(label, action, primary=False, size=24, sensitive=True):
    use ls_obutton(label, action, primary=primary, size=size, sensitive=sensitive)


# A footer line of key hints, bottom left.
screen ls_hints(t):
    text ls_cap(t) style "ls_mono" size 15 xpos 70 ypos 1012 yanchor 1.0 substitute False


# ── The top bar ────────────────────────────────────────

screen hud():
    $ day = E.DAYS[gs['day']]
    $ ro = E.romance_summary(gs)
    $ unread = len([t for t in gs['texts'] if not t['read']])
    add "gui/d/topbar.png" xsize 1920 ysize 180
    # The date.
    hbox:
        xpos 70
        ypos 30
        spacing 18
        text ("%02d" % day['dom']) style "ls_head" size 100 outlines ls_fringe(3)
        vbox:
            yalign 0.78
            text day['weekday'].upper() style "ls_head" size 36
            text ("%s · DAY %d/365 · %s" % (day['monthName'].upper(), day['num'], day['season'].upper())) style "ls_mono" size 15
    # The four slots of the day.
    hbox:
        xalign 0.5
        ypos 48
        spacing 18
        for i, sl in enumerate(E.SLOTS):
            if i:
                add Solid(LS_LINE) xsize 46 ysize 2 yalign 0.5
            if i == gs['slot']:
                text E.SLOT_NAME[sl].upper() style "ls_head" size 28 color LS_HOT outlines LS_GLOW
            else:
                text E.SLOT_NAME[sl].upper() style "ls_head" size 28 color (LS_PAPER + ("40" if i < gs['slot'] else "80")) outlines []
    $ chips = ([('RENT DUE', LS_HOT)] if day['rent'] else []) + [(ev['name'], LS_SUN) for ev in day['events']]
    $ chips += [(LS_WX.get(day['weather'], day['weather']), LS_PAPER)] + [(b['label'], LS_MINT) for b in E.bonus_rules_for(day)[:2]]
    hbox:
        xalign 0.5
        ypos 104
        xmaximum 820
        spacing 26
        for t, c in chips[:4]:
            text (("● " if not t[:1] in '☀☂❄' else "") + ls_cap(t)) style "ls_mono" size 14 color c substitute False
    # Money, the partner, the phone.
    vbox:
        xanchor 1.0
        xpos 1630
        ypos 36
        text E.money(gs['cash']) style "ls_head" size 56 color (LS_HOT if gs['cash'] < 0 else LS_SUN) outlines ls_fringe(2) xalign 1.0
        text ls_next_bill() style "ls_mono" size 15 xalign 1.0
    button:
        xanchor 1.0
        xpos 1850
        ypos 50
        padding (22, 8)
        background Frame("gui/d/outline.png", 4, 4)
        hover_background Frame("gui/d/outline_pink.png", 4, 4)
        action Show('phone')
        hbox:
            spacing 12
            text "PHONE" style "ls_head" size 28 hover_color LS_HOT yalign 0.5
            if unread:
                frame:
                    yalign 0.5
                    padding (8, 0)
                    background Solid(LS_HOT)
                    text str(unread) style "ls_mono" size 16 color LS_INK kerning 0
    if ro['partner']:
        $ pdef = E.PEOPLE[ro['partner']]
        button:
            xanchor 1.0
            xpos 1850
            ypos 116
            padding (0, 4)
            background None
            action [SetVariable('ls_phone_tab', 'love'), Show('phone')]
            tooltip "Closeness with %s" % pdef['short']
            vbox:
                spacing 6
                text ("♥ %s · %d" % (pdef['short'].upper(), ro['closeness'])) style "ls_mono" size 14 color LS_HOT hover_color LS_PAPER xalign 1.0
                fixed:
                    xalign 1.0
                    xysize (150, 4)
                    add Solid("#fff4e620")
                    add Solid(LS_HOT) xsize max(1, int(150 * ro['closeness'] / 100.0))
    key "p" action Show('phone')
    key "P" action Show('phone')


# ── The city map ───────────────────────────────────────

# The map art is 1300x940. It's drawn at 1.17x with its left edge just off screen, so every pin
# sits clear of the side card; a blurred, darker copy fills in behind the card.
define LS_MAP_Z = 1.17
define LS_MAP_X = -40
define LS_MAP_Y = -10

init -5 python:
    def ls_pin_xy(l):
        return (int(LS_MAP_X + l['x'] / 100.0 * 1300 * LS_MAP_Z), int(LS_MAP_Y + l['y'] / 100.0 * 940 * LS_MAP_Z))

    def ls_round_face(pid, d=34, met=True):
        def make():
            f = Transform(ls_face(pid), xysize=(d, d))
            if not met:
                f = Transform(f, matrixcolor=BrightnessMatrix(-1.0))
            return AlphaMask(f, Transform("gui/d/face_mask.png", xysize=(d, d)))
        return ls_memo(('face', pid, d, met), make)

    def ls_map_layers(tod):
        """The blurred backdrop and the masked map for a time of day."""
        city = 'city ' + tod
        return ls_memo(('map', tod), lambda: (
            Transform(city, fit='cover', xysize=(1920, 1080), blur=24, matrixcolor=TintMatrix("#9a8ca8") * SaturationMatrix(1.2)),
            AlphaMask(Transform(city, xysize=(1521, 1100), matrixcolor=SaturationMatrix(1.15)), "gui/d/mapmask.png")))

screen city_map():
    tag ls_main
    use ls_test_hook
    $ at = ls_by_loc(ls_opts)
    default sel = ls_default_sel(ls_opts)
    $ shifts = E.shifts_at(gs, gs['day'], E.SLOTS[gs['slot']])
    $ work_loc = next((o['loc'] for o in ls_opts if o['kind'] == 'shift'), None)
    $ map_bg, map_fg = ls_map_layers(ls_tod)
    add Solid(LS_INK)
    add map_bg
    add map_fg xpos LS_MAP_X ypos LS_MAP_Y
    use ls_leaks(warm=True, pink=True)
    # The pins. Places with nothing on right now are dimmed.
    for l in LD.locations:
        $ lst = at.get(l['id'], [])
        $ ppl = ls_pin_people(lst)
        $ px, py = ls_pin_xy(l)
        $ on = l['id'] == sel
        # Pins near the side card put their labels on the left.
        $ flip = px > 1100
        $ edge = px > 1240
        $ al = 1.0 if edge else 0.5
        $ marks = ('♥' if any(o['kind'] == 'date' for o in lst) else '') + ('$' if any(o['kind'] == 'shift' for o in lst) else '') + ('★' if any(o['kind'] in LS_SPECIAL and not o.get('locked') for o in lst) else '')
        if on:
            add "gui/d/glow.png" xpos px ypos py xanchor 0.5 yanchor 0.5 blend "add"
            add "gui/d/ring.png" xpos px ypos py xanchor 0.5 yanchor 0.5
            text ls_q(l['name']).upper():
                style "ls_head"
                size 32
                color LS_HOT
                outlines [(4, "#0e081680", 0, 2)] + LS_GLOW
                xpos (px + 14 if flip else px - 14)
                xanchor (1.0 if flip else 0.0)
                ypos py - 28
                yanchor 1.0
                substitute False
        # The name sits above the pin, over its own building (pins mark the front of each block).
        if not on:
            button:
                xpos (px + 19 if edge else px)
                xanchor (1.0 if edge else 0.5)
                ypos py - 12
                yanchor 1.0
                padding (8, 3)
                background Solid("#0e0816b0")
                hover_background Solid("#2a1238d0")
                action SetScreenVariable('sel', l['id'])
                text ls_cap(l['name']):
                    style "ls_mono"
                    size 14
                    xalign al
                    xmaximum 150
                    text_align al
                    color ((LS_SUN if l['id'] == work_loc else LS_PAPER) if lst else "#fff4e670")
                    hover_color LS_HOT
                    outlines [(2, "#0e0816c0", 0, 1)]
                    substitute False
        button:
            # The pin sits at the map point, with who's there stacked underneath.
            # Right by the side card, the stack hangs left of the pin instead.
            xpos (px + 19 if edge else px)
            xanchor (1.0 if edge else 0.5)
            ypos py - 19
            padding (6, 6)
            background None
            # Hovering only highlights. A click picks the place; clicking it again (or GO) goes there.
            action (Return(('loc', l['id'])) if (on and lst) else SetScreenVariable('sel', l['id']))
            vbox:
                spacing 4
                xalign al
                fixed:
                    xysize (26, 26)
                    xalign al
                    if on:
                        add "gui/d/pin_on.png" align (0.5, 0.5)
                    elif lst:
                        add "gui/d/pin.png" align (0.5, 0.5)
                    else:
                        add "gui/d/pin_dim.png" align (0.5, 0.5)
                if marks or ppl:
                    hbox:
                        spacing 6
                        xalign al
                        if marks:
                            text marks style "ls_mono" size 16 color LS_SUN yalign 0.5 outlines [(3, "#0e0816a0", 0, 1)] kerning 2
                        for pid in ppl[:3]:
                            if gs['people'][pid]['met']:
                                add ls_round_face(pid, 28) yalign 0.5
                            else:
                                fixed:
                                    xysize (28, 28)
                                    yalign 0.5
                                    add Transform("gui/d/face_mask.png", xysize=(28, 28), matrixcolor=TintMatrix("#2b1f3a"))
                                    text "?" style "ls_mono" size 14 color LS_PAPER align (0.5, 0.5) kerning 0
    # The side card: the selected place, what's on there, and what's on right now.
    $ l = E.LOCS[sel]
    $ lst = at.get(sel, [])
    $ plans = [o for o in ls_opts if o['kind'] in ('shift', 'date', 'moment', 'invite', 'interview', 'event')]
    vbox:
        xpos 1330
        ypos 196
        xsize 520
        spacing 18
        frame:
            background ls_glass()
            xfill True
            padding (36, 30, 36, 28)
            vbox:
                spacing 8
                text ("%s · %s" % (l['district'], E.SLOT_NAME[E.SLOTS[gs['slot']]])).upper() style "ls_mono" size 15 color LS_HOT
                text ls_q(l['name']).upper() style "ls_head" size 58 outlines ls_fringe(3) substitute False
                text ls_q(l['blurb']) style "ls_text" size 20 color "#fff4e6d0" substitute False
                null height 8
                add Solid(LS_LINE) xsize 448 ysize 2
                null height 6
                if lst:
                    text "HERE NOW" style "ls_mono" size 14
                    for o in lst[:5]:
                        vbox:
                            spacing 2
                            text ls_q(ls_kind_mark(o) + o['label']) style "ls_text" size 21 color (LS_FAINT if o.get('locked') else (LS_SUN if o['kind'] in LS_SPECIAL else LS_PAPER)) substitute False
                            $ fx = ' · '.join(f['t'] for f in (o.get('fx') or [])[:3])
                            if o.get('locked') and o.get('reason'):
                                text ls_cap(o['reason']) style "ls_mono" size 12 color LS_HOT substitute False
                            elif fx:
                                text ls_cap(fx) style "ls_mono" size 12 substitute False
                    if len(lst) > 5:
                        text ("+%d MORE" % (len(lst) - 5)) style "ls_mono" size 13
                    null height 10
                    use ls_go("GO TO " + l['name'], Return(('loc', sel)), size=34)
                else:
                    text "NOTHING ON HERE RIGHT NOW" style "ls_mono" size 14
        if plans:
            frame:
                background ls_glass()
                xfill True
                padding (36, 22)
                vbox:
                    spacing 4
                    text "RIGHT NOW" style "ls_mono" size 14 color LS_SUN
                    for o in plans[:5]:
                        textbutton ls_q(ls_kind_mark(o) + o['label'] + "  ·  " + E.LOCS[o['loc']]['name']):
                            action Return(('loc', o['loc']))
                            text_style "ls_text"
                            text_size 19
                            text_color (LS_FAINT if o.get('locked') else LS_PAPER)
                            text_hover_color LS_HOT
                            substitute False
                            padding (0, 3)
                            background None
        if shifts:
            frame:
                background Frame("gui/d/outline_pink.png", 4, 4)
                padding (22, 14)
                xfill True
                text ls_cap("You have a shift at %s. Going anywhere else means calling out." % shifts[0]['def']['employer']) style "ls_mono" size 14 color LS_PAPER substitute False
    use hud
    hbox:
        xpos 64
        ypos 1012
        yanchor 1.0
        spacing 2
        text "← ↑ → ↓ MOVE · ENTER GO · " style "ls_mono" size 15 yalign 0.5
        use ls_link("P phone", Show('phone'), 15)
        text "·" style "ls_mono" size 15 yalign 0.5
        use ls_link("Esc menu", ShowMenu('save'), 15)
    key "K_RIGHT" action SetScreenVariable('sel', ls_nearest(sel, 1, 0, at))
    key "K_LEFT" action SetScreenVariable('sel', ls_nearest(sel, -1, 0, at))
    key "K_UP" action SetScreenVariable('sel', ls_nearest(sel, 0, -1, at))
    key "K_DOWN" action SetScreenVariable('sel', ls_nearest(sel, 0, 1, at))
    if at.get(sel):
        key "K_RETURN" action Return(('loc', sel))


# ── A location ─────────────────────────────────────────

screen location(loc_id):
    tag ls_main
    use ls_test_hook
    $ loc = E.LOCS.get(loc_id, E.LOCS['home'])
    $ here = [o for o in ls_opts if o['loc'] == loc['id']]
    $ forced = len(ls_opts) == 1 and ls_opts[0]['kind'] == 'oversleep'
    $ ppl = ls_people_here(here)
    $ xs = {1: [0.36], 2: [0.2, 0.5], 3: [0.1, 0.31, 0.52]}.get(len(ppl), [])
    add Frame("gui/d/shade_left.png", 0, 0) xsize 1000 ysize 1080
    add "gui/d/shade.png" xpos -140 ypos 120 xysize (1000, 640)
    use ls_leaks(warm=True, pink=False)
    # The people here, as sprites. Click one to do what's on offer with them.
    for i, (pid, o) in enumerate(ppl):
        $ met = gs['people'][pid]['met']
        $ img = '%s %s' % (pid, 'happy' if gs['romance']['partner'] == pid else 'neutral')
        button:
            xalign xs[i]
            yalign 1.0
            padding (0, 0)
            background None
            action ls_pick(o)
            add (ls_dark(img) if not met else img)
        frame:
            xalign xs[i]
            xoffset 40
            ypos 250
            padding (14, 6)
            background Frame("gui/d/outline_pink.png", 4, 4)
            text ls_cap(o['label']) style "ls_mono" size 15 color LS_HOT substitute False
    # The place.
    vbox:
        xpos 70
        ypos 196
        spacing 4
        text ("%s · %s" % (loc['district'], E.SLOT_NAME[E.SLOTS[gs['slot']]])).upper() style "ls_mono" size 16 color LS_HOT
        text ls_q(loc['name']).upper() style "ls_head" size 112 outlines ls_fringe(4) xmaximum 620 line_spacing -48 substitute False
        null height 10
        add Solid(LS_LINE) xsize 420 ysize 2
        null height 8
        text ls_q(loc['blurb']) style "ls_text" size 19 color "#fff4e6c0" xmaximum 440 substitute False
    # What you can do here.
    frame:
        background ls_glass()
        xpos 1210
        ypos 190
        xsize 640
        ysize 780
        padding (36, 32, 36, 26)
        vbox:
            spacing 14
            text ("WHO'S COMING?" if ls_picking else ("TOO LATE" if forced else "WHAT'S THE MOVE?")) style "ls_head" size 46 outlines ls_fringe(3)
            if ls_picking:
                $ act_id = ls_picking['key'].split(':')[1]
                use ls_option_button('Go alone', [], Return(('do', ls_picking['key'], None)))
                for pid in ls_picking['companions']:
                    $ pdef = E.PEOPLE[pid]
                    $ known = gs['people'][pid]['rank'] >= 3 and act_id in pdef['loves']
                    $ partner = gs['romance']['partner'] == pid
                    use ls_option_button('Invite %s%s' % (pdef['short'], ' ♥' if partner else ''), [{'t': '%s ♥%s' % (pdef['short'].upper(), ' LOVES THIS' if known else ''), 'c': 'love'}], Return(('do', ls_picking['key'], pid)))
                use ls_option_button('← Back', [], SetVariable('ls_picking', None))
            elif here:
                viewport:
                    ysize 560
                    scrollbars ("vertical" if len(here) > 4 else None)
                    mousewheel True
                    vbox:
                        spacing 0
                        for o in here:
                            use ls_option_button(ls_kind_mark(o) + o['label'], o.get('fx') or [], ls_pick(o), locked=o.get('locked'), reason=o.get('reason'), desc=o.get('desc'))
                if any(o.get('companions') for o in here):
                    text "INVITE SOMEONE ALONG: PICK AN ACTIVITY, THEN CHOOSE WHO COMES" style "ls_mono" size 13
            else:
                text "NOTHING TO DO HERE RIGHT NOW" style "ls_mono" size 15
        if not forced:
            hbox:
                xalign 1.0
                yalign 1.0
                use ls_link("◂ Back to map · Esc", [SetVariable('ls_picking', None), Return(('map',))], 15)
    use hud
    use ls_hints("↑ ↓ choose · enter do it · p phone")
    if not forced:
        key "K_ESCAPE" action [SetVariable('ls_picking', None), Return(('map',))]


screen ls_option_button(label, fx, action, locked=False, reason=None, desc=None):
    button:
        xfill True
        padding (22, 16, 20, 16)
        background None
        hover_background (None if locked else Fixed(Frame("gui/d/row_on.png", 0, 0), Solid(LS_HOT, xsize=4)))
        foreground Transform(Solid(LS_LINE), ysize=2, yalign=1.0)
        hover_foreground Transform(Solid(LS_HOT if not locked else LS_LINE), ysize=2, yalign=1.0)
        action action
        vbox:
            spacing 6
            text ls_q(label) style "ls_text" size 27 color (LS_FAINT if locked else LS_PAPER) substitute False
            if desc and not locked:
                text ls_q(desc) style "ls_text" size 17 color LS_DIM substitute False
            if fx or (locked and reason):
                hbox:
                    spacing 18
                    box_wrap True
                    for f in fx:
                        use ls_chip(f['t'], LS_FX.get(f['c'], LS_PAPER))
                    if locked and reason:
                        use ls_chip(reason, LS_HOT)


# ── Cards and banners ──────────────────────────────────

screen scene_banner(b, color=LS_HOT):
    zorder 90
    fixed:
        at ls_banner_in
        add "gui/d/shade.png" xpos -160 ypos -40 xysize (1100, 420)
        vbox:
            xpos 70
            ypos 70
            spacing 2
            text ls_cap(b['k']) style "ls_mono" size 18 color LS_HOT substitute False
            text ls_q(b['n']).upper() style "ls_head" size 80 outlines ls_fringe(3) xmaximum 1100 substitute False
            null height 6
            add Solid(LS_LINE) xsize 340 ysize 2
            if b.get('tt'):
                null height 6
                text ls_cap(b['tt']) style "ls_mono" size 16 color LS_PAPER substitute False
    timer 3.6 action Hide('scene_banner')

transform ls_banner_in:
    alpha 0.0 xoffset -40
    easein 0.4 alpha 1.0 xoffset 0
    on hide:
        easeout 0.4 alpha 0.0 xoffset -20

transform ls_pop:
    alpha 0.0 zoom 0.97
    easein 0.3 alpha 1.0 zoom 1.0


screen ls_big_card(a, b, c, color, pips=None, hint=''):
    modal True
    zorder 80
    button:
        xfill True
        yfill True
        background Solid("#0e0816c8")
        action Return()
        fixed:
            at ls_pop
            add ls_leak('pink', 460, 260, 1000, 560)
            text ls_cap(a) style "ls_mono" size 22 color LS_HOT kerning 10 xalign 0.5 ypos 296 outlines LS_GLOW substitute False
            text ls_q(b).upper() style "ls_head" size 300 kerning 12 xalign 0.5 ypos 255 outlines ls_fringe(5) substitute False
            add Solid(LS_LINE) xsize 560 ysize 2 xalign 0.5 ypos 690
            text ls_cap(c) style "ls_mono" size 18 color "#fff4e6c0" xalign 0.5 ypos 712 substitute False
            if pips:
                hbox:
                    xalign 0.5
                    ypos 768
                    spacing 12
                    for i in range(10):
                        add Solid(LS_HOT if i == pips - 1 else (LS_PAPER if i < pips else "#fff4e630")) xsize 34 ysize 6
            text ls_cap(hint + ("  ·  " if hint else "") + "Click to continue") style "ls_mono" size 15 xalign 0.5 ypos 1000 substitute False
    key "dismiss" action Return()


screen rank_card(r):
    $ pdef = E.PEOPLE[r['pid']]
    $ dating = r.get('romance') == 'dating'
    $ a = "♥ You're dating" if dating else ("New connection" if r['rank'] == 1 else "♥ Bond deepened")
    $ c = ("Rank 10 · max" if r['rank'] >= 10 else "Rank %d" % r['rank']) + " · " + pdef['title']
    if dating:
        $ c += " · closeness %d / 100" % gs['romance']['closeness']
    use ls_big_card(a, pdef['short'], c, pdef['color'], pips=r['rank'], hint=("Plan a date from the ♥ Love app on your phone" if dating else ''))


screen date_card(r):
    $ pdef = E.PEOPLE[r['pid']]
    $ ms = {'first': 'First date', 'kiss': 'First kiss', 'night': 'A night together'}
    $ a = ("♥ " + ms[r['milestone']]) if r['milestone'] else ("A secret date" if r['closeness'] is None else "♥ Date night")
    $ pref = {'loves': "%s loved this spot" % pdef['short'], 'hates': "Not %s's kind of place" % pdef['short']}.get(r['pref'], '')
    $ c = ("Closeness %d / 100 (%s%d)" % (r['closeness'], '+' if r['gain'] >= 0 else '', r['gain'])) if r['closeness'] is not None else "Nobody saw. Probably."
    use ls_big_card(a, pdef['short'], c + (" · " + pref if pref else ""), pdef['color'])


screen result_card(res):
    modal True
    zorder 70
    add Solid("#0e081680")
    frame:
        style "ls_card"
        at ls_pop
        xalign 0.5
        yalign 0.5
        xsize 1100
        padding (56, 44)
        vbox:
            spacing 12
            if res['place']:
                text ls_cap(res['place']) style "ls_mono" size 16 color LS_HOT substitute False
            text ls_q(res['title']).upper() style "ls_head" size 60 outlines ls_fringe(3) substitute False
            add Solid(LS_LINE) xsize 420 ysize 2
            null height 4
            hbox:
                spacing 28
                box_wrap True
                box_wrap_spacing 10
                for t, c in ls_result_chips(res):
                    text ("● " + ls_cap(t)) style "ls_mono" size 16 color c substitute False
            for n in res['notes']:
                text ls_q(E.fill(n, {'name': gs['name']})) style "ls_text" size 24 substitute False
            null height 10
            use ls_go("Continue", Return(), size=34)
    key "dismiss" action Return()


default ls_day_cash = None

screen day_card(de):
    modal True
    zorder 70
    $ day = E.DAYS[min(gs['day'], len(E.DAYS) - 1)]
    $ new_texts = len([t for t in gs['texts'] if not t['read'] and t['day'] == gs['day']])
    $ pl = gs['romance']['planned']
    $ net = (gs['cash'] - ls_day_cash) if ls_day_cash is not None else None
    $ notes = de['notes'] + de['morning']
    add "gui/d/night.png"
    add ls_leak('pink', 300, 160, 1300, 760)
    add ls_leak('teal', -300, 700, 900, 600)
    use ls_dust([(420, 300, 0.5), (1480, 520, 0.3), (1200, 180, 0.25), (640, 820, 0.35)])
    button:
        xfill True
        yfill True
        background None
        action Return()
        fixed:
            at ls_pop
            text "LIGHTS OUT · YOU SLEEP" style "ls_mono" size 18 color LS_HOT kerning 9 xalign 0.5 ypos 130
            if gs['ended']:
                text ("EVICTED" if gs['ended'] == 'evicted' else "THE YEAR IS OVER") style "ls_head" size 170 outlines ls_fringe(5) xalign 0.5 ypos 260
            else:
                text ("%02d" % day['dom']) style "ls_head" size 400 outlines ls_fringe(6) xalign 0.5 ypos 30
                text day['weekday'].upper() style "ls_head" size 84 outlines ls_fringe(3) xalign 0.5 ypos 520
                text ("%s · DAY %d OF 365 · %s" % (day['monthName'].upper(), day['num'], LS_WX.get(day['weather'], ''))) style "ls_mono" size 17 xalign 0.5 ypos 648
                $ chips = ([('Rent due tonight', LS_HOT)] if day['rent'] else []) + [(ev['name'], LS_SUN) for ev in day['events']] + [(b['label'], LS_MINT) for b in E.bonus_rules_for(day)]
                hbox:
                    xalign 0.5
                    ypos 696
                    spacing 28
                    for t, c in chips[:4]:
                        text ("● " + ls_cap(t)) style "ls_mono" size 15 color c substitute False
            hbox:
                xalign 0.5
                ypos 752
                spacing 70
                if net is not None:
                    use ls_recap("Yesterday", ('+' if net > 0 else '') + E.money(net), "net", LS_SUN)
                use ls_recap("In the bank", E.money(gs['cash']), ls_next_bill().lower() or "no bills soon", LS_PAPER)
                use ls_recap("New texts", str(new_texts), "check your phone" if new_texts else "all quiet", LS_HOT)
            vbox:
                xalign 0.5
                ypos 892
                spacing 4
                $ extra = []
                if not gs['ended'] and pl and pl['day'] == gs['day']:
                    $ extra.append(("♥ Date with %s today · %s · %s" % (E.PEOPLE[pl['pid']]['short'], E.SLOT_NAME[pl['slot']], E.DATES[pl['spot']]['name']), LS_HOT))
                if gs['overslept'] and not gs['ended']:
                    $ extra.append(("You're going to sleep through this morning.", LS_SUN))
                $ lines = extra + [(n, "#fff4e6c0") for n in notes]
                for t, c in lines[:3]:
                    text ls_q(t) style "ls_text" size 19 color c xalign 0.5 substitute False
                if len(lines) > 3:
                    text ("+%d MORE IN YOUR TEXTS AND BANK" % (len(lines) - 3)) style "ls_mono" size 12 xalign 0.5
            text ("CLICK OR PRESS ENTER TO " + ("LOOK BACK" if gs['ended'] else "WAKE UP")) style "ls_mono" size 16 color LS_HOT xalign 0.5 ypos 1012 yanchor 1.0
    key "dismiss" action Return()

screen ls_recap(k, v, sub, c):
    vbox:
        spacing 2
        text ls_cap(k) style "ls_mono" size 15 xalign 0.5 substitute False
        text v style "ls_head" size 44 color c outlines [] xalign 0.5
        text ls_cap(sub) style "ls_mono" size 14 xalign 0.5 substitute False


# ── How to play ────────────────────────────────────────

style ls_howto is ls_text:
    size 23
    line_spacing 4

screen how_to_play():
    modal True
    zorder 75
    add Solid("#0e0816c0")
    frame:
        style "ls_card"
        xalign 0.5
        yalign 0.5
        xsize 1300
        padding (60, 46)
        vbox:
            spacing 16
            text "ONE YEAR IN A NEW CITY" style "ls_mono" size 16 color LS_HOT
            text "HOW TO PLAY" style "ls_head" size 72 outlines ls_fringe(3)
            add Solid(LS_LINE) xsize 420 ysize 2
            null height 4
            text "Every day has four slots: {b}Morning, Afternoon, Evening and Late Night{/b}. Each slot, pick a place on the {b}city map{/b}, then pick what to do there. You can't do everything. The year you end up with reflects what you chose." style "ls_howto"
            text "{b}Money:{/b} rent is due on the 1st, bills on the 15th, groceries every Monday. Get a job from the phone's JOBS tab. Shifts are fixed: skip one and you get a strike. Three strikes and you're fired." style "ls_howto"
            text "{b}Stats:{/b} six social stats with five ranks each. They unlock jobs, activities and people's later stories. Watch for bonus days, like rain doubling Knowledge." style "ls_howto"
            text "{b}People:{/b} their faces show on the map where they hang out. Spend time with someone to get closer. When they're ready, your next hangout plays their next story scene. What you say matters." style "ls_howto"
            text "{b}Romance:{/b} some people might be into you. Choices marked 💗 are flirting. At Rank 9 you can tell them how you feel. Then plan dates from the phone. One partner at a time: flirting or dating on the side can get you caught." style "ls_howto"
            text "{b}The phone{/b} (P) has texts, bank, jobs, calendar, a weekly planner, stats and people. Late nights cost you the next morning. Scroll back to reread dialogue; choices can't be undone." style "ls_howto"
            null height 8
            use ls_go("Got it", Return(), size=36)
    key "K_RETURN" action Return()


# ── The year in review ─────────────────────────────────

screen ls_rbox(title, w=560):
    frame:
        background ls_glass()
        xsize w
        padding (30, 24)
        vbox:
            spacing 6
            text title style "ls_mono" color LS_HOT size 16
            null height 4
            transclude

screen ls_rline(a, b, color=LS_PAPER):
    hbox:
        xfill True
        text ls_q(a) style "ls_text" size 20 color color substitute False
        text ls_q(b) style "ls_mono" size 16 color color xalign 1.0 yalign 0.5 substitute False

screen review_screen(r):
    modal True
    add "gui/d/night.png"
    use ls_leaks(warm=True, pink=True, teal=True)
    $ k = r['kinds']
    $ total = max(1, sum(k.values()))
    $ kind_rows = [('Work', k['work']), ('Stats', k['stat']), ('People', k['social']), ('Side money', k['money']), ('Phone', k['scroll']), ('Errands', k['other']), ('Overslept', k['lost'])]
    viewport:
        scrollbars "vertical"
        mousewheel True
        draggable True
        xfill True
        yfill True
        vbox:
            xalign 0.5
            spacing 20
            null height 30
            text "THE YEAR IN REVIEW" style "ls_mono" size 18 color LS_HOT kerning 9 xalign 0.5
            text ls_q("%s'S YEAR" % r['name'].upper()) style "ls_head" size 120 outlines ls_fringe(4) xalign 0.5 substitute False
            frame:
                xalign 0.5
                xsize 1720
                padding (30, 20)
                background ls_glass()
                vbox:
                    spacing 8
                    text ls_q(r['verdict']).upper() style "ls_head" size 36 color LS_SUN outlines [] substitute False
                    for e in r['endings']:
                        text ls_q(e) style "ls_text" size 23 substitute False
            hbox:
                xalign 0.5
                spacing 20
                box_wrap True
                xsize 1760
                use ls_rbox("MONEY"):
                    text E.money(r['cash']) style "ls_head" size 64 color LS_SUN
                    text "IN THE BANK AT THE END" style "ls_mono" size 14
                    use ls_rline('Earned', E.money(r['earned']))
                    for c, v in r['spentBy'].items():
                        use ls_rline('Spent on %s' % c, E.money(v))
                    use ls_rline('Shifts worked', str(r['shifts']))
                    use ls_rline('Jobs held', ', '.join(r['jobsHeld']) or 'none')
                    if r['fired']:
                        use ls_rline('Fired from', ', '.join(r['fired']))
                use ls_rbox("WHO YOU BECAME"):
                    for st in r['stats']:
                        hbox:
                            xfill True
                            text st['name'].upper() style "ls_mono" size 16 color LS_PAPER
                            text ("●" * st['rank'] + "○" * (5 - st['rank'])) size 20 color LS_MINT xpos 200
                            text ls_q(st['title']) style "ls_text" size 18 color LS_DIM xalign 1.0 substitute False
                use ls_rbox("THE PEOPLE"):
                    if r['people']:
                        for p in r['people']:
                            use ls_rline(p['name'], 'Rank %d%s' % (p['rank'], ' ♥' if p['rank'] >= 10 else ''), p['color'])
                        if r['best']:
                            text ls_q("Closest to you: %s, %s." % (r['best']['name'], r['best']['title'].lower())) style "ls_text" size 20 substitute False
                    else:
                        text "You never really met anyone." style "ls_text" size 20
                    if r['gifts']:
                        use ls_rline('Gifts given', str(r['gifts']))
                use ls_rbox("WHERE THE TIME WENT"):
                    for n, v in kind_rows:
                        hbox:
                            spacing 10
                            text n style "ls_text" size 19 xsize 140
                            fixed:
                                xysize (300, 14)
                                yalign 0.5
                                add Solid("#fff4e618")
                                add Solid(LS_MINT) xsize max(1, int(300.0 * v / total))
                            text str(v) style "ls_mono" size 16 color LS_PAPER
                    if r['tempted']:
                        text ("The phone ate %d slots you meant to spend on something else." % r['tempted']) style "ls_text" size 19 color LS_DIM
                    text "MOST DONE" style "ls_mono" size 14 color LS_HOT
                    for n, c in r['topActivities']:
                        use ls_rline(n, '×%d' % c)
                use ls_rbox("LOVE"):
                    $ rr = r['romance']
                    if rr['partner']:
                        text ls_q("♥ " + rr['partner']['name']).upper() style "ls_head" size 40 color LS_HOT substitute False
                        use ls_rline('Days together', str(rr['partner']['days']))
                        use ls_rline('Dates', str(rr['partner']['dates']))
                        use ls_rline('Closeness', '%d/100' % rr['partner']['closeness'])
                    text ls_q(rr['line']) style "ls_text" size 20 substitute False
                    for h in rr['history']:
                        if h['ended']:
                            use ls_rline('💔 ' + h['name'], '%d days · %s' % (h['days'], 'you ended it' if h['ended'] == 'you' else 'they ended it'), LS_DIM)
                use ls_rbox("MOMENTS"):
                    use ls_rline('Holidays and events', str(len(r['events'])))
                    for m in r['moments']:
                        use ls_rline('★ ' + m['name'], E.day_label(m['day']))
                    for m in r['missed']:
                        use ls_rline('✗ Missed: ' + m['name'], E.day_label(m['day']), LS_DIM)
            hbox:
                xalign 0.5
                spacing 40
                use ls_go("New year", Start(), size=40)
                use ls_obutton("Title screen", MainMenu(confirm=False), size=28)
            null height 40


# Automated tests (game/tests/) set ls_test_act to pick something on the map or at a location.
default ls_test_act = None
screen ls_test_hook():
    if ls_test_act:
        timer 0.01 action [Return(ls_test_act), SetVariable('ls_test_act', None)]

# Scrollbars, bars and sliders in the theme.
style vscrollbar:
    xsize 4
    base_bar Solid("#fff4e618")
    thumb Solid("#ff5aa5")
    hover_thumb Solid("#ff8fc8")
    unscrollable "hide"
style scrollbar:
    ysize 4
    base_bar Solid("#fff4e618")
    thumb Solid("#ff5aa5")
    hover_thumb Solid("#ff8fc8")
    unscrollable "hide"
style slider:
    ysize 22
    base_bar Fixed(Transform(Solid("#fff4e640"), ysize=2, yalign=0.5))
    thumb Transform(Solid("#ff5aa5"), xysize=(8, 22))
    hover_thumb Transform(Solid("#fff4e6"), xysize=(8, 22))
style vslider:
    xsize 22
    base_bar Fixed(Transform(Solid("#fff4e640"), xsize=2, xalign=0.5))
    thumb Transform(Solid("#ff5aa5"), xysize=(22, 8))
    hover_thumb Transform(Solid("#fff4e6"), xysize=(22, 8))
style bar:
    ysize 6
    left_bar Solid("#ff5aa5")
    right_bar Solid("#fff4e620")
