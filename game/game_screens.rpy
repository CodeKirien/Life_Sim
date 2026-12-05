# The game's own screens: top bar, city map, location, result and day cards, banners, how to play, year in review.
# The phone is in phone.rpy. Ren'Py's standard screens (dialogue, menus, saves, preferences) are in screens.rpy.

define LS_INK = "#14111f"
define LS_INK2 = "#211c33"
define LS_INK3 = "#2f2847"
define LS_HOT = "#ff4f6d"
define LS_MINT = "#3ef0c0"
define LS_SUN = "#ffd84a"
define LS_PAPER = "#f6f1e7"
define LS_DIM = "#8b85a3"
define LS_FX = {'cost': "#ff4f6d", 'stat': "#3ef0c0", 'cash': "#ffd84a", 'gold': "#ffd84a", 'love': "#ff8fc8"}
define LS_WX = {'clear': '☀ CLEAR', 'rain': '☂ RAIN', 'snow': '❄ SNOW', 'hot': '🔥 HEAT WAVE'}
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


# ── Styles ─────────────────────────────────────────────

style ls_text is text:
    size 26
    color LS_PAPER
style ls_small is ls_text:
    size 20
    color LS_DIM
style ls_label is ls_text:
    size 18
    bold True
    color LS_DIM
style ls_h is ls_text:
    size 46
    bold True
    italic True
style ls_card is frame:
    background Solid("#211c33f2")
    padding (40, 32)
style ls_btn is button:
    background Solid(LS_INK3)
    hover_background Solid(LS_HOT)
    insensitive_background Solid("#1b1729")
    padding (20, 12)
style ls_btn_text is text:
    size 24
    bold True
    color LS_PAPER
    insensitive_color "#5d5775"
style ls_go is ls_btn:
    background Solid(LS_HOT)
    hover_background Solid("#ff7590")
style ls_go_text is ls_btn_text
style ls_chip is frame:
    padding (10, 4)
    background Solid("#00000066")
style ls_chip_text is text:
    size 17
    bold True


# A little colored tag: CHARM +2, −$40, ROSA ♥ ...
screen ls_chip(t, c=LS_MINT):
    frame:
        style "ls_chip"
        text ls_q(t) style "ls_chip_text" color c substitute False


screen ls_button(label, action, primary=False, size=24, sensitive=True):
    button:
        style ("ls_go" if primary else "ls_btn")
        action action
        sensitive sensitive
        text label style "ls_btn_text" size size


# ── The top bar ────────────────────────────────────────

screen hud():
    $ day = E.DAYS[gs['day']]
    $ ro = E.romance_summary(gs)
    $ unread = len([t for t in gs['texts'] if not t['read']])
    frame:
        xfill True
        ysize 104
        background Solid("#14111fee")
        padding (24, 10)
        hbox:
            yalign 0.5
            spacing 26
            hbox:
                spacing 10
                yalign 0.5
                vbox:
                    yalign 0.5
                    text day['monthName'][:3].upper() size 22 bold True color LS_SUN
                    text ("%02d" % day['dom']) size 54 bold True color LS_PAPER
                vbox:
                    yalign 0.5
                    text day['weekday'][:3].upper() size 26 bold True color LS_PAPER
                    text ("DAY %d/365 · %s" % (day['num'], day['season'].upper())) size 16 bold True color LS_DIM
            vbox:
                yalign 0.5
                spacing 8
                hbox:
                    spacing 6
                    for i, sl in enumerate(E.SLOTS):
                        frame:
                            padding (14, 6)
                            background Solid(LS_HOT if i == gs['slot'] else ("#2a2440" if i < gs['slot'] else LS_INK3))
                            text E.SLOT_NAME[sl].upper() size 16 bold True color (LS_PAPER if i >= gs['slot'] else "#5d5775")
                $ chips = ([('RENT DUE', LS_HOT)] if day['rent'] else []) + [(ev['name'].upper(), LS_SUN) for ev in day['events']]
                $ chips += [(LS_WX.get(day['weather'], day['weather']), LS_PAPER)] + [(b['label'], LS_MINT) for b in E.bonus_rules_for(day)[:2]]
                hbox:
                    spacing 6
                    for c in chips[:5]:
                        use ls_chip(c[0], c[1])
        hbox:
            xalign 1.0
            yalign 0.5
            spacing 14
            if ro['partner']:
                $ pdef = E.PEOPLE[ro['partner']]
                button:
                    yalign 0.5
                    padding (12, 8)
                    background Solid("#00000055")
                    hover_background Solid(LS_INK3)
                    action [SetVariable('ls_phone_tab', 'love'), Show('phone')]
                    tooltip "Closeness with %s" % pdef['short']
                    vbox:
                        spacing 4
                        text ("♥ " + pdef['short'].upper()) size 18 bold True color pdef['color']
                        fixed:
                            xysize (130, 8)
                            add Solid("#ffffff22")
                            add Solid(pdef['color']) xsize max(1, int(130 * ro['closeness'] / 100.0))
            vbox:
                yalign 0.5
                text E.money(gs['cash']) size 34 bold True color (LS_HOT if gs['cash'] < 0 else LS_SUN) xalign 1.0
                text ls_next_bill() size 15 bold True color LS_DIM xalign 1.0
            button:
                style "ls_btn"
                yalign 0.5
                action Show('phone')
                text ("📱 PHONE" + (" (%d)" % unread if unread else "")) style "ls_btn_text" size 22
            button:
                style "ls_btn"
                yalign 0.5
                action ShowMenu('save')
                text "☰" style "ls_btn_text" size 26
    key "p" action Show('phone')
    key "P" action Show('phone')


