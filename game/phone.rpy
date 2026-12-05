# The phone: texts, bank, jobs, calendar, planner, stats, people, and love. Opens over the map (P, or the top bar button).

default ls_phone_tab = 'texts'
default ls_phone_thread = None
default ls_phone_month = None
default ls_phone_pick = None
default ls_phone_msg = ''
default ls_phone_dates_for = None

define LS_TABS = [('texts', 'TEXTS'), ('bank', 'BANK'), ('jobs', 'JOBS'), ('cal', 'CAL'), ('plan', 'PLAN'), ('stats', 'STATS'), ('people', 'PEOPLE'), ('love', '♥ LOVE')]
define LS_MARK_COLORS = {'rent': "#ff5aa5", 'event': "#ffc56b", 'bday': "#ff8fc8", 'shift': "#7ff0e6", 'invite': "#ff8fc8", 'moment': "#ff8fc8", 'person': "#a99fb8", 'done': "#6d6380"}

init -5 python:
    def ls_phone_go(tab):
        global ls_phone_tab, ls_phone_thread, ls_phone_msg, ls_phone_dates_for
        ls_phone_tab, ls_phone_thread, ls_phone_msg, ls_phone_dates_for = tab, None, '', None

    def ls_phone_act(fn, *args, **kw):
        """Run an engine call from the phone. A string back from the engine is an error message to show."""
        global ls_phone_msg
        err = fn(gs, *args)
        ls_phone_msg = err or kw.get('ok', '')
        ls_refresh()

    def ls_open_thread(frm):
        global ls_phone_thread
        ls_phone_thread = frm
        for t in gs['texts']:
            if t['from'] == frm:
                t['read'] = True

    def ls_threads():
        last = {}
        for t in gs['texts']:
            last[t['from']] = t
        return sorted(last.values(), key=lambda t: -t['id'])

    def ls_months():
        out = []
        for d in E.DAYS:
            if d['month'] not in out:
                out.append(d['month'])
        return out

    def ls_day_markers(d):
        day = E.DAYS[d]
        m = []
        if day['rent']:
            m.append(('rent', '$ RENT'))
        for e in day['events']:
            m.append(('event', e['name']))
        for df in LD.people:
            if gs['people'][df['id']]['met'] and df['birthday'][5:] == day['iso'][5:]:
                m.append(('bday', u'🎂 ' + df['short']))
        for sl in E.SLOTS:
            for it in E.slot_plan(gs, d, sl):
                if it['c'] == 'shift':
                    m.append(('shift', u'● ' + it['t']))
                if it['c'] in ('invite', 'moment'):
                    m.append((it['c'], u'★ ' + it['t']))
        return m

    def ls_day_off_choices(j):
        out = []
        for d in range(gs['day'] + LD.config['daysOffNotice'], min(len(E.DAYS), gs['day'] + 28)):
            if any(any(x['job']['id'] == j['def']['id'] for x in E.shifts_at(gs, d, sl)) for sl in E.SLOTS) and d not in j['held']['daysOff']:
                out.append(d)
        return out

    def ls_pay_text(df):
        t = '%s/shift' % E.money(df['pay'])
        if df.get('tips'):
            t += ' + tips (better with %s)' % E.STAT[df['tips']['stat']]['name']
        if df.get('holidays') == 'paid':
            t += ' · paid holidays'
        elif df.get('holidays') == 'closed':
            t += ' · closed holidays'
        return t

    def ls_where(df):
        parts = []
        for sp in df['spots']:
            p = '%s %s at %s' % ('/'.join(E.WEEKDAYS[d][:3] for d in sp['days']), '/'.join(E.SLOT_NAME[s] for s in sp['slots']), sp['place'])
            if sp.get('seasons'):
                p += ' (%s)' % '/'.join(sp['seasons'])
            parts.append(p)
        return '; '.join(parts)

    def ls_stat_raisers(sid):
        acts = sorted([a for a in LD.activities if (a.get('gains') or {}).get(sid)], key=lambda a: -a['gains'][sid])
        return ', '.join(a['name'] for a in acts[:5])

    def ls_romance_line(pid):
        df, p, r = E.PEOPLE[pid], gs['people'][pid], gs['romance']
        if not df.get('romanceable'):
            return None
        if r['partner'] == pid:
            return u'♥ Dating'
        if pid in r['exes']:
            return u'💔 Your ex'
        if p['rank'] < 3:
            return None
        return u'💗 Might be into you' if E.interested(gs, pid) else 'Just friends, by the look of it'

    def ls_love_status(p):
        if p['ex']:
            return u"💔 Your ex. That door's closed this year."
        if p['rank'] < 3:
            return "You don't know them well enough yet."
        if not p['interested']:
            return 'Not into you that way. A good friend, though.'
        if p['rank'] < 9:
            return u'💗 Might be into you. (Rank %d/9%s)' % (p['rank'], ' · flirted %d×' % p['flirts'] if p['flirts'] else '')
        return u"💗 Into you. It's obvious."

    def ls_plan(pid, o, secret=False):
        global ls_phone_msg, ls_phone_dates_for
        err = E.plan_date(gs, pid, o['spot'], o['day'], o['slot'])
        ls_phone_dates_for = None
        ls_phone_msg = err or ('%s date set: %s. Show up at %s on the map.' % ('Secret' if secret else 'A', o['label'], E.LOCS[o['loc']]['name']))
        ls_refresh()

    def ls_confess(pid):
        sc = E.confess(gs, pid)
        if not sc:
            return None
        renpy.hide_screen('phone')
        return ('phone_scene', sc)

    def ls_break_up():
        sc = E.break_up(gs)
        if not sc:
            return None
        renpy.hide_screen('phone')
        return ('phone_scene', sc)

    def ls_close_phone():
        global ls_phone_thread
        ls_phone_thread = None
        ls_refresh()
        renpy.hide_screen('phone')
        renpy.restart_interaction()


