# The phone: texts, bank, jobs, calendar, planner, stats, people, and love. Opens over the map (P, or the top bar button).
#
# It's drawn with the Midnight phone skin in phone_skins/ ("Ren'Py Phone Skins" by Julius Schmidt): the device, the
# status bar, header, cards, bubbles, badges and icons are its art, and its colors and font (Liberation Sans) are used
# inside the phone. The skin's own screens are used for text notifications (phone_notify_screen) and for the call
# that starts a confession or a breakup (label phone_call). Everything else here is this game's own layout.

default ls_phone_tab = 'texts'
default ls_phone_thread = None
default ls_phone_month = None
default ls_phone_pick = None
default ls_phone_msg = ''
default ls_phone_dates_for = None
default ls_phone_reveal = 0
default ls_phone_t0 = 0.0
default ls_text_seen = 0

define LS_TABS = [('texts', 'Texts'), ('bank', 'Bank'), ('jobs', 'Jobs'), ('cal', 'Cal'), ('plan', 'Plan'), ('stats', 'Stats'), ('people', 'People'), ('love', 'Love')]
define LS_TAB_TITLES = {'texts': 'Messages', 'bank': 'Bank', 'jobs': 'Jobs', 'cal': 'Calendar', 'plan': 'This Week', 'stats': 'Stats', 'people': 'People', 'love': 'Love'}
define LS_MARK_COLORS = {'rent': "#ff6b8b", 'event': "#ffc56b", 'bday': "#ff8fc8", 'shift': "#7ff0e6", 'invite': "#ff8fc8", 'moment': "#ff8fc8", 'person': "#9aa1ad", 'done': "#5c6370"}
define LS_SLOT_CLOCK = ['08:12', '13:47', '18:26', '22:39', '23:58']

# Phone layout, in the skin's phone pixels (its screen is 460x920 inside a 520x1000 device).
define LSP_TOP = 120
define LSP_TAB_H = 70
define LSP_W = 432

init -5 python:
    import time as _ls_time

    LSP = PHONE_SKINS['dark']
    LSP_FG = LSP.c['card_fg']
    LSP_HEAD = LSP.c['head_fg']
    LSP_SUB = LSP.c['sub_fg']
    LSP_TIME = LSP.c['time']
    LSP_ACCENT = LSP.c['accent']
    LSP_DIV = LSP.divider
    LSP_BAD = "#ff6b8b"
    LSP_GOOD = "#7ff0e6"
    LSP_CASH = "#ffc56b"
    # The skin's font, with DejaVu Sans for the symbols it doesn't have (★ ✓ ...).
    LS_PF = ls_fontgroup(LSP.font_body)
    LS_PF_B = ls_fontgroup(LSP.font)
    config.font_replacement_map[LSP.font_body, True, False] = (LSP.font, False, False)

    phone_config.typing_max = 1.6
    phone_config.typing_min = 0.6
    phone_config.typing_per_char = 0.02
    phone_config.me_name = "You"

    def ls_phone_clock():
        return LS_SLOT_CLOCK[min(gs['slot'], 4)] if gs else phone_config.clock

    def ls_pavatar(cid, size=56):
        """A contact's round picture (a person's face, or initials) from the skin."""
        return phone_avatar(E.contact_name(cid), size)

    def ls_contact_sub(cid):
        if cid in E.PEOPLE:
            return E.PEOPLE[cid]['title']
        c = LD.texts['contacts'].get(cid)
        return (c or {}).get('role', '')

    def ls_phone_go(tab):
        global ls_phone_tab, ls_phone_thread, ls_phone_msg, ls_phone_dates_for
        ls_phone_tab, ls_phone_thread, ls_phone_msg, ls_phone_dates_for = tab, None, '', None

    def ls_phone_act(fn, *args, **kw):
        """Run an engine call from the phone. A string back from the engine is an error message to show."""
        global ls_phone_msg
        err = fn(gs, *args)
        ls_phone_msg = err or kw.get('ok', '')
        ls_refresh()

    def ls_thread_texts(frm):
        return [t for t in gs['texts'] if t['from'] == frm]

    def ls_open_thread(frm):
        """Open a chat. Everything already sent is there: you've seen the notification and the preview."""
        global ls_phone_thread, ls_phone_reveal, ls_phone_t0
        th = ls_thread_texts(frm)
        ls_phone_thread = frm
        ls_phone_reveal = len(th)
        ls_phone_t0 = _ls_time.time()
        for t in th:
            t['read'] = True

    def ls_answer_offer(offer_id, accept):
        """Reply to a shift offer. Your answer shows at once; theirs comes in after the typing dots."""
        global ls_phone_reveal, ls_phone_t0
        before = len(ls_thread_texts(ls_phone_thread)) if ls_phone_thread else 0
        ls_phone_act(E.answer_offer, offer_id, accept, ok='')
        if ls_phone_thread:
            th = ls_thread_texts(ls_phone_thread)
            new = th[before:]
            for t in new:
                t['read'] = True
            ls_phone_reveal = before + len([t for t in new if t.get('me')])
            ls_phone_t0 = _ls_time.time()
            renpy.restart_interaction()

    def ls_phone_tick():
        global ls_phone_reveal, ls_phone_t0
        if not ls_phone_thread:
            return
        th = ls_thread_texts(ls_phone_thread)
        if ls_phone_reveal >= len(th):
            return
        if _ls_time.time() - ls_phone_t0 >= phone_typing_time(th[ls_phone_reveal]['body']):
            ls_phone_reveal += 1
            ls_phone_t0 = _ls_time.time()
            renpy.restart_interaction()

    def ls_reveal_all():
        global ls_phone_reveal
        if ls_phone_thread:
            ls_phone_reveal = len(ls_thread_texts(ls_phone_thread))
        renpy.restart_interaction()

    def ls_thread_back():
        global ls_phone_thread
        ls_reveal_all()
        ls_phone_thread = None

    def ls_threads():
        last = {}
        for t in gs['texts']:
            last[t['from']] = t
        return sorted(last.values(), key=lambda t: -t['id'])

    def ls_short_day(d):
        day = E.DAYS[d]
        return '%s %d' % (day['weekday'][:3], day['dom'])

    def ls_text_when(t):
        if t['day'] == gs['day']:
            return ls_phone_clock() if t['slot'] >= gs['slot'] else LS_SLOT_CLOCK[min(t['slot'], 4)]
        return ls_short_day(t['day'])

    def ls_notify_texts():
        """A phone banner for texts that came in since the last time we looked."""
        global ls_text_seen
        new = [t for t in gs['texts'] if t['id'] > ls_text_seen and not t['read']]
        ls_text_seen = gs['textSeq']
        if not new:
            return
        froms = []
        for t in new:
            if t['from'] not in froms:
                froms.append(t['from'])
        if len(froms) == 1:
            who = E.contact_name(froms[0])
            body = new[-1]['body'] if len(new) == 1 else '%d new messages' % len(new)
        else:
            who = 'Messages'
            body = '%d new from %s' % (len(new), ', '.join(E.contact_name(f) for f in froms))
        renpy.show_screen('phone_notify_screen', who, ls_q(body))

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
            m.append(('rent', '$ Rent'))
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

    # A confession or a breakup starts with a call (label ls_phone_call); the engine only acts once they pick up.
    def ls_confess(pid):
        if not E.can_confess(gs, pid):
            return None
        ls_close_phone()
        return ('phone_call', pid, 'confess')

    def ls_break_up():
        pid = E.R(gs)['partner']
        if not pid:
            return None
        ls_close_phone()
        return ('phone_call', pid, 'breakup')

    def ls_close_phone():
        global ls_phone_thread
        ls_reveal_all()
        ls_phone_thread = None
        ls_refresh()
        renpy.hide_screen('phone')
        renpy.restart_interaction()