# ── The city map ───────────────────────────────────────

define LS_MAP_W = 1300
define LS_MAP_H = 940

screen city_map():
    tag ls_main
    use ls_test_hook
    $ at = ls_by_loc(ls_opts)
    default sel = ls_default_sel(ls_opts)
    $ shifts = E.shifts_at(gs, gs['day'], E.SLOTS[gs['slot']])
    $ work_loc = next((o['loc'] for o in ls_opts if o['kind'] == 'shift'), None)
    add Solid(LS_INK)
    fixed:
        xpos 20
        ypos 120
        xysize (LS_MAP_W, LS_MAP_H)
        add ('city ' + ls_tod)
        frame:
            xpos 24
            ypos 20
            padding (18, 8)
            background Solid(LS_HOT)
            text ("%s · WHERE TO?" % E.SLOT_NAME[E.SLOTS[gs['slot']]].upper()) size 28 bold True italic True color LS_PAPER
        for l in LD.locations:
            $ lst = at.get(l['id'], [])
            $ ppl = ls_pin_people(lst)
            button:
                xpos int(l['x'] * LS_MAP_W / 100.0)
                ypos int(l['y'] * LS_MAP_H / 100.0)
                xanchor 0.5
                yanchor 0.5
                padding (10, 6)
                background Solid(LS_HOT if l['id'] == sel else (LS_SUN if l['id'] == work_loc else ("#211c33e6" if lst else "#14111f99")))
                hover_background Solid(LS_HOT)
                hovered SetScreenVariable('sel', l['id'])
                action (Return(('loc', l['id'])) if lst else SetScreenVariable('sel', l['id']))
                hbox:
                    spacing 6
                    text l['icon'] size 22 yalign 0.5
                    text l['name'] size 17 bold True yalign 0.5 color ((LS_INK if l['id'] == work_loc and l['id'] != sel else LS_PAPER) if lst else "#6f6988")
                    if any(o['kind'] == 'date' for o in lst):
                        text "♥" size 20 bold True color LS_FX['love'] yalign 0.5
                    if any(o['kind'] == 'shift' for o in lst):
                        text "$" size 20 bold True color (LS_INK if l['id'] == work_loc else LS_SUN) yalign 0.5
                    if any(o['kind'] in LS_SPECIAL and not o.get('locked') for o in lst):
                        text "★" size 20 bold True color LS_SUN yalign 0.5
                    for pid in ppl:
                        $ met = gs['people'][pid]['met']
                        frame:
                            xysize (28, 28)
                            padding (0, 0)
                            yalign 0.5
                            background Solid(E.PEOPLE[pid]['color'] if met else "#2a2440")
                            text (E.PEOPLE[pid]['short'][0] if met else "?") size 18 bold True color LS_INK xalign 0.5 yalign 0.5
    # The side panel: what's at the selected place, and what's on right now.
    $ l = E.LOCS[sel]
    $ lst = at.get(sel, [])
    $ plans = [o for o in ls_opts if o['kind'] in ('shift', 'date', 'moment', 'invite', 'interview', 'event')]
    vbox:
        xpos 1340
        ypos 120
        xsize 560
        spacing 16
        frame:
            style "ls_card"
            xfill True
            padding (28, 24)
            vbox:
                spacing 10
                hbox:
                    spacing 14
                    text l['icon'] size 44
                    vbox:
                        text l['name'].upper() size 32 bold True italic True color LS_PAPER
                        text l['district'] size 18 bold True color LS_DIM
                text ls_q(l['blurb']) size 21 color "#cfc8e0" substitute False
                if lst:
                    for o in lst[:7]:
                        text ls_q(ls_kind_mark(o) + o['label']) size 21 bold True color (("#5d5775") if o.get('locked') else (LS_SUN if o['kind'] in LS_SPECIAL else LS_PAPER)) substitute False
                    if len(lst) > 7:
                        text ("+%d more" % (len(lst) - 7)) size 19 color LS_DIM
                    null height 6
                    use ls_button("GO TO %s ▸" % l['name'].upper(), Return(('loc', sel)), primary=True, size=22)
                else:
                    text "Nothing to do here right now." size 21 color LS_DIM
        if plans:
            frame:
                style "ls_card"
                xfill True
                padding (28, 20)
                vbox:
                    spacing 6
                    text "RIGHT NOW" style "ls_label" color LS_SUN
                    for o in plans[:6]:
                        textbutton ls_q(ls_kind_mark(o) + o['label'] + "  ·  " + E.LOCS[o['loc']]['name']):
                            action Return(('loc', o['loc']))
                            hovered SetScreenVariable('sel', o['loc'])
                            text_size 20
                            text_bold True
                            text_color (LS_DIM if o.get('locked') else LS_PAPER)
                            text_hover_color LS_HOT
                            substitute False
                            padding (0, 2)
        if shifts:
            frame:
                background Solid("#ff4f6d33")
                padding (20, 14)
                xfill True
                text ("You have a shift at %s. Going anywhere else means calling out." % shifts[0]['def']['employer']) size 20 bold True color LS_PAPER
    use hud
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
    $ xs = {1: [0.32], 2: [0.18, 0.46], 3: [0.12, 0.34, 0.56]}.get(len(ppl), [])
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
            add (Transform(img, matrixcolor=BrightnessMatrix(-1.0)) if not met else img)
        frame:
            xalign xs[i]
            ypos 190
            padding (14, 6)
            background Solid(E.PEOPLE[pid]['color'] if met else LS_INK3)
            text ls_q(o['label']) size 20 bold True color LS_INK substitute False
    frame:
        xpos 24
        ypos 124
        padding (22, 10)
        background Solid("#14111fdd")
        hbox:
            spacing 14
            text loc['icon'] size 44 yalign 0.5
            vbox:
                text loc['name'].upper() size 34 bold True italic True color LS_PAPER
                text ("%s · %s" % (loc['district'], E.SLOT_NAME[E.SLOTS[gs['slot']]])) size 18 bold True color LS_DIM
    frame:
        style "ls_card"
        xpos 1260
        ypos 120
        xsize 640
        ymaximum 940
        padding (28, 24)
        vbox:
            spacing 12
            text ("WHO'S COMING?" if ls_picking else ("TOO LATE" if forced else "WHAT'S THE MOVE?")) size 30 bold True italic True color LS_HOT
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
                    ymaximum 720
                    scrollbars ("vertical" if len(here) > 6 else None)
                    mousewheel True
                    vbox:
                        spacing 8
                        for o in here:
                            use ls_option_button(ls_kind_mark(o) + o['label'], o.get('fx') or [], ls_pick(o), locked=o.get('locked'), reason=o.get('reason'), desc=o.get('desc'))
            else:
                text "Nothing to do here right now." size 22 color LS_DIM
            if not forced:
                null height 4
                use ls_button("◂ BACK TO MAP  (ESC)", [SetVariable('ls_picking', None), Return(('map',))], size=20)
    use hud
    if not forced:
        key "K_ESCAPE" action [SetVariable('ls_picking', None), Return(('map',))]