screen phone():
    modal True
    zorder 60
    $ unread = len([t for t in gs['texts'] if not t['read']])
    $ tab_name = dict(LS_TABS)[ls_phone_tab].replace('♥ ', '')
    button:
        xfill True
        yfill True
        background Solid("#0e0816c8")
        action Function(ls_close_phone)
    vbox:
        xpos 130
        ypos 440
        spacing 10
        text "← → SWITCH APPS" style "ls_mono" size 15
        text "ESC / P PUT IT AWAY" style "ls_mono" size 15
    vbox:
        xanchor 1.0
        xpos 1790
        ypos 440
        spacing 10
        text "♥ = A SPOT THEY LOVE" style "ls_mono" size 15 xalign 1.0
        text "DATES RAISE CLOSENESS" style "ls_mono" size 15 xalign 1.0
    frame:
        at ls_phone_in
        xalign 0.5
        ypos 40
        xsize 1000
        ysize 1000
        padding (0, 0)
        background Frame("gui/d/phone.png", 50, 50)
        # Status bar and the notch.
        add Solid("#07040b") xalign 0.5 ypos 16 xysize (150, 30)
        text ("%s" % E.SLOT_NAME[E.SLOTS[min(gs['slot'], 3)]].upper()) style "ls_mono" size 14 color LS_PAPER xpos 48 ypos 20
        textbutton "✕ CLOSE":
            xanchor 1.0
            xpos 952
            ypos 12
            action Function(ls_close_phone)
            background None
            text_style "ls_mono"
            text_size 14
            text_color LS_PAPER
            text_hover_color LS_HOT
        # Header: today, the app, money.
        vbox:
            xpos 48
            ypos 70
            text ls_cap(E.day_label(gs['day'])) style "ls_mono" size 15 substitute False
            text tab_name style "ls_head" size 56 outlines ls_fringe(3)
        text E.money(gs['cash']) style "ls_head" size 42 color (LS_HOT if gs['cash'] < 0 else LS_SUN) outlines [] xanchor 1.0 xpos 952 ypos 92
        # The apps.
        hbox:
            xalign 0.5
            ypos 160
            spacing 2
            for tid, tname in LS_TABS:
                $ on = ls_phone_tab == tid
                button:
                    padding (12, 12)
                    background None
                    foreground (Transform(Solid(LS_HOT), ysize=3, yalign=1.0) if on else None)
                    action Function(ls_phone_go, tid)
                    text (tname + (" %d" % unread if tid == 'texts' and unread else "")) style "ls_mono" size 14 kerning 2 color (LS_HOT if on else LS_DIM) hover_color LS_PAPER
        add Solid(LS_LINE) xsize 1000 ysize 2 ypos 212
        viewport:
            xpos 48
            ypos 226
            xsize 904
            ysize 744
            scrollbars "vertical"
            mousewheel True
            draggable True
            yinitial (1.0 if ls_phone_tab == 'texts' and ls_phone_thread else 0.0)
            vbox:
                xsize 892
                spacing 12
                null height 4
                if ls_phone_msg:
                    frame:
                        xfill True
                        padding (16, 10)
                        background Frame("gui/d/outline.png", 4, 4)
                        text ls_q(ls_phone_msg) style "ls_text" size 20 color LS_MINT substitute False
                if ls_phone_tab == 'texts':
                    use phone_texts
                elif ls_phone_tab == 'bank':
                    use phone_bank
                elif ls_phone_tab == 'jobs':
                    use phone_jobs
                elif ls_phone_tab == 'cal':
                    use phone_cal
                elif ls_phone_tab == 'plan':
                    use phone_plan
                elif ls_phone_tab == 'stats':
                    use phone_stats
                elif ls_phone_tab == 'people':
                    use phone_people
                elif ls_phone_tab == 'love':
                    use phone_love
                null height 20
        add Solid("#fff4e680") xalign 0.5 yalign 1.0 yoffset -12 xysize (160, 5)
    key "K_ESCAPE" action Function(ls_close_phone)
    key "p" action Function(ls_close_phone)
    key "P" action Function(ls_close_phone)
    key "K_RIGHT" action Function(ls_phone_go, LS_TABS[([t for t, _ in LS_TABS].index(ls_phone_tab) + 1) % len(LS_TABS)][0])
    key "K_LEFT" action Function(ls_phone_go, LS_TABS[([t for t, _ in LS_TABS].index(ls_phone_tab) - 1) % len(LS_TABS)][0])

