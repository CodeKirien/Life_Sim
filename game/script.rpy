# The day loop: pick a place on the map, pick something to do there, play whatever scene that leads to, sleep, repeat.
#
# The rules live in game/lifesim/engine.py (plain Python, also run headless by tools/simulate.py).
# The game state is one dict, `gs`. The engine changes it; this file and the screens only read it,
# except through engine functions.
#
# Rollback: you can scroll back through dialogue, but never back past a choice the engine has acted on
# (renpy.block_rollback() after each one). Otherwise you could undo getting caught.

init -10 python:
    import lifesim.engine as E
    from lifesim import data as LD

    E.set_rng(renpy.random.random)

    def ls_after_load():
        """Bring an older save up to date (new fields, people taken out of the game)."""
        if getattr(store, 'gs', None):
            E.upgrade(store.gs)

    config.after_load_callbacks.append(ls_after_load)

    def ls_person(pid):
        return E.PEOPLE[pid]

    def ls_resolve(opt_id):
        """Called by a scene's menu option the moment it's picked."""
        global ls_result
        ls_result = E.resolve_scene(gs, opt_id)
        renpy.block_rollback()

    def ls_show(opt_id):
        """Should this menu option show? (💗 options and the Rank 9 confession depend on who you are.)"""
        pend = gs['pending']
        if not pend or pend['type'] != 'rank':
            return True
        return E.option_visible(gs, pend['pid'], pend['rank'], opt_id)

    def ls_text(t):
        """Data text (texts.py, activity lines) with {name} filled in. Say it with [var!q] so markup in it stays literal."""
        return E.fill(t, {'name': gs['name'] if gs else player_name})

default gs = None
default player_name = "You"
default p_name = ""
default other_name = ""
default ls_result = None
default ls_res = None
default ls_view_loc = None
default ls_tod = "day"
default ls_date_labels = []
default ls_seen_how = False


label start:
    scene black
    $ ls_stage('home', 'night')
    python:
        player_name = renpy.input("What's your name?", default="", length=16).strip() or "Alex"
    menu:
        "Who are you? (People in this city are into different people. It changes who might fall for you.)"
        "A woman":
            $ ls_gender = 'woman'
        "A man":
            $ ls_gender = 'man'
        "Nonbinary":
            $ ls_gender = 'nonbinary'
    $ gs = E.new_game(player_name, ls_gender)
    $ ls_day_cash = gs['cash']
    $ renpy.block_rollback()
    $ ls_stage('home', 'night')
    call story_opening
    call screen how_to_play
    $ ls_seen_how = True
    jump ls_loop


label ls_loop:
    $ renpy.block_rollback()
    if gs['ended']:
        jump ls_end
    call ls_play_queue
    $ ls_opts = E.options(gs)
    # Oversleeping: there's nowhere to go.
    if len(ls_opts) == 1 and ls_opts[0]['kind'] == 'oversleep':
        $ ls_view_loc = 'home'
    $ ls_tod = E.tod(E.SLOTS[gs['slot']])
    $ renpy.hide_screen('scene_banner')
    $ ls_notify_texts()
    if ls_view_loc:
        $ ls_stage(ls_view_loc, ls_tod)
        call screen location(ls_view_loc)
    else:
        scene black
        call screen city_map
    $ ls_act = _return
    $ ls_picking = None
    if ls_act[0] == 'map':
        $ ls_view_loc = None
    elif ls_act[0] == 'loc':
        $ ls_view_loc = ls_act[1]
    elif ls_act[0] == 'do':
        call ls_do(ls_act[1], ls_act[2])
    elif ls_act[0] == 'phone_call':
        call ls_phone_call(ls_act[1], ls_act[2])
    jump ls_loop


# Do one option, then play whatever it leads to.
label ls_do(key, companion=None):
    python:
        try:
            ls_res = E.choose(gs, key, companion)
        except E.NotAnOption as e:
            renpy.notify(str(e))
            ls_res = None
    if ls_res is None:
        return
    $ renpy.block_rollback()
    $ ls_view_loc = None
    $ ls_tod = ls_res['tod']
    $ ls_loc = ls_res['loc'] or 'home'
    $ ls_stage(ls_loc, ls_tod)
    if ls_res['scene'] and ls_res['scene']['type'] == 'moment':
        $ ls_stage(ls_loc, ls_tod, ls_res['scene']['pid'])
        $ ls_banner({'k': 'ONE NIGHT ONLY', 'n': ls_res['title'], 'tt': ls_res['place']}, ls_res['scene']['pid'])
        call expression ls_res['scene']['label']
        $ ls_cg(None)
    if gs['pending']:
        call ls_play_pending(ls_loc)
    elif ls_res['labels']:
        $ ls_who = ls_res['pid'] if ls_res['kind'] in ('hangout', 'invite') else ls_res['companion']
        $ ls_stage(ls_loc, ls_tod, ls_who)
        $ ls_hangouts = list(ls_res['labels'])
        while ls_hangouts:
            $ ls_next = ls_hangouts.pop(0)
            call expression ls_next
    # Narration from the activity itself (shift lines, the phone winning, ...).
    $ ls_lines = list(ls_res['lines'])
    while ls_lines:
        $ ls_line = ls_text(ls_lines.pop(0))
        "[ls_line!q]"
    if ls_has_result(ls_res):
        call screen result_card(ls_res)
    call ls_play_queue
    if ls_res['dayEnd']:
        scene black with dissolve
        call screen day_card(ls_res['dayEnd'])
        $ ls_day_cash = gs['cash']
    return