screen ls_option_button(label, fx, action, locked=False, reason=None, desc=None):
    button:
        xfill True
        padding (18, 12)
        background Solid("#1b1729" if locked else LS_INK3)
        hover_background Solid("#1b1729" if locked else LS_HOT)
        action action
        vbox:
            spacing 6
            text ls_q(label) size 23 bold True color ("#5d5775" if locked else LS_PAPER) substitute False
            if desc and not locked:
                text ls_q(desc) size 17 color "#b5aecb" substitute False
            hbox:
                spacing 6
                box_wrap True
                for f in fx:
                    use ls_chip(f['t'], LS_FX.get(f['c'], LS_PAPER))
                if locked and reason:
                    use ls_chip(reason.upper(), LS_HOT)


# ── Cards and banners ──────────────────────────────────

screen scene_banner(b, color=LS_HOT):
    zorder 90
    frame:
        at ls_banner_in
        xpos 0
        ypos 60
        padding (40, 14, 60, 18)
        background Solid(LS_INK)
        vbox:
            text ls_q(b['k']) size 22 bold True color color substitute False
            text ls_q(b['n'].upper()) size 48 bold True italic True color LS_PAPER substitute False
            if b.get('tt'):
                text ls_q(b['tt']) size 20 bold True color LS_DIM substitute False
    timer 3.2 action Hide('scene_banner')