transform ls_phone_in:
    yoffset 60 alpha 0.0
    easein 0.25 yoffset 0 alpha 1.0


screen ls_h4(t):
    text ls_cap(t) style "ls_mono" size 15 color LS_HOT substitute False


screen ls_pcard(color=LS_INK3):
    frame:
        xfill True
        padding (26, 18)
        background Frame("gui/d/glass.png", 8, 8)
        foreground Transform(Solid(color), xsize=4)
        vbox:
            spacing 6
            xfill True
            transclude


screen phone_texts():
    if ls_phone_thread:
        textbutton ls_q("← " + E.contact_name(ls_phone_thread)) action SetVariable('ls_phone_thread', None) text_size 24 text_bold True text_color LS_SUN substitute False
        for t in [x for x in gs['texts'] if x['from'] == ls_phone_thread]:
            frame:
                xmaximum 760
                padding (20, 14)
                background Frame("gui/d/glass.png", 8, 8)
                vbox:
                    spacing 6
                    text ls_q(E.day_label(t['day'])) size 15 bold True color LS_DIM substitute False
                    text ls_q(t['body']) size 22 substitute False
                    if t['action'] and t['action'].get('type') == 'offer':
                        if t['action'].get('done'):
                            text t['action']['done'].upper() size 18 bold True color LS_DIM
                        elif any(o['id'] == t['action']['offer'] for o in gs['offers']):
                            hbox:
                                spacing 10
                                use ls_button("ACCEPT", Function(ls_phone_act, E.answer_offer, t['action']['offer'], True, ok='Shift accepted.'), primary=True, size=20)
                                use ls_button("DECLINE", Function(ls_phone_act, E.answer_offer, t['action']['offer'], False, ok='Declined.'), size=20)
                        else:
                            text "EXPIRED" size 18 bold True color LS_DIM
    else:
        $ threads = ls_threads()
        if not threads:
            text "No messages." size 22 color LS_DIM
        for t in threads:
            $ n = len([x for x in gs['texts'] if x['from'] == t['from'] and not x['read']])
            button:
                xfill True
                padding (20, 12)
                background Frame("gui/d/glass.png", 8, 8)
                hover_background Frame("gui/d/outline_pink.png", 4, 4)
                action Function(ls_open_thread, t['from'])
                hbox:
                    xfill True
                    vbox:
                        xmaximum 760
                        text ls_q(E.contact_name(t['from'])) size 24 bold True color (E.PEOPLE[t['from']]['color'] if t['from'] in E.PEOPLE else LS_PAPER) substitute False
                        text ls_q(t['body'][:110] + ('…' if len(t['body']) > 110 else '')) size 19 color LS_DIM substitute False
                    if n:
                        frame:
                            xalign 1.0
                            yalign 0.5
                            padding (10, 4)
                            background Solid(LS_HOT)
                            text str(n) size 18 bold True


