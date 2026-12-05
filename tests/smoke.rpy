# Automated playthroughs. Run with:  renpy.sh <project> test smoke   (needs a display; tools/test.sh uses Xvfb)
# Screenshots go to the folder in the SHOTS environment variable (default: tests/shots).

init python:
    import os as _os
    def shot(name):
        d = _os.environ.get('SHOTS') or _os.path.join(config.basedir, 'tests', 'shots')
        if not _os.path.isdir(d):
            _os.makedirs(d)
        renpy.screenshot(_os.path.join(d, name + '.png'))

testcase new_game:
    pause 1.0
    $ shot("00-title")
    click "New game"
    pause 1.5
    type "Sam"
    keysym "K_RETURN"
    pause 1.0
    $ shot("01-gender")
    click "A man"
    advance until screen "how_to_play" timeout 60
    $ shot("02-howto")
    click "GOT IT"
    pause until screen "city_map" timeout 20
    pause 1.0
    $ shot("03-map")
    run SetVariable('ls_test_act', ('loc', 'home'))
    pause until screen "location" timeout 20
    pause 1.0
    $ shot("04-home")
    run SetVariable('ls_test_act', ('map',))
    pause until screen "city_map" timeout 10
    run Show("phone")
    pause 1.0
    $ shot("05-phone-texts")
    run Function(ls_phone_go, 'jobs')
    pause 0.5
    $ shot("06-phone-jobs")
    run Function(ls_phone_go, 'cal')
    pause 0.5
    $ shot("07-phone-cal")
    run Function(ls_phone_go, 'plan')
    pause 0.5
    $ shot("08-phone-plan")
    run Function(ls_close_phone)
    pause 0.5
    run ShowMenu('save')
    pause 1.0
    $ shot("09a-save")
    keysym "K_ESCAPE"
    pause 0.5
    run ShowMenu('preferences')
    pause 1.0
    $ shot("09b-settings")
    keysym "K_ESCAPE"
    pause 0.5

# Spends a whole day at home, to see the result and day cards.
testcase day:
    run Start("debug_romance")
    pause until screen "city_map" timeout 20
    $ _k = [o for o in E.options(gs) if o['loc'] == 'home' and not o.get('locked')][0]['key']
    run SetVariable('ls_test_act', ('do', _k, None))
    advance until screen "result_card" timeout 60
    pause 0.6
    $ shot("30-result")
    advance until screen "city_map" timeout 30
    $ gs['slot'] = 3
    $ _k = [o for o in E.options(gs) if o['loc'] == 'home' and not o.get('locked')][0]['key']
    run SetVariable('ls_test_act', ('do', _k, None))
    advance until screen "day_card" timeout 60
    pause 0.8
    $ shot("31-day")
    advance until screen "city_map" timeout 30
    pause 0.5

testcase romance:
    run Start("debug_romance")
    pause until screen "city_map" timeout 20
    pause 1.0
    $ shot("10-map-rosa")
    run SetVariable('ls_test_act', ('loc', 'cafe'))
    pause until screen "location" timeout 20
    pause 1.0
    $ shot("11-cafe")
    run SetVariable('ls_test_act', ('do', 'hangout:rosa', None))
    pause until screen "say" timeout 20
    pause 1.2
    $ shot("11b-dialogue")
    advance until screen "choice" timeout 60
    pause 0.5
    $ shot("12-rank9-menu")
    click "Rosa. I don't want"
    advance until screen "rank_card" timeout 60
    pause 0.6
    $ shot("13-dating")
    advance until screen "city_map" timeout 60
    run [SetVariable('ls_phone_tab', 'love'), Show('phone')]
    pause 0.8
    $ shot("14-love")

testcase dating:
    run Start("debug_dating")
    pause until screen "city_map" timeout 20
    run [SetVariable('ls_phone_tab', 'love'), SetVariable('ls_phone_dates_for', 'rosa'), Show('phone')]
    pause 0.8
    $ shot("20-ask-out")
    $ _o = [o for o in E.date_options(gs, 'rosa') if o['day'] == gs['day']][0]
    $ ls_plan('rosa', _o)
    run Function(ls_close_phone)
    pause 0.5
    $ shot("21-map-date")
    run SetVariable('ls_test_act', ('loc', _o['loc']))
    pause until screen "location" timeout 20
    pause 0.8
    $ shot("22-date-location")
    run SetVariable('ls_test_act', ('do', 'date:rosa:%s' % _o['spot'], None))
    advance until screen "choice" timeout 60
    pause 0.5
    $ shot("23-date-menu")
    keysym "K_DOWN"
    keysym "K_RETURN"
    advance until screen "date_card" timeout 60
    pause 0.6
    $ shot("24-date-card")

# The phone skin's extras: a text notification, a chat, answering a shift offer (with typing dots), and the call before a breakup.
testcase phone:
    run Start("debug_dating")
    pause until screen "city_map" timeout 20
    $ E.add_text(gs, 'rosa', "Are you up? I can't stop thinking about that song from last night.")
    $ E.add_text(gs, 'rosa', "Okay that sounded dramatic. Coffee tomorrow?")
    $ ls_notify_texts()
    pause 0.6
    $ shot("40-notify")
    run [SetVariable('ls_phone_tab', 'texts'), Show('phone')]
    pause 0.8
    $ shot("41-texts")
    run Function(ls_open_thread, 'rosa')
    pause 0.5
    $ shot("42-thread")
    assert eval (ls_phone_reveal == len(ls_thread_texts('rosa')))
    # Answering a shift offer: your reply at once, then their typing dots, then their reply.
    $ gs['offers'].append({'id': 999, 'job': 'none', 'day': gs['day'] + 2, 'slot': 'evening', 'heavy': False, 'pay': 90, 'who': 'Dana'})
    $ E.add_text(gs, 'jobs', "Dana: Hey, any chance you could cover an evening shift? Pays $90.", {'type': 'offer', 'offer': 999})
    run Function(ls_open_thread, 'jobs')
    pause 0.4
    run Function(ls_answer_offer, 999, True)
    pause 0.3
    $ shot("43-typing")
    pause 3.0
    $ shot("43b-reply")
    assert eval (ls_phone_reveal == len(ls_thread_texts('jobs')))
    $ E.earn(gs, 240, 'Juniper Café shift')
    $ E.spend(gs, 55, 'Groceries', 'groceries')
    $ E.spend(gs, 12, 'The Lantern (open mic)', 'activities')
    run Function(ls_phone_go, 'bank')
    pause 0.5
    $ shot("44-bank")
    run Function(ls_phone_go, 'stats')
    pause 0.5
    $ shot("45-stats")
    run Function(ls_phone_go, 'people')
    pause 0.5
    $ shot("46-people")
    run Function(ls_phone_go, 'love')
    pause 0.5
    $ shot("47-love")
    run Function(ls_close_phone)
    pause 0.3
    run SetVariable('ls_test_act', ('phone_call', 'rosa', 'breakup'))
    pause until screen "phone_call_screen" timeout 20
    pause 0.8
    $ shot("48-calling")
    pause until screen "phone_incall_screen" timeout 10
    pause 0.6
    $ shot("49-incall")
    advance until screen "city_map" timeout 60
    assert eval (not gs['romance']['partner'])