transform ls_banner_in:
    xoffset -700
    easein 0.35 xoffset 0
    on hide:
        easeout 0.3 xoffset -800

transform ls_pop:
    alpha 0.0 zoom 0.9
    easein 0.25 alpha 1.0 zoom 1.0


screen ls_big_card(a, b, c, color):
    modal True
    zorder 80
    button:
        xfill True
        yfill True
        background Solid("#14111fb0")
        action Return()
        frame:
            at ls_pop
            xalign 0.5
            yalign 0.45
            padding (80, 40)
            background Solid(LS_INK)
            vbox:
                spacing 6
                xalign 0.5
                text ls_q(a) size 30 bold True color color xalign 0.5 substitute False
                text ls_q(b) size 96 bold True italic True color LS_PAPER xalign 0.5 substitute False
                text ls_q(c) size 24 bold True color LS_DIM xalign 0.5 substitute False
    key "dismiss" action Return()


screen rank_card(r):
    $ pdef = E.PEOPLE[r['pid']]
    $ a = "💗 YOU'RE DATING" if r.get('romance') == 'dating' else ("NEW CONNECTION" if r['rank'] == 1 else "♥ BOND DEEPENED")
    use ls_big_card(a, pdef['short'].upper(), ("RANK 10 · MAX" if r['rank'] >= 10 else "RANK %d" % r['rank']) + " · " + pdef['title'].upper(), pdef['color'])


screen date_card(r):
    $ pdef = E.PEOPLE[r['pid']]
    $ ms = {'first': 'FIRST DATE', 'kiss': 'FIRST KISS', 'night': 'A NIGHT TOGETHER'}
    $ a = ("💗 " + ms[r['milestone']]) if r['milestone'] else ("🤫 A SECRET DATE" if r['closeness'] is None else "♥ DATE NIGHT")
    $ pref = {'loves': "%s LOVED THIS SPOT" % pdef['short'].upper(), 'hates': "NOT %s'S KIND OF PLACE" % pdef['short'].upper()}.get(r['pref'], '')
    $ c = ("CLOSENESS %d/100 (%s%d)" % (r['closeness'], '+' if r['gain'] >= 0 else '', r['gain'])) if r['closeness'] is not None else "NOBODY SAW. PROBABLY."
    use ls_big_card(a, pdef['short'].upper(), c + (" · " + pref if pref else ""), pdef['color'])


screen result_card(res):
    modal True
    zorder 70
    add Solid("#14111f80")
    frame:
        style "ls_card"
        at ls_pop
        xalign 0.5
        yalign 0.5
        xsize 1100
        vbox:
            spacing 14
            text ls_q(res['title'].upper()) style "ls_h" substitute False
            if res['place']:
                text ls_q(res['place']) size 22 bold True color LS_DIM substitute False
            hbox:
                spacing 8
                box_wrap True
                for t, c in ls_result_chips(res):
                    use ls_chip(t, c)
            for n in res['notes']:
                text ls_q(E.fill(n, {'name': gs['name']})) size 23 color LS_PAPER substitute False
            null height 6
            use ls_button("CONTINUE", Return(), primary=True)
    key "dismiss" action Return()