# Contacts for the skin: people with their color and face, and the other numbers that text you.
init 1 python:
    for _pid, _df in E.PEOPLE.items():
        phone_contact(_df['short'], color=_df['color'], status=_df.get('title', ''), avatar=ls_face(_pid))
    for _cid, _c in LD.texts['contacts'].items():
        phone_contact(_c['name'], status=_c.get('role', ''))


# ── Styles inside the phone (screens here use style_prefix "lsp") ──

style lsp_text is text:
    font LS_PF
    size 17
    color LSP_FG
    line_spacing 2
style lsp_b is lsp_text:
    font LS_PF_B
style lsp_sub is lsp_text:
    size 15
    color LSP_SUB
style lsp_cap is lsp_text:
    font LS_PF_B
    size 13
    color LSP_ACCENT
    kerning 1.5
style lsp_title is lsp_text:
    font LS_PF_B
    size 30
    color LSP_HEAD
style lsp_vscrollbar is vscrollbar:
    xsize 3
    base_bar Solid("#ffffff0c")
    thumb Solid(LSP_ACCENT + "aa")
    unscrollable "hide"


# ── The phone ──

screen phone():
    modal True
    zorder 60
    style_prefix "lsp"
    $ S = LSP
    $ unread = len([t for t in gs['texts'] if not t['read']])
    $ ch = PHONE_SH - LSP_TOP - LSP_TAB_H
    button:
        xfill True
        yfill True
        background Solid("#0e0816c8")
        action Function(ls_close_phone)
    vbox:
        xanchor 1.0
        xpos 650
        ypos 500
        spacing 10
        text "← → SWITCH APPS" style "ls_mono" size 15 xalign 1.0
        text "ESC / P PUT IT AWAY" style "ls_mono" size 15 xalign 1.0
    vbox:
        xpos 1270
        ypos 500
        spacing 10
        text "♥ = A SPOT THEY LOVE" style "ls_mono" size 15
        text "DATES RAISE CLOSENESS" style "ls_mono" size 15
    fixed at phone_place(phone_zoom(S), phone_config.xalign, phone_config.yalign, S.nearest):
        xysize S.dev
        # Clicks on the phone itself don't fall through to the backdrop (which puts it away).
        button:
            xysize S.dev
            background None
            keyboard_focus False
            action NullAction()
        fixed:
            pos S.scr
            xysize (PHONE_SW, PHONE_SH)
            add S.img("screen_bg")
            # The app.
            fixed:
                ypos LSP_TOP
                xysize (PHONE_SW, ch)
                at phone_clip(PHONE_SW, ch)
                if ls_phone_tab == 'texts' and ls_phone_thread:
                    use phone_thread(ch)
                else:
                    viewport:
                        xysize (PHONE_SW, ch)
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        hbox:
                          null width 14
                          vbox:
                            xsize LSP_W
                            spacing 12
                            null height 6
                            if ls_phone_msg:
                                frame:
                                    xfill True
                                    padding (18, 12)
                                    background S.frame("row_hover")
                                    text ls_q(ls_phone_msg) size 16 color LSP_GOOD substitute False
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
                            null height 16
            # Header: the app and today, or who you're texting.
            fixed:
                ypos S.top + PHONE_STATUS_H
                xysize (PHONE_SW, PHONE_HEADER_H)
                add S.img("header")
                if ls_phone_tab == 'texts' and ls_phone_thread:
                    $ th = ls_thread_texts(ls_phone_thread)
                    imagebutton:
                        idle S.img("icon_back")
                        hover S.img("icon_back")
                        xpos 8 yalign 0.5
                        at phone_press
                        action Function(ls_thread_back)
                    add ls_pavatar(ls_phone_thread, 52) xpos 54 yalign 0.5
                    vbox:
                        xpos 118 yalign 0.5
                        text ls_q(E.contact_name(ls_phone_thread)) style "lsp_b" size S.name_size color LSP_HEAD substitute False
                        if ls_phone_reveal < len(th):
                            text S.label("typing") style "lsp_sub" color LSP_ACCENT
                        else:
                            text ls_q(ls_contact_sub(ls_phone_thread)) style "lsp_sub" substitute False
                else:
                    vbox:
                        xpos 24 yalign 0.5
                        text LS_TAB_TITLES[ls_phone_tab] style "lsp_title"
                        text ls_q(E.day_label(gs['day'])) style "lsp_sub" size 14 substitute False
                    text E.money(gs['cash']) style "lsp_b" size 24 color (LSP_BAD if gs['cash'] < 0 else LSP_CASH) xanchor 1.0 xpos PHONE_SW - 66 yalign 0.5
                imagebutton:
                    idle S.img("icon_close")
                    hover S.img("icon_close")
                    xalign 1.0 xoffset -16 yalign 0.5
                    at phone_press
                    action Function(ls_close_phone)
            # Status bar.
            add S.img("statusbar") ypos S.top
            text ls_phone_clock() style "lsp_b" size S.small + 1 color LSP_HEAD xpos 40 ypos S.top + 8
            # The apps, along the bottom.
            use phone_tabbar(unread)
            add S.img("overlay")
        add S.img("device")
    key "K_ESCAPE" action Function(ls_close_phone)
    key "p" action Function(ls_close_phone)
    key "P" action Function(ls_close_phone)
    key "K_RIGHT" action Function(ls_phone_go, LS_TABS[([t for t, _ in LS_TABS].index(ls_phone_tab) + 1) % len(LS_TABS)][0])
    key "K_LEFT" action Function(ls_phone_go, LS_TABS[([t for t, _ in LS_TABS].index(ls_phone_tab) - 1) % len(LS_TABS)][0])


