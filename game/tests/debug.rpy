# Test-only helpers: jump straight into a prepared game state. Not included in builds (see options.rpy).
# Used by game/tests/smoke.rpy, and handy from the console (Shift+O): renpy.jump("debug_romance")

init python:
    def debug_state(pid=None, rank=8, gender='man', ready=True, day_kind=None):
        """A fresh game, fast-forwarded: stats high, everyone met, `pid` at `rank` and ready for the next.
        Moves to the first slot where `pid` is at one of their spots."""
        global gs, player_name
        player_name = 'Sam'
        s = E.new_game('Sam', gender)
        s['cash'] = 3000
        for k in s['stats']:
            s['stats'][k] = 400
        for p in E.PEOPLE:
            s['people'][p]['met'] = True
            s['people'][p]['rank'] = 3
            s['people'][p]['pts'] = E.thr(3)
        if pid:
            p = s['people'][pid]
            p['rank'] = rank
            p['pts'] = E.thr(rank + 1) if ready else E.thr(rank)
            df = E.PEOPLE[pid]
            for d in range(1, 60):
                for si, sl in enumerate(E.SLOTS):
                    if E.spot_at(df, E.DAYS[d], sl):
                        s['day'], s['slot'] = d, si
                        gs = s
                        return
        gs = s

label debug_romance:
    $ debug_state('rosa', 8, 'man')
    $ ls_view_loc = None
    jump ls_loop

label debug_dating:
    $ debug_state('rosa', 9, 'man', ready=False)
    $ E.start_dating(gs, 'rosa', 'rank9')
    $ gs['romance']['flirt']['theo'] = 0
    $ ls_view_loc = None
    jump ls_loop