screen day_card(de):
    modal True
    zorder 70
    $ day = E.DAYS[min(gs['day'], len(E.DAYS) - 1)]
    $ new_texts = len([t for t in gs['texts'] if not t['read'] and t['day'] == gs['day']])
    $ pl = gs['romance']['planned']
    frame:
        style "ls_card"
        at ls_pop
        xalign 0.5
        yalign 0.5
        xsize 1000
        vbox:
            spacing 12
            text "LIGHTS OUT · YOU SLEEP" style "ls_label" color LS_HOT
            if gs['ended']:
                text ("EVICTED" if gs['ended'] == 'evicted' else "THE YEAR IS OVER") size 80 bold True italic True color LS_PAPER
            else:
                hbox:
                    spacing 24
                    text ("%02d" % day['dom']) size 120 bold True italic True color LS_SUN
                    vbox:
                        yalign 0.5
                        text day['weekday'].upper() size 50 bold True italic True color LS_PAPER
                        text ("%s · DAY %d · %s" % (day['monthName'], day['num'], LS_WX.get(day['weather'], ''))) size 22 bold True color LS_DIM
                hbox:
                    spacing 8
                    box_wrap True
                    if day['rent']:
                        use ls_chip('RENT DUE TONIGHT', LS_HOT)
                    for ev in day['events']:
                        use ls_chip(ev['name'].upper(), LS_SUN)
                    for b in E.bonus_rules_for(day):
                        use ls_chip(b['label'], LS_MINT)
            for n in de['notes'] + de['morning']:
                text ls_q("· " + n) size 22 color LS_PAPER substitute False
            if not gs['ended'] and pl and pl['day'] == gs['day']:
                text ls_q("♥ Date with %s today · %s · %s" % (E.PEOPLE[pl['pid']]['short'], E.SLOT_NAME[pl['slot']], E.DATES[pl['spot']]['name'])) size 23 bold True color LS_FX['love'] substitute False
            if new_texts:
                text ("📱 %d new text%s" % (new_texts, 's' if new_texts > 1 else '')) size 23 bold True color LS_MINT
            if gs['overslept'] and not gs['ended']:
                text "😴 You're going to sleep through this morning." size 23 bold True color LS_SUN
            null height 6
            use ls_button("LOOK BACK" if gs['ended'] else "WAKE UP", Return(), primary=True)
    key "dismiss" action Return()


# ── How to play ────────────────────────────────────────

screen how_to_play():
    modal True
    zorder 75
    add Solid("#14111fc0")
    frame:
        style "ls_card"
        xalign 0.5
        yalign 0.5
        xsize 1300
        vbox:
            spacing 16
            text "HOW TO PLAY" style "ls_h" color LS_HOT
            text "One year in a new city" size 22 bold True color LS_DIM
            text "Every day has four slots: {b}Morning, Afternoon, Evening and Late Night{/b}. Each slot, pick a place on the {b}city map{/b}, then pick what to do there. You can't do everything. The year you end up with reflects what you chose." size 24
            text "{b}Money:{/b} rent is due on the 1st, bills on the 15th, groceries every Monday. Get a job from the phone's JOBS tab. Shifts are fixed: skip one and you get a strike. Three strikes and you're fired." size 24
            text "{b}Stats:{/b} six social stats with five ranks each. They unlock jobs, activities and people's later stories. Watch for bonus days, like rain doubling Knowledge." size 24
            text "{b}People:{/b} their faces show on the map where they hang out. Spend time with someone to get closer. When they're ready, your next hangout plays their next story scene. What you say matters." size 24
            text "{b}Romance:{/b} some people might be into you. Choices marked 💗 are flirting. At Rank 9 you can tell them how you feel. Then plan dates from the phone. One partner at a time: flirting or dating on the side can get you caught." size 24
            text "{b}The phone{/b} (P) has texts, bank, jobs, calendar, a weekly planner, stats and people. Late nights cost you the next morning. Scroll back to reread dialogue; choices can't be undone." size 24
            null height 4
            use ls_button("GOT IT", Return(), primary=True)
    key "K_RETURN" action Return()


# ── The year in review ─────────────────────────────────

screen ls_rbox(title, w=560):
    frame:
        style "ls_card"
        xsize w
        padding (26, 20)
        vbox:
            spacing 6
            text title style "ls_label" color LS_HOT size 22
            transclude