screen phone_bank():
    use ls_h4("BALANCE")
    text E.money(gs['cash']) size 64 bold True color (LS_HOT if gs['cash'] < 0 else LS_SUN)
    if gs['missedRents']:
        text ("Rent missed %d× in a row. %d means eviction." % (gs['missedRents'], LD.config['evictAfterMissedRents'])) size 22 bold True color LS_HOT
    use ls_h4("COMING UP (31 DAYS)")
    for b in E.upcoming_bills(gs):
        use ls_rline(E.day_label(b['day']) + "   " + b['label'], '−' + E.money(b['amount']), LS_PAPER)
    use ls_h4("THIS YEAR")
    use ls_rline('Earned', E.money(gs['log']['earned']), LS_SUN)
    for c, v in gs['log']['spentBy'].items():
        use ls_rline('Spent on %s' % c, '−' + E.money(v), LS_PAPER)
    use ls_h4("RECENT")
    if not gs['ledger']:
        text "Nothing yet." size 20 color LS_DIM
    for l in gs['ledger'][:40]:
        use ls_rline(E.day_label(l['day']) + "   " + l['label'], ('' if l['amount'] < 0 else '+') + E.money(l['amount']), LS_HOT if l['amount'] < 0 else LS_MINT)


screen phone_jobs():
    $ listings = E.job_listings(gs)
    $ held = [j for j in listings if j['held']]
    $ opened = [j for j in listings if not j['held']]
    use ls_h4("YOUR JOBS (%d/%d)" % (len(held), LD.config['maxJobs']))
    if not held:
        text "No job yet. Rent is due on the 1st." size 21 color LS_DIM
    for j in held:
        $ h = j['held']
        $ d = j['def']
        $ offs = ls_day_off_choices(j)
        use ls_pcard(LS_MINT):
            hbox:
                xfill True
                text ls_q("%s %s" % (d['icon'], h['title'])) size 26 bold True substitute False
                text ("%d shifts" % h['shifts']) size 18 color LS_DIM xalign 1.0
            text ls_q("%s · %s" % (d['employer'], d['boss'])) size 19 color LS_DIM substitute False
            text ls_q("Shifts: " + j['shiftText']) size 20 substitute False
            text ls_q("Pay: " + ls_pay_text(d) + (" (+%s raise)" % E.money(h['raise']) if h['raise'] else '')) size 20 substitute False
            text ("Strikes: %d / %d" % (h['strikes'], LD.config['strikesToFire'])) size 20 color (LS_HOT if h['strikes'] else LS_PAPER)
            $ upcoming_off = [x for x in h['daysOff'] if x >= gs['day']]
            if upcoming_off:
                text ("Days off: " + ', '.join(E.day_label(x) for x in upcoming_off)) size 20
            if offs:
                text "Ask for a day off:" size 18 bold True color LS_DIM
                hbox:
                    spacing 6
                    box_wrap True
                    for x in offs[:8]:
                        use ls_button(E.day_label(x), Function(ls_phone_act, E.request_day_off, d['id'], x, ok='Day off approved: %s.' % E.day_label(x)), size=17)
            hbox:
                spacing 10
                use ls_button("QUIT", Confirm("Quit %s? You'll lose the shifts and any promotion." % d['employer'], yes=Function(ls_phone_act, E.quit_job, d['id'], ok='You quit.')), size=18)
    use ls_h4("LISTINGS")
    for j in opened:
        $ d = j['def']
        use ls_pcard(LS_INK3):
            text ls_q("%s %s" % (d['icon'], d['title'])) size 26 bold True substitute False
            text ls_q(d['employer']) size 19 color LS_DIM substitute False
            text ls_q(d['blurb']) size 20 substitute False
            text ls_q("Shifts: " + j['shiftText']) size 20 substitute False
            text ls_q("Pay: " + ls_pay_text(d)) size 20 substitute False
            text ls_q("Needs: " + j['reqText'] + (" · Interview: Courage %d" % d['interviewCourage'] if d.get('interviewCourage') else '')) size 20 color (LS_PAPER if j['reqOk'] else LS_HOT) substitute False
            if j['applied']:
                text "APPLIED: interview in a weekday Morning or Afternoon slot" size 18 bold True color LS_MINT
            else:
                use ls_button("APPLY", Function(ls_phone_act, E.apply_job, d['id'], ok='Applied! Pick "Job interview" on a weekday Morning or Afternoon.'), primary=True, size=20, sensitive=j['reqOk'])