# The engine's pending scene: a rank-up or a date. The label's menu calls ls_resolve(); this plays what follows.
label ls_play_pending(loc='home'):
    $ ls_sc = E.pending_scene(gs)
    $ ls_result = None
    $ p_name = E.PEOPLE[ls_sc['pid']]['short']
    $ ls_date_labels = ls_sc.get('person_labels') or []
    $ ls_stage(ls_sc['loc'] or loc, ls_tod, ls_sc['pid'])
    $ ls_banner(ls_sc['banner'], ls_sc['pid'])
    call expression ls_sc['label']
    # A scene with no menu resolves here.
    if gs['pending']:
        $ ls_resolve(None)
    if ls_result:
        $ ls_extra = list(ls_result['extra'])
        while ls_extra:
            $ ls_next = ls_extra.pop(0)
            call expression ls_next
        if ls_result['kind'] == 'date':
            call screen date_card(ls_result)
        else:
            call screen rank_card(ls_result)
    $ ls_cg(None)
    return


# A date's partner-specific lines, called from the middle of every date_<spot> label.
label ls_date_person:
    $ ls_dl = list(ls_date_labels)
    while ls_dl:
        $ ls_next = ls_dl.pop(0)
        call expression ls_next
    return


# Scenes the engine queued: jealousy, breakups.
label ls_play_queue:
    $ ls_qe = E.pop_scene(gs)
    while ls_qe:
        $ other_name = ls_qe.get('other') or ''
        $ p_name = E.PEOPLE[ls_qe['pid']]['short']
        $ ls_stage(ls_view_loc or 'home', E.tod(E.SLOTS[min(gs['slot'], 3)]), ls_qe['pid'])
        $ ls_banner(ls_qe['banner'], ls_qe['pid'])
        call expression ls_qe['label']
        $ renpy.block_rollback()
        $ ls_qe = E.pop_scene(gs)
    return


# Telling someone how you feel, or ending it, from the phone: you call them first. Hang up before they
# pick up and nothing happens. Once they answer, you ask to meet, and the scene plays in person.
label ls_phone_call(pid, kind):
    $ renpy.block_rollback()
    $ ls_stage(ls_view_loc or 'home', E.tod(E.SLOTS[min(gs['slot'], 3)]))
    $ phone_set_clock(ls_phone_clock())
    call phone_call(E.PEOPLE[pid]['short'], incoming=False)
    if not _return:
        $ renpy.notify("You hung up before %s picked up." % E.PEOPLE[pid]['short'])
        return
    $ renpy.pause(1.8, hard=True)
    $ phone_hang_up()
    $ ls_sc = E.confess(gs, pid) if kind == 'confess' else E.break_up(gs)
    if ls_sc:
        call ls_phone_scene(ls_sc)
    return


# The scene that follows the call.
label ls_phone_scene(sc):
    $ renpy.block_rollback()
    $ p_name = E.PEOPLE[sc['pid']]['short']
    $ ls_stage(ls_view_loc or 'home', E.tod(E.SLOTS[gs['slot']]), sc['pid'])
    $ ls_banner(sc['banner'], sc['pid'])
    $ ls_pl = list(sc['labels'])
    while ls_pl:
        $ ls_next = ls_pl.pop(0)
        call expression ls_next
    if E.R(gs)['partner'] == sc['pid']:
        call screen rank_card({'pid': sc['pid'], 'rank': gs['people'][sc['pid']]['rank'], 'romance': 'dating', 'kind': 'rank'})
    $ ls_cg(None)
    return


label ls_end:
    $ renpy.block_rollback()
    if gs['ended'] == 'evicted':
        $ ls_stage('river', 'night')
        call story_evicted
    else:
        $ ls_stage('rooftop', 'night')
        call story_finale
    call screen review_screen(E.review(gs))
    return