screen phone_tabbar(unread):
    style_prefix "lsp"
    $ tw = PHONE_SW // len(LS_TABS)
    fixed:
        ypos PHONE_SH - LSP_TAB_H
        xysize (PHONE_SW, LSP_TAB_H)
        add Transform(LSP.img("header"), yzoom=-1.0, xysize=(PHONE_SW, LSP_TAB_H))
        add Solid(LSP_DIV) xysize (PHONE_SW, 1)
        hbox:
            xalign 0.5
            for tid, tname in LS_TABS:
                $ on = ls_phone_tab == tid
                button:
                    xysize (tw, LSP_TAB_H)
                    background None
                    action Function(ls_phone_go, tid)
                    if on:
                        add Solid(LSP_ACCENT) xalign 0.5 xysize (28, 3) ypos 0
                    text tname style "lsp_b" size 13 xalign 0.5 yalign 0.5 yoffset -6 color (LSP_HEAD if on else LSP_TIME) hover_color LSP_HEAD
                    if tid == 'texts' and unread:
                        fixed:
                            xysize (24, 24)
                            xalign 0.5 yalign 0.5 yoffset 17
                            add Transform(LSP.img("badge"), xysize=(24, 24))
                            text str(unread) style "lsp_b" size 12 color LSP.c['badge_fg'] xalign 0.5 yalign 0.5
                    elif tid == 'love' and gs['romance']['partner']:
                        text "♥" size 13 color LS_FX['love'] xalign 0.5 yalign 0.5 yoffset 16
                    elif on:
                        add Transform(LSP.img("dot"), xysize=(7, 7), matrixcolor=TintMatrix(LSP_ACCENT)) xalign 0.5 yalign 0.5 yoffset 16


# A small section title.
screen ls_h4(t):
    text t.upper() style "lsp_cap" substitute False


# A card from the skin's art; the colored tick on the left marks what it's about.
screen ls_pcard(color=None):
    frame:
        xfill True
        padding (20, 16, 20, 16)
        background LSP.frame("card")
        if color:
            foreground Transform(Solid(color), xysize=(3, 26), xpos=7, ypos=19)
        vbox:
            spacing 5
            xfill True
            transclude


# A phone button: violet pill when it matters, dark otherwise.
screen lsp_btn(t, action, primary=False, sensitive=True, size=15):
    button:
        action action
        sensitive sensitive
        padding (18, 9)
        background (LSP.frame("badge") if primary else LSP.frame("row_hover"))
        hover_background Transform(LSP.frame("badge"), matrixcolor=BrightnessMatrix(0.08))
        insensitive_background Transform(LSP.frame("row_hover"), alpha=0.4)
        text ls_q(t) style "lsp_b" size size color "#ffffff" insensitive_color LSP_TIME substitute False


# One line: a label (and a small date under it) on the left, an amount on the right.
screen lsp_row(a, b, color=LSP_FG, sub=None):
    hbox:
        xfill True
        vbox:
            xmaximum 300
            text ls_q(a) size 16 substitute False
            if sub:
                text ls_q(sub) style "lsp_sub" size 13 substitute False
        text ls_q(b) style "lsp_b" size 16 color color xalign 1.0 substitute False
    add Solid(LSP_DIV) xsize 1.0 ysize 1


# ── Texts ──