screen phone_cal():
    $ months = ls_months()
    $ mi = ls_phone_month if ls_phone_month is not None else months.index(E.DAYS[gs['day']]['month'])
    $ m = months[mi]
    $ days = [d for d in E.DAYS if d['month'] == m]
    hbox:
        xalign 0.5
        spacing 30
        textbutton "‹" text_font LS_F_MONO action SetVariable('ls_phone_month', max(0, mi - 1)) sensitive (mi > 0) text_size 40
        text E.MONTHS[m].upper() style "ls_head" size 44 yalign 0.5
        textbutton "›" text_font LS_F_MONO action SetVariable('ls_phone_month', min(len(months) - 1, mi + 1)) sensitive (mi < len(months) - 1) text_size 40
    $ cells = [None] * days[0]['wd'] + days
    $ cells = cells + [None] * ((7 - len(cells) % 7) % 7)
    hbox:
        spacing 4
        for h in ['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT']:
            text h style "ls_mono" size 14 min_width 124
    vbox:
        spacing 4
        for r in range(len(cells) // 7):
            hbox:
                spacing 4
                for c in cells[r * 7:r * 7 + 7]:
                    if c is None:
                        null width 124 height 88
                    else:
                        $ mk = ls_day_markers(c['index'])
                        $ today = c['index'] == gs['day']
                        button:
                            xysize (124, 88)
                            padding (8, 4)
                            background Solid(LS_INK3 if today or ls_phone_pick == c['index'] else ("#1b1729" if c['index'] < gs['day'] else LS_INK2))
                            hover_background Solid("#3a2850")
                            foreground (Transform(Solid(LS_HOT), ysize=5) if today else None)
                            action SetVariable('ls_phone_pick', c['index'])
                            vbox:
                                text str(c['dom']) size 18 bold True color (LS_HOT if today else LS_PAPER)
                                for kk, tt in mk[:3]:
                                    text ls_q(tt) size 13 bold True color LS_MARK_COLORS.get(kk, LS_PAPER) substitute False
    if ls_phone_pick is not None and E.DAYS[ls_phone_pick]['month'] == m:
        $ dd = E.DAYS[ls_phone_pick]
        use ls_pcard(LS_SUN):
            text ("%s, %s %d · Day %d · %s" % (dd['weekday'], dd['monthName'], dd['dom'], dd['num'], dd['season'])) size 22 bold True
            for kk, tt in ls_day_markers(ls_phone_pick):
                text ls_q(tt) size 19 color LS_MARK_COLORS.get(kk, LS_PAPER) substitute False
            for sl in E.SLOTS:
                $ its = [x for x in E.slot_plan(gs, ls_phone_pick, sl) if x['c'] != 'event']
                if its:
                    text ls_q("%s: %s" % (E.SLOT_NAME[sl], ', '.join(x['t'] for x in its))) size 19 substitute False
    hbox:
        spacing 18
        for kk, tt in [('rent', '$ RENT'), ('event', 'HOLIDAY'), ('shift', '● SHIFT'), ('invite', '★ PLANS'), ('bday', '🎂 BIRTHDAY')]:
            text tt size 16 bold True color LS_MARK_COLORS[kk]


screen phone_plan():
    use ls_h4("THE WEEK AHEAD")
    hbox:
        spacing 4
        null width 124
        for sl in E.SLOTS:
            text E.SLOT_NAME[sl].upper() style "ls_mono" size 13 min_width 188
    for d in range(gs['day'], min(len(E.DAYS), gs['day'] + 7)):
        hbox:
            spacing 4
            frame:
                xysize (124, 92)
                padding (8, 6)
                background Solid(LS_INK3 if d == gs['day'] else LS_INK2)
                foreground (Transform(Solid(LS_HOT), xsize=5) if d == gs['day'] else None)
                vbox:
                    text E.day_label(d) size 17 bold True color (LS_HOT if d == gs['day'] else LS_PAPER)
                    if E.DAYS[d]['events']:
                        text ls_q("★ " + E.DAYS[d]['events'][0]['name']) size 13 bold True color LS_SUN substitute False
            for si, sl in enumerate(E.SLOTS):
                $ done = d == gs['day'] and si < gs['slot']
                $ its = [{'t': '✓ ' + (gs['today'].get(sl) or {}).get('label', ''), 'c': 'done'}] if done else [x for x in E.slot_plan(gs, d, sl) if x['c'] != 'event']
                frame:
                    xysize (188, 92)
                    padding (8, 6)
                    background Solid(LS_INK2)
                    vbox:
                        for x in its[:3]:
                            text ls_q(x['t']) size 14 bold True color LS_MARK_COLORS.get(x['c'], LS_PAPER) substitute False
    text "People only show up here once you've met them. They're at these places at these times. Invites need them to be free." size 17 color LS_DIM


screen phone_stats():
    use ls_h4("SOCIAL STATS")
    for sid in E.STAT_IDS:
        $ st = E.stat_info(gs, sid)
        vbox:
            spacing 4
            hbox:
                xfill True
                text st['name'].upper() size 24 bold True
                text ("RANK %d · %s" % (st['rank'], st['title'].upper())) size 20 bold True color LS_MINT xalign 1.0
            fixed:
                xysize (880, 8)
                add Solid("#fff4e618")
                add Solid(LS_MINT) xsize max(1, int(880 * st['progress']))
            text ls_q(("Maxed out." if st['next'] is None else "%d / %d to %s" % (st['pts'], st['next'], E.STAT[sid]['ranks'][st['rank']])) + " · Raised by: " + ls_stat_raisers(sid)) size 17 color LS_DIM substitute False
    use ls_h4("BONUS DAYS")
    for b in LD.config['bonusRules']:
        use ls_chip(b['label'], LS_MINT)


screen phone_people():
    use ls_h4("PEOPLE")
    for p in E.people_summary(gs):
        $ pdef = E.PEOPLE[p['id']]
        if not p['met']:
            use ls_pcard(LS_INK3):
                text "???" size 26 bold True
                text ls_q(pdef['meetTeaser']) size 19 color LS_DIM substitute False
                text ls_q("Where: " + ls_where(pdef)) size 18 substitute False
        else:
            use ls_pcard(p['color']):
                hbox:
                    xfill True
                    text ls_q(p['name']) size 28 bold True color p['color'] substitute False
                    text ls_q(p['title']) size 18 bold True color LS_DIM xalign 1.0 substitute False
                text ("♥" * p['rank'] + "·" * (10 - p['rank'])) size 24 color p['color']
                if p['rank'] >= 10:
                    text "MAX RANK" size 18 bold True color LS_MINT
                elif p['ready']:
                    text "READY · SPEND TIME TOGETHER TO RANK UP" size 18 bold True color LS_MINT
                elif p['gated']:
                    text ("WAITING ON YOU · NEEDS %s" % p['gated'].upper()) size 18 bold True color LS_SUN
                elif p['stalled']:
                    text "DRIFTING APART" size 18 bold True color LS_SUN
                text ls_q(p['bio']) size 19 substitute False
                text ls_q("Where: " + ls_where(pdef)) size 18 color LS_DIM substitute False
                $ bd = pdef['birthday'].split('-')
                text ("Birthday: %s %d" % (E.MONTHS[int(bd[1]) - 1], int(bd[2]))) size 18 color LS_DIM
                text ls_q("Into: " + (', '.join(p['loves']) if p['loves'] else "get closer to find out (Rank 3)")) size 18 color LS_DIM substitute False
                if p['hates']:
                    text ls_q("Not into: " + ', '.join(p['hates'])) size 18 color LS_DIM substitute False
                $ rl = ls_romance_line(p['id'])
                if rl:
                    text rl size 19 bold True color LS_FX['love']


screen phone_love():
    $ ro = E.romance_summary(gs)
    $ ms = {'first': 'First date', 'kiss': 'First kiss', 'night': 'A night together'}
    if ro['partner']:
        $ pdef = E.PEOPLE[ro['partner']]
        $ pl = ro['planned']
        use ls_h4("YOU'RE WITH")
        use ls_pcard(pdef['color']):
            hbox:
                xfill True
                text ls_q("♥ " + pdef['name']).upper() style "ls_head" size 40 color LS_HOT outlines LS_GLOW substitute False
                text ls_q(pdef['title']) size 18 bold True color LS_DIM xalign 1.0 substitute False
            text ("Closeness: %d/100%s" % (ro['closeness'], ' · on thin ice' if ro['closeness'] < 35 else (' · solid' if ro['closeness'] >= 75 else ''))) size 21 bold True color (LS_HOT if ro['closeness'] < 35 else LS_PAPER)
            fixed:
                xysize (840, 8)
                add Solid("#fff4e618")
                add Solid(pdef['color']) xsize max(1, int(840 * ro['closeness'] / 100.0))
            text ("Together since %s · %d date%s%s" % (E.day_label(ro['since']), ro['dates'], '' if ro['dates'] == 1 else 's', (' · %d days since you saw them' % ro['daysApart']) if ro['daysApart'] > 6 else '')) size 19
            if ro['milestones']:
                text ("Milestones: " + ' · '.join(ms[m] for m in ro['milestones'])) size 19 color LS_FX['love']
            if ro['caught']:
                text "They caught you once. Twice and it's over." size 19 bold True color LS_HOT
            if pl:
                text ls_q("Next date: %s · %s · %s at %s" % (E.day_label(pl['day']), E.SLOT_NAME[pl['slot']], E.DATES[pl['spot']]['name'], E.LOCS[E.DATES[pl['spot']]['loc']]['name'])) size 20 bold True color LS_SUN substitute False
            hbox:
                spacing 10
                if pl:
                    use ls_button("CANCEL DATE", Confirm("Cancel the date? They won't love it.", yes=Function(ls_phone_act, E.cancel_date, ok='Date cancelled.')), size=19)
                elif ls_phone_dates_for != ro['partner']:
                    use ls_button("ASK OUT", SetVariable('ls_phone_dates_for', ro['partner']), primary=True, size=19)
                use ls_button("BREAK UP", Confirm("Break up with %s? This can't be undone this year." % pdef['short'], yes=Function(ls_break_up)), size=19)
            if not pl and ls_phone_dates_for == ro['partner']:
                use ls_date_list(ro['partner'], False)
    else:
        use ls_h4("SINGLE")
        text "Get close to someone (Rank 9) and their story will give you a chance to say how you feel. You can also tell them here, any time after. Choices marked 💗 are flirting." size 20 color LS_DIM
    $ others = [p for p in ro['people'] if p['met'] and not p['partner']]
    if others:
        use ls_h4("EVERYONE ELSE" if ro['partner'] else "PEOPLE")
        for p in others:
            $ pdef = E.PEOPLE[p['id']]
            use ls_pcard(pdef['color']):
                hbox:
                    xfill True
                    text ls_q(pdef['short']) size 26 bold True color pdef['color'] substitute False
                    text ("RANK %d" % p['rank']) size 18 bold True color LS_DIM xalign 1.0
                text ls_love_status(p) size 20
                if p['canConfess']:
                    use ls_button("TELL %s HOW YOU FEEL" % pdef['short'].upper(), Function(ls_confess, p['id']), primary=True, size=19)
                if p['canSecretDate'] and not ro['planned']:
                    text ls_q("You're seeing %s. If they find out, it's on you." % E.PEOPLE[ro['partner']]['short']) size 18 bold True color LS_HOT substitute False
                    if ls_phone_dates_for == p['id']:
                        use ls_date_list(p['id'], True)
                    else:
                        use ls_button("ASK OUT ANYWAY", SetVariable('ls_phone_dates_for', p['id']), size=19)
    if gs['romance']['history']:
        use ls_h4("HISTORY")
        for h in gs['romance']['history']:
            use ls_rline(E.PEOPLE[h['pid']]['short'], "%s – %s" % (E.day_label(h['from']), 'now' if h['to'] is None else E.day_label(h['to'])), E.PEOPLE[h['pid']]['color'])


# Date spots and times for the next week, each its own button.
screen ls_date_list(pid, secret):
    $ opts = E.date_options(gs, pid)
    if not opts:
        text "No date spots open this week." size 19 color LS_DIM
    else:
        text "Pick a time and place (♥ = a spot they love):" size 18 bold True color LS_DIM
        vbox:
            spacing 4
            for o in opts[:24]:
                $ act = Confirm("Go on a date with %s behind %s's back? You might get caught." % (E.PEOPLE[pid]['short'], E.PEOPLE[gs['romance']['partner']]['short']), yes=Function(ls_plan, pid, o, True)) if secret else Function(ls_plan, pid, o)
                textbutton ls_q(o['label'] + (' ♥' if o['loved'] else '')) action act text_size 19 text_color (LS_FX['love'] if o['loved'] else LS_PAPER) text_hover_color LS_HOT substitute False padding (6, 3) sensitive (o['cost'] <= gs['cash'])
            if len(opts) > 24:
                text ("…and %d more later in the week." % (len(opts) - 24)) size 17 color LS_DIM
        textbutton "Never mind" action SetVariable('ls_phone_dates_for', None) text_size 18 text_color LS_DIM text_hover_color LS_HOT