screen ls_rline(a, b, color=LS_PAPER):
    hbox:
        xfill True
        text ls_q(a) size 20 color color substitute False
        text ls_q(b) size 20 bold True color color xalign 1.0 substitute False

screen review_screen(r):
    modal True
    add Solid(LS_INK)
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
            text ls_q("%s'S YEAR" % r['name'].upper()) size 90 bold True italic True color LS_PAPER xalign 0.5 substitute False
            frame:
                xalign 0.5
                xsize 1720
                padding (30, 20)
                background Solid(LS_INK2)
                vbox:
                    spacing 8
                    text ls_q(r['verdict']) size 28 bold True color LS_SUN substitute False
                    for e in r['endings']:
                        text ls_q(e) size 23 color LS_PAPER substitute False
            hbox:
                xalign 0.5
                spacing 20
                box_wrap True
                xsize 1760
                use ls_rbox("MONEY"):
                    text E.money(r['cash']) size 56 bold True color LS_SUN
                    text "IN THE BANK AT THE END" size 16 bold True color LS_DIM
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
                            text st['name'].upper() size 20 bold True
                            text ("●" * st['rank'] + "○" * (5 - st['rank'])) size 20 color LS_MINT xpos 220
                            text ls_q(st['title']) size 18 color LS_DIM xalign 1.0 substitute False
                use ls_rbox("THE PEOPLE"):
                    if r['people']:
                        for p in r['people']:
                            use ls_rline(p['name'], 'Rank %d%s' % (p['rank'], ' ♥' if p['rank'] >= 10 else ''), p['color'])
                        if r['best']:
                            text ls_q("Closest to you: %s, %s." % (r['best']['name'], r['best']['title'].lower())) size 20 substitute False
                    else:
                        text "You never really met anyone." size 20
                    if r['gifts']:
                        use ls_rline('Gifts given', str(r['gifts']))
                use ls_rbox("WHERE THE TIME WENT"):
                    for n, v in kind_rows:
                        hbox:
                            spacing 10
                            text n size 19 xsize 140
                            fixed:
                                xysize (300, 14)
                                yalign 0.5
                                add Solid("#ffffff18")
                                add Solid(LS_MINT) xsize max(1, int(300.0 * v / total))
                            text str(v) size 19 bold True
                    if r['tempted']:
                        text ("The phone ate %d slots you meant to spend on something else." % r['tempted']) size 19 color LS_DIM
                    text "MOST DONE" style "ls_label" color LS_HOT
                    for n, c in r['topActivities']:
                        use ls_rline(n, '×%d' % c)
                use ls_rbox("LOVE"):
                    $ rr = r['romance']
                    if rr['partner']:
                        text ls_q("♥ " + rr['partner']['name']) size 30 bold True color rr['partner']['color'] substitute False
                        use ls_rline('Days together', str(rr['partner']['days']))
                        use ls_rline('Dates', str(rr['partner']['dates']))
                        use ls_rline('Closeness', '%d/100' % rr['partner']['closeness'])
                    text ls_q(rr['line']) size 20 substitute False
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
                spacing 16
                use ls_button("NEW YEAR", Start(), primary=True)
                use ls_button("TITLE", MainMenu(confirm=False))
            null height 40


# Automated tests (game/tests/) set ls_test_act to pick something on the map or at a location.
default ls_test_act = None
screen ls_test_hook():
    if ls_test_act:
        timer 0.01 action [Return(ls_test_act), SetVariable('ls_test_act', None)]

# Scrollbars, bars and sliders in the game's palette (the template's images are only a fallback).
style vscrollbar:
    xsize 10
    base_bar Solid("#2a2440")
    thumb Solid("#ff4f6d")
    hover_thumb Solid("#ff95a7")
    unscrollable "hide"
style scrollbar:
    ysize 10
    base_bar Solid("#2a2440")
    thumb Solid("#ff4f6d")
    hover_thumb Solid("#ff95a7")
    unscrollable "hide"
style slider:
    ysize 24
    base_bar Frame(Solid("#2a2440"), 0, 0)
    thumb Solid("#ff4f6d")
    thumb_offset 6
    hover_thumb Solid("#ff95a7")
style vslider:
    xsize 24
    base_bar Solid("#2a2440")
    thumb Solid("#ff4f6d")
    hover_thumb Solid("#ff95a7")
style bar:
    ysize 24
    left_bar Solid("#ff4f6d")
    right_bar Solid("#2a2440")