screen phone_texts():
    style_prefix "lsp"
    $ threads = ls_threads()
    if not threads:
        null height 200
        text LSP.label("empty") style "lsp_sub" xalign 0.5
    vbox:
        xfill True
        spacing 0
        for t in threads:
            $ n = len([x for x in gs['texts'] if x['from'] == t['from'] and not x['read']])
            button:
                xfill True
                ysize 88
                padding (8, 0)
                background None
                hover_background LSP.frame("row_hover")
                action Function(ls_open_thread, t['from'])
                add ls_pavatar(t['from'], 60) yalign 0.5
                vbox:
                    xpos 74 yalign 0.5
                    spacing 2
                    text ls_q(E.contact_name(t['from'])) style "lsp_b" size 19 color LSP_HEAD substitute False
                    text ls_q(phone_short(t['body'], 30)) size 15 color (LSP_FG if n else LSP_SUB) substitute False
                vbox:
                    xalign 1.0 yalign 0.5
                    spacing 6
                    text ls_text_when(t) style "lsp_sub" size 13 color (LSP_ACCENT if n else LSP_TIME) xalign 1.0
                    if n:
                        fixed:
                            xysize (30, 30)
                            xalign 1.0
                            add Transform(LSP.img("badge"), xysize=(30, 30))
                            text str(n) style "lsp_b" size 15 color LSP.c['badge_fg'] xalign 0.5 yalign 0.5
            add Solid(LSP_DIV) xsize LSP_W - 82 ysize 1 xpos 82


# A chat. While texts are still coming in, the newest sit at the bottom with the typing dots under them;
# after that it's a normal scrolling thread.
screen phone_thread(ch):
    style_prefix "lsp"
    $ th = ls_thread_texts(ls_phone_thread)
    $ shown = th[:ls_phone_reveal]
    $ typing = ls_phone_reveal < len(th)
    if typing:
        timer 0.1 repeat True action Function(ls_phone_tick)
        key "K_SPACE" action Function(ls_reveal_all)
        key "K_RETURN" action Function(ls_reveal_all)
        vbox:
            xpos 14 xsize LSP_W
            yalign 1.0 yoffset -16
            spacing 12
            for k, t in enumerate(shown[-5:]):
                if k == len(shown[-5:]) - 1:
                    fixed at phone_pop:
                        fit_first True
                        use lsp_bubble(t)
                else:
                    use lsp_bubble(t)
            fixed at phone_pop:
                fit_first True
                button:
                    padding (0, 0)
                    background None
                    action Function(ls_reveal_all)
                    use phone_typing(LSP, E.contact_name(ls_phone_thread))
    else:
        viewport:
            xysize (PHONE_SW, ch)
            scrollbars "vertical"
            mousewheel True
            draggable True
            yinitial 1.0
            hbox:
              null width 14
              vbox:
                xsize LSP_W
                spacing 12
                null height 8
                $ last_day = None
                for t in th:
                    if t['day'] != last_day:
                        $ last_day = t['day']
                        text ls_q(E.day_label(t['day'])) style "lsp_sub" size 13 color LSP_TIME xalign 0.5 substitute False
                    use lsp_bubble(t)
                null height 14


screen lsp_bubble(t):
    style_prefix "lsp"
    if t.get('me'):
        # Yours: on the right, no avatar.
        vbox:
            xfill True
            spacing 3
            frame:
                xalign 1.0
                xoffset -14
                background LSP.frame("bubble_me")
                padding LSP.pad_me
                xmaximum 340
                text ls_q(t['body']) size 18 color LSP.c['text_me'] line_spacing LSP.line_spacing substitute False
            text (E.SLOT_NAME[E.SLOTS[min(t['slot'], 3)]] if t['day'] == gs['day'] else ls_short_day(t['day'])) style "lsp_sub" size 13 color LSP_TIME xalign 1.0 xoffset -22
    else:
      use lsp_bubble_them(t)

screen lsp_bubble_them(t):
    style_prefix "lsp"
    hbox:
        spacing 8
        add ls_pavatar(t['from'], 36) yalign 1.0 yoffset -20
        vbox:
            spacing 3
            frame:
                background LSP.frame("bubble_them")
                padding LSP.pad_them
                xmaximum 340
                text ls_q(t['body']) size 18 color LSP.c['text_them'] line_spacing LSP.line_spacing substitute False
            if t['action'] and t['action'].get('type') == 'offer':
                if t['action'].get('done'):
                    text t['action']['done'].upper() style "lsp_cap" color LSP_TIME xoffset 10
                elif any(o['id'] == t['action']['offer'] for o in gs['offers']):
                    hbox:
                        spacing 8
                        xoffset 6
                        use lsp_btn("Accept", Function(ls_answer_offer, t['action']['offer'], True), primary=True)
                        use lsp_btn("Decline", Function(ls_answer_offer, t['action']['offer'], False))
                else:
                    text "EXPIRED" style "lsp_cap" color LSP_TIME xoffset 10
            text (E.SLOT_NAME[E.SLOTS[min(t['slot'], 3)]] if t['day'] == gs['day'] else ls_short_day(t['day'])) style "lsp_sub" size 13 color LSP_TIME xoffset 8


# ── Bank ──

screen phone_bank():
    style_prefix "lsp"
    $ month = E.DAYS[gs['day']]['month']
    $ this_month = [l for l in gs['ledger'] if E.DAYS[l['day']]['month'] == month]
    $ dep = sum(l['amount'] for l in this_month if l['amount'] > 0)
    $ wd = -sum(l['amount'] for l in this_month if l['amount'] < 0)
    # The account.
    use ls_pcard(LSP_CASH):
        text "HARBOR CITY CREDIT UNION" style "lsp_cap"
        hbox:
            xfill True
            text "Everyday Checking" style "lsp_b" size 18
            text "••4821" style "lsp_sub" size 15 xalign 1.0 yalign 0.5
        null height 6
        text "Available balance" style "lsp_sub" size 14
        text E.money(gs['cash']) style "lsp_b" size 46 color (LSP_BAD if gs['cash'] < 0 else LSP_FG)
        if gs['missedRents']:
            text ("Rent missed %d× in a row. %d means eviction." % (gs['missedRents'], LD.config['evictAfterMissedRents'])) style "lsp_b" size 15 color LSP_BAD
        null height 6
        add Solid(LSP_DIV) xsize 1.0 ysize 1
        null height 4
        hbox:
            xfill True
            vbox:
                text ("Deposits · " + E.MONTHS[month][:3]) style "lsp_sub" size 13
                text ("+" + E.money(dep)) style "lsp_b" size 17 color LSP_GOOD
            vbox:
                xalign 1.0
                text ("Withdrawals · " + E.MONTHS[month][:3]) style "lsp_sub" size 13 xalign 1.0
                text ("−" + E.money(wd)) style "lsp_b" size 17 xalign 1.0
    # Bills that come out on their own in the next two weeks.
    $ sched = [b for b in E.upcoming_bills(gs) if b['day'] < gs['day'] + 14]
    if sched:
        use ls_h4("Scheduled payments")
        vbox:
            xfill True
            spacing 8
            for b in sched:
                use lsp_row(b['label'], '−' + E.money(b['amount']), LSP_FG, E.day_label(b['day']) + " · autopay")
    # Transactions, newest first, under a header per day, each with the balance after it.
    use ls_h4("Transactions")
    if not gs['ledger']:
        text "No transactions yet." style "lsp_sub"
    vbox:
        xfill True
        spacing 8
        $ bal = gs['cash']
        $ last_day = None
        for l in gs['ledger'][:40]:
            if l['day'] != last_day:
                $ last_day = l['day']
                text ls_q(E.day_label(l['day'])).upper() style "lsp_cap" color LSP_TIME size 12 substitute False
            use lsp_txn(l, bal)
            $ bal -= l['amount']
    null height 6
    text ("This year: +%s in · −%s out" % (E.money(gs['log']['earned']), E.money(gs['log']['spent']))) style "lsp_sub" size 13 xalign 0.5


# One line of the account: what it was, how it went through, the amount, and the balance after it.
screen lsp_txn(l, bal):
    style_prefix "lsp"
    $ kind = "Deposit" if l['amount'] > 0 else ("Autopay" if l.get('cat') in ('rent', 'bills', 'groceries') else "Debit card")
    hbox:
        xfill True
        vbox:
            xmaximum 280
            text ls_q(l['label']) size 16 substitute False
            text kind style "lsp_sub" size 13
        vbox:
            xalign 1.0
            text (('+' if l['amount'] > 0 else '−') + E.money(abs(l['amount']))) style "lsp_b" size 16 color (LSP_GOOD if l['amount'] > 0 else LSP_FG) xalign 1.0
            text ("Bal " + E.money(bal)) style "lsp_sub" size 12 xalign 1.0
    add Solid(LSP_DIV) xsize 1.0 ysize 1


# ── Jobs ──

screen phone_jobs():
    style_prefix "lsp"
    $ listings = E.job_listings(gs)
    $ held = [j for j in listings if j['held']]
    $ opened = [j for j in listings if not j['held']]
    use ls_h4("Your jobs (%d/%d)" % (len(held), LD.config['maxJobs']))
    if not held:
        text "No job yet. Rent is due on the 1st." style "lsp_sub"
    for j in held:
        $ h = j['held']
        $ d = j['def']
        $ offs = ls_day_off_choices(j)
        use ls_pcard(LSP_GOOD):
            hbox:
                xfill True
                text ls_q("%s %s" % (d['icon'], h['title'])) style "lsp_b" size 20 color LSP_HEAD substitute False
                text ("%d shifts" % h['shifts']) style "lsp_sub" size 13 xalign 1.0
            text ls_q("%s · %s" % (d['employer'], d['boss'])) style "lsp_sub" substitute False
            text ls_q("Shifts: " + j['shiftText']) substitute False
            text ls_q("Pay: " + ls_pay_text(d) + (" (+%s raise)" % E.money(h['raise']) if h['raise'] else '')) substitute False
            text ("Strikes: %d / %d" % (h['strikes'], LD.config['strikesToFire'])) color (LSP_BAD if h['strikes'] else LSP_FG)
            $ upcoming_off = [x for x in h['daysOff'] if x >= gs['day']]
            if upcoming_off:
                text ("Days off: " + ', '.join(E.day_label(x) for x in upcoming_off))
            if offs:
                null height 2
                text "ASK FOR A DAY OFF" style "lsp_cap" color LSP_SUB
                hbox:
                    spacing 6
                    box_wrap True
                    box_wrap_spacing 6
                    for x in offs[:8]:
                        use lsp_btn(ls_short_day(x), Function(ls_phone_act, E.request_day_off, d['id'], x, ok='Day off approved: %s.' % E.day_label(x)), size=13)
            null height 2
            use lsp_btn("Quit", Confirm("Quit %s? You'll lose the shifts and any promotion." % d['employer'], yes=Function(ls_phone_act, E.quit_job, d['id'], ok='You quit.')))
    use ls_h4("Listings")
    for j in opened:
        $ d = j['def']
        use ls_pcard(None):
            text ls_q("%s %s" % (d['icon'], d['title'])) style "lsp_b" size 20 color LSP_HEAD substitute False
            text ls_q(d['employer']) style "lsp_sub" substitute False
            text ls_q(d['blurb']) substitute False
            text ls_q("Shifts: " + j['shiftText']) substitute False
            text ls_q("Pay: " + ls_pay_text(d)) substitute False
            text ls_q("Needs: " + j['reqText'] + (" · Interview: Courage %d" % d['interviewCourage'] if d.get('interviewCourage') else '')) color (LSP_FG if j['reqOk'] else LSP_BAD) substitute False
            null height 2
            if j['applied']:
                text "APPLIED · INTERVIEW ON A WEEKDAY MORNING OR AFTERNOON" style "lsp_cap" color LSP_GOOD
            else:
                use lsp_btn("Apply", Function(ls_phone_act, E.apply_job, d['id'], ok='Applied! Pick "Job interview" on a weekday Morning or Afternoon.'), primary=True, sensitive=j['reqOk'])


# ── Calendar ──

define LSP_CELL = 58

screen phone_cal():
    style_prefix "lsp"
    $ months = ls_months()
    $ mi = ls_phone_month if ls_phone_month is not None else months.index(E.DAYS[gs['day']]['month'])
    $ m = months[mi]
    $ days = [d for d in E.DAYS if d['month'] == m]
    $ pick = ls_phone_pick if ls_phone_pick is not None else gs['day']
    fixed:
        xfill True
        ysize 44
        imagebutton:
            idle LSP.img("icon_back")
            hover LSP.img("icon_back")
            insensitive Transform(LSP.img("icon_back"), alpha=0.25)
            yalign 0.5
            at phone_press
            sensitive (mi > 0)
            action SetVariable('ls_phone_month', max(0, mi - 1))
        text E.MONTHS[m] style "lsp_b" size 24 color LSP_HEAD align (0.5, 0.5)
        imagebutton:
            idle Transform(LSP.img("icon_back"), xzoom=-1.0)
            hover Transform(LSP.img("icon_back"), xzoom=-1.0)
            insensitive Transform(LSP.img("icon_back"), xzoom=-1.0, alpha=0.25)
            xalign 1.0 yalign 0.5
            at phone_press
            sensitive (mi < len(months) - 1)
            action SetVariable('ls_phone_month', min(len(months) - 1, mi + 1))
    $ cells = [None] * days[0]['wd'] + days
    $ cells = cells + [None] * ((7 - len(cells) % 7) % 7)
    hbox:
        spacing 4
        for h in ['S', 'M', 'T', 'W', 'T', 'F', 'S']:
            fixed:
                xysize (LSP_CELL, 18)
                text h style "lsp_cap" color LSP_TIME align (0.5, 0.5)
    vbox:
        spacing 4
        for r in range(len(cells) // 7):
            hbox:
                spacing 4
                for c in cells[r * 7:r * 7 + 7]:
                    if c is None:
                        null width LSP_CELL height LSP_CELL
                    else:
                        $ mk = ls_day_markers(c['index'])
                        $ today = c['index'] == gs['day']
                        $ past = c['index'] < gs['day']
                        button:
                            xysize (LSP_CELL, LSP_CELL)
                            padding (0, 0)
                            background (LSP.frame("badge") if today else (Transform(LSP.frame("row_hover"), alpha=(0.45 if past else 1.0)) if pick != c['index'] else Transform(LSP.frame("row_hover"), matrixcolor=BrightnessMatrix(0.12))))
                            hover_background (LSP.frame("badge") if today else Transform(LSP.frame("row_hover"), matrixcolor=BrightnessMatrix(0.12)))
                            action SetVariable('ls_phone_pick', c['index'])
                            text str(c['dom']) style "lsp_b" size 17 xalign 0.5 ypos 9 color ("#ffffff" if today else (LSP_TIME if past else LSP_HEAD))
                            hbox:
                                xalign 0.5 ypos 38
                                spacing 3
                                for kk, tt in mk[:4]:
                                    add Transform(LSP.img("dot"), xysize=(7, 7), matrixcolor=TintMatrix("#ffffff" if today else LS_MARK_COLORS.get(kk, LSP_FG)))
    if E.DAYS[pick]['month'] == m:
        $ dd = E.DAYS[pick]
        use ls_pcard(LSP_ACCENT):
            text ("%s, %s %d" % (dd['weekday'], dd['monthName'], dd['dom'])) style "lsp_b" size 19 color LSP_HEAD
            text ("Day %d · %s" % (dd['num'], dd['season'])) style "lsp_sub" size 14
            for kk, tt in ls_day_markers(pick):
                text ls_q(tt) size 16 color LS_MARK_COLORS.get(kk, LSP_FG) substitute False
            for sl in E.SLOTS:
                $ its = [x for x in E.slot_plan(gs, pick, sl) if x['c'] != 'event']
                if its:
                    text ls_q("%s: %s" % (E.SLOT_NAME[sl], ', '.join(x['t'] for x in its))) size 15 substitute False
    hbox:
        spacing 14
        box_wrap True
        box_wrap_spacing 6
        for kk, tt in [('rent', 'Rent'), ('event', 'Holiday'), ('shift', 'Shift'), ('invite', 'Plans'), ('bday', 'Birthday')]:
            hbox:
                spacing 5
                add Transform(LSP.img("dot"), xysize=(8, 8), matrixcolor=TintMatrix(LS_MARK_COLORS[kk])) yalign 0.5
                text tt style "lsp_sub" size 13


# ── The week ahead ──

screen phone_plan():
    style_prefix "lsp"
    for d in range(gs['day'], min(len(E.DAYS), gs['day'] + 7)):
        $ today = d == gs['day']
        use ls_pcard(LSP_ACCENT if today else None):
            hbox:
                xfill True
                text (("Today · " if today else "") + E.day_label(d)) style "lsp_b" size 18 color (LSP_ACCENT if today else LSP_HEAD)
                if E.DAYS[d]['events']:
                    text ls_q("★ " + E.DAYS[d]['events'][0]['name']) style "lsp_b" size 13 color LSP_CASH xalign 1.0 yalign 0.5 substitute False
            for si, sl in enumerate(E.SLOTS):
                $ done = today and si < gs['slot']
                $ its = [{'t': '✓ ' + (gs['today'].get(sl) or {}).get('label', ''), 'c': 'done'}] if done else [x for x in E.slot_plan(gs, d, sl) if x['c'] != 'event']
                hbox:
                    xfill True
                    text E.SLOT_NAME[sl] style "lsp_sub" size 14 xsize 104 color (LSP_ACCENT if today and si == gs['slot'] else LSP_TIME)
                    vbox:
                        xsize 270
                        if not its:
                            text "—" size 14 color LSP_DIV
                        for x in its[:3]:
                            text ls_q(x['t']) size 14 color LS_MARK_COLORS.get(x['c'], LSP_FG) substitute False
    text "People only show up here once you've met them. They're at these places at these times. Invites need them to be free." style "lsp_sub" size 13


# ── Stats ──

screen phone_stats():
    style_prefix "lsp"
    for sid in E.STAT_IDS:
        $ st = E.stat_info(gs, sid)
        use ls_pcard(None):
            hbox:
                xfill True
                text st['name'] style "lsp_b" size 20 color LSP_HEAD
                text (("Rank %d · %s" % (st['rank'], st['title'])) if st['rank'] else "") style "lsp_b" size 14 color LSP_ACCENT xalign 1.0 yalign 0.5
            fixed:
                xysize (LSP_W - 40, 6)
                add Transform(LSP.frame("badge"), xysize=(LSP_W - 40, 6), alpha=0.18)
                add Transform(LSP.frame("badge"), xysize=(max(6, int((LSP_W - 40) * st['progress'])), 6))
            text ls_q("Maxed out." if st['next'] is None else "%d / %d to %s" % (st['pts'], st['next'], E.STAT[sid]['ranks'][st['rank']])) style "lsp_sub" size 14 substitute False
            text ls_q("Raised by: " + ls_stat_raisers(sid)) style "lsp_sub" size 13 color LSP_TIME substitute False
    use ls_h4("Bonus days")
    for b in LD.config['bonusRules']:
        text ls_q(b['label']) size 15 color LSP_GOOD substitute False


# ── People ──

screen phone_people():
    style_prefix "lsp"
    for p in E.people_summary(gs):
        $ pdef = E.PEOPLE[p['id']]
        if not p['met']:
            use ls_pcard(None):
                hbox:
                    spacing 14
                    add phone_avatar("?", 52) yalign 0.0
                    vbox:
                        xsize LSP_W - 40 - 66
                        spacing 4
                        text "Not met yet" style "lsp_b" size 19 color LSP_SUB
                        text ls_q(pdef['meetTeaser']) style "lsp_sub" substitute False
                        text ls_q("Where: " + ls_where(pdef)) size 14 substitute False
        else:
            use ls_pcard(p['color']):
                hbox:
                    spacing 14
                    add ls_pavatar(p['id'], 52) yalign 0.0
                    vbox:
                        xsize LSP_W - 40 - 66
                        spacing 4
                        text ls_q(p['name']) style "lsp_b" size 20 color p['color'] substitute False
                        text ls_q(p['title']) style "lsp_sub" size 14 substitute False
                        text ("♥" * p['rank'] + "·" * (10 - p['rank'])) size 18 color p['color'] kerning 1
                text ls_q(p['bio']) size 15 substitute False
                if p['rank'] >= 10:
                    text "MAX RANK" style "lsp_cap" color LSP_GOOD
                elif p['ready']:
                    text "READY · SPEND TIME TOGETHER TO RANK UP" style "lsp_cap" color LSP_GOOD
                elif p['gated']:
                    text ("WAITING ON YOU · NEEDS %s" % p['gated'].upper()) style "lsp_cap" color LSP_CASH
                elif p['stalled']:
                    text "DRIFTING APART" style "lsp_cap" color LSP_CASH
                text ls_q("Where: " + ls_where(pdef)) style "lsp_sub" size 14 substitute False
                $ bd = pdef['birthday'].split('-')
                text ("Birthday: %s %d" % (E.MONTHS[int(bd[1]) - 1], int(bd[2]))) style "lsp_sub" size 14
                text ls_q("Into: " + (', '.join(p['loves']) if p['loves'] else "get closer to find out (Rank 3)")) style "lsp_sub" size 14 substitute False
                if p['hates']:
                    text ls_q("Not into: " + ', '.join(p['hates'])) style "lsp_sub" size 14 substitute False
                $ rl = ls_romance_line(p['id'])
                if rl:
                    text rl style "lsp_b" size 15 color LS_FX['love']


# ── Love ──

screen phone_love():
    style_prefix "lsp"
    $ ro = E.romance_summary(gs)
    $ ms = {'first': 'First date', 'kiss': 'First kiss', 'night': 'A night together'}
    if ro['partner']:
        $ pdef = E.PEOPLE[ro['partner']]
        $ pl = ro['planned']
        use ls_h4("You're with")
        use ls_pcard(pdef['color']):
            hbox:
                spacing 16
                add ls_pavatar(ro['partner'], 76) yalign 0.5
                vbox:
                    yalign 0.5
                    text ls_q("♥ " + pdef['name']) style "lsp_b" size 26 color LS_FX['love'] substitute False
                    text ls_q(pdef['title']) style "lsp_sub" size 14 substitute False
            null height 4
            text ("Closeness %d/100%s" % (ro['closeness'], ' · on thin ice' if ro['closeness'] < 35 else (' · solid' if ro['closeness'] >= 75 else ''))) style "lsp_b" size 16 color (LSP_BAD if ro['closeness'] < 35 else LSP_FG)
            fixed:
                xysize (LSP_W - 40, 6)
                add Transform(LSP.frame("badge"), xysize=(LSP_W - 40, 6), alpha=0.18)
                add Transform(LSP.frame("badge"), xysize=(max(6, int((LSP_W - 40) * ro['closeness'] / 100.0)), 6), matrixcolor=TintMatrix(pdef['color']))
            text ("Together since %s · %d date%s%s" % (E.day_label(ro['since']), ro['dates'], '' if ro['dates'] == 1 else 's', (' · %d days since you saw them' % ro['daysApart']) if ro['daysApart'] > 6 else '')) style "lsp_sub" size 14
            if ro['milestones']:
                text ("Milestones: " + ' · '.join(ms[m] for m in ro['milestones'])) size 15 color LS_FX['love']
            if ro['caught']:
                text "They caught you once. Twice and it's over." style "lsp_b" size 15 color LSP_BAD
            if pl:
                text ls_q("Next date: %s · %s · %s at %s" % (E.day_label(pl['day']), E.SLOT_NAME[pl['slot']], E.DATES[pl['spot']]['name'], E.LOCS[E.DATES[pl['spot']]['loc']]['name'])) style "lsp_b" size 15 color LSP_CASH substitute False
            null height 4
            hbox:
                spacing 8
                if pl:
                    use lsp_btn("Cancel date", Confirm("Cancel the date? They won't love it.", yes=Function(ls_phone_act, E.cancel_date, ok='Date cancelled.')))
                elif ls_phone_dates_for != ro['partner']:
                    use lsp_btn("Ask out", SetVariable('ls_phone_dates_for', ro['partner']), primary=True)
                use lsp_btn("Call to break up", Confirm("Call %s and end it? This can't be undone this year." % pdef['short'], yes=Function(ls_break_up)))
            if not pl and ls_phone_dates_for == ro['partner']:
                use ls_date_list(ro['partner'], False)
    else:
        use ls_h4("Single")
        text "Get close to someone (Rank 9) and their story will give you a chance to say how you feel. You can also call and tell them, any time after. Choices marked 💗 are flirting." style "lsp_sub"
    $ others = [p for p in ro['people'] if p['met'] and not p['partner']]
    if others:
        use ls_h4("Everyone else" if ro['partner'] else "People")
        for p in others:
            $ pdef = E.PEOPLE[p['id']]
            use ls_pcard(pdef['color']):
                hbox:
                    xfill True
                    hbox:
                        spacing 12
                        add ls_pavatar(p['id'], 44) yalign 0.5
                        text ls_q(pdef['short']) style "lsp_b" size 19 color pdef['color'] yalign 0.5 substitute False
                    text ("RANK %d" % p['rank']) style "lsp_cap" color LSP_TIME xalign 1.0 yalign 0.5
                text ls_love_status(p) size 15
                if p['canConfess']:
                    use lsp_btn("Call %s and tell them" % pdef['short'], Function(ls_confess, p['id']), primary=True)
                if p['canSecretDate'] and not ro['planned']:
                    text ls_q("You're seeing %s. If they find out, it's on you." % E.PEOPLE[ro['partner']]['short']) style "lsp_b" size 14 color LSP_BAD substitute False
                    if ls_phone_dates_for == p['id']:
                        use ls_date_list(p['id'], True)
                    else:
                        use lsp_btn("Ask out anyway", SetVariable('ls_phone_dates_for', p['id']))
    if gs['romance']['history']:
        use ls_h4("History")
        vbox:
            xfill True
            spacing 8
            for h in gs['romance']['history']:
                use lsp_row(E.PEOPLE[h['pid']]['short'], "%s – %s" % (ls_short_day(h['from']), 'now' if h['to'] is None else ls_short_day(h['to'])), E.PEOPLE[h['pid']]['color'])


# Date spots and times for the next week, each its own row.
screen ls_date_list(pid, secret):
    style_prefix "lsp"
    $ opts = E.date_options(gs, pid)
    if not opts:
        text "No date spots open this week." style "lsp_sub"
    else:
        text "PICK A TIME AND PLACE · ♥ = A SPOT THEY LOVE" style "lsp_cap" color LSP_SUB
        vbox:
            xfill True
            spacing 0
            for o in opts[:24]:
                $ act = Confirm("Go on a date with %s behind %s's back? You might get caught." % (E.PEOPLE[pid]['short'], E.PEOPLE[gs['romance']['partner']]['short']), yes=Function(ls_plan, pid, o, True)) if secret else Function(ls_plan, pid, o)
                button:
                    xfill True
                    padding (10, 7)
                    background None
                    hover_background LSP.frame("row_hover")
                    insensitive_background None
                    action act
                    sensitive (o['cost'] <= gs['cash'])
                    text ls_q(o['label'] + (' ♥' if o['loved'] else '')) size 15 color (LS_FX['love'] if o['loved'] else LSP_FG) hover_color "#ffffff" insensitive_color LSP_TIME substitute False
            if len(opts) > 24:
                text ("…and %d more later in the week." % (len(opts) - 24)) style "lsp_sub" size 14
        use lsp_btn("Never mind", SetVariable('ls_phone_dates_for', None))
