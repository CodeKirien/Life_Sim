"""Plays full years headless with simple strategies, to catch errors and check the economy and romance balance.

Usage: python3 tools/simulate.py [games=20] [strategy=mixed|worker|social|slacker|romance|cheater]
Set TRACE=1 to print relationship progress.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'game'))

from lifesim import data as D  # noqa: E402
from lifesim import engine as E  # noqa: E402

TRACE = bool(os.environ.get('TRACE'))


def play(strategy, seed):
    x = [seed * 9301 + 49297]

    def r():
        x[0] = (x[0] * 9301 + 49297) % 233280
        return x[0] / 233280.0

    E.set_rng(r)
    romantic = strategy in ('romance', 'cheater')
    gender = E.GENDERS[seed % 3]
    s = E.new_game('Tester', gender)
    # Romance strategies pick one person who could be into the player and focus on them.
    cands = [p['id'] for p in D.people if E.interested(s, p['id'])]
    target = cands[seed % len(cands)] if romantic else None

    def gated():
        """The stat the target's next rank is waiting on, if any."""
        p = next((q for q in E.people_summary(s) if q['id'] == target), None)
        return E.PEOPLE[target]['gateStat'] if p and p['gated'] else None

    def raises(o, stat):
        a = E.ACTS.get(o['key'].split(':')[1])
        return (a.get('gains') or {}).get(stat, 0) if a else 0

    def first_of(os_, *preds):
        for f in preds:
            for i, o in enumerate(os_):
                if f(o):
                    return i
        return 0

    guard = 0
    while not s['ended'] and guard < 2000:
        guard += 1
        # Apply for the best job we qualify for.
        for j in [j for j in E.job_listings(s) if not j['held'] and not j['applied'] and j['reqOk']]:
            pay = j['def']['pay']
            if not s['jobs'] or (strategy == 'worker' and len(s['jobs']) < 2) or (pay > 90 and all(E.JOBS[h['id']]['pay'] < pay for h in s['jobs'])):
                if len(s['jobs']) >= 2:
                    E.quit_job(s, sorted(s['jobs'], key=lambda h: E.JOBS[h['id']]['pay'])[0]['id'])
                E.apply_job(s, j['def']['id'])
        for t in s['texts']:
            if t['action'] and t['action'].get('type') == 'offer' and not t['action'].get('done'):
                E.answer_offer(s, t['action']['offer'], strategy == 'worker')
        if romantic:
            ro = E.romance_summary(s)
            if not ro['partner'] and E.can_confess(s, target):
                E.confess(s, target)
            if ro['partner'] and not ro['planned']:
                other = next((p for p in ro['people'] if p['canSecretDate']), None) if strategy == 'cheater' else None
                who = other['id'] if other and r() < 0.4 else ro['partner']
                ds = [d for d in E.date_options(s, who) if d['cost'] <= s['cash'] - 200]
                d = next((d for d in ds if d['loved']), ds[0] if ds else None)
                if d and r() < 0.5:
                    E.plan_date(s, who, d['spot'], d['day'], d['slot'])
        opts = [o for o in E.options(s) if not o.get('locked')]
        if not opts:
            raise RuntimeError('No options on day %d slot %d' % (s['day'], s['slot']))

        def by(k):
            return [o for o in opts if o['kind'] == k]

        def with_target(o):
            return o.get('pid') == target and o['kind'] in ('hangout', 'meet', 'invite')

        g = gated() if romantic else None
        if strategy == 'slacker':
            choice = (by('scroll') or [opts[int(r() * len(opts))]])[0]
        elif by('shift') and (strategy != 'social' or r() < 0.9):
            choice = by('shift')[0]
        elif by('interview'):
            choice = by('interview')[0]
        elif by('date'):
            choice = by('date')[0]
        elif by('moment'):
            choice = by('moment')[0]
        elif romantic and g and any(o['kind'] == 'activity' and raises(o, g) for o in opts):
            choice = sorted([o for o in opts if o['kind'] == 'activity' and raises(o, g)], key=lambda o: -raises(o, g))[0]
        elif romantic and any(with_target(o) for o in opts):
            choice = next(o for o in opts if with_target(o))
        elif romantic and any(target in (o.get('companions') or []) for o in opts) and r() < 0.8:
            choice = next(o for o in opts if target in (o.get('companions') or []))
        elif strategy != 'worker' and by('invite'):
            choice = by('invite')[0]
        elif strategy in ('social', 'romance', 'cheater') and (by('hangout') or by('meet')):
            choice = by('meet')[0] if by('meet') else by('hangout')[int(r() * len(by('hangout')))]
        elif s['cash'] < 400 and any(o['key'] == 'act:delivery' for o in opts):
            choice = next(o for o in opts if o['key'] == 'act:delivery')
        else:
            pool = [o for o in opts if o['kind'] != 'scroll']
            choice = pool[int(r() * len(pool))]
        comps = choice.get('companions') or []
        comp = None
        if comps:
            if romantic and target in comps:
                comp = target
            elif r() < 0.5:
                comp = comps[0]
        E.choose(s, choice['key'], comp)
        if s['pending']:
            sc = E.pending_scene(s)
            os_ = E.scene_options(s)
            idx = int(r() * len(os_)) if os_ else 0
            if strategy == 'social':
                idx = next((i for i, o in enumerate(os_) if o['score'] == 'great' and not o['flirt']), -1)
            if romantic:
                idx = first_of(os_, lambda o: o['confess'] and sc['pid'] == target,
                               lambda o: o['flirt'] and not o['confess'] and (sc['pid'] == target or strategy == 'cheater'),
                               lambda o: o['score'] == 'great' and not o['flirt'])
            E.resolve_scene(s, os_[max(0, idx)]['id'] if os_ else None)
        if TRACE and s['romance']['partner'] and s['slot'] == 0:
            ro = s['romance']
            print('  seed %d day %d %s closeness %d apart %d dates %d caught %d' % (seed, s['day'], ro['partner'], ro['closeness'], s['day'] - ro['lastSeen'], ro['dates'], ro['caught']))
        if TRACE:
            for q in s['queue']:
                print('  seed %d day %d SCENE %s %s' % (seed, s['day'], q['banner']['k'], q['pid']))
        del s['queue'][:]
    return E.review(s)


def main():
    games = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    strategies = [sys.argv[2]] if len(sys.argv) > 2 else ['mixed', 'worker', 'social', 'slacker', 'romance', 'cheater']
    for st in strategies:
        results = [play(st, i) for i in range(1, games + 1)]

        def avg(f):
            return int(round(sum(f(r) for r in results) / float(len(results))))

        evicted = len([r for r in results if r['ended'] == 'evicted'])
        print('\n== %s (%d games) ==' % (st, games))
        print('evicted: %d, avg days: %d, final cash: %d, earned: %d, spent: %d' % (evicted, avg(lambda r: r['daysPlayed']), avg(lambda r: r['cash']),
                                                                                  avg(lambda r: r['earned']), avg(lambda r: r['spent'])))
        names = ' '.join(x['name'][:4] for x in results[0]['stats'])
        ranks = ' '.join('%.1f' % (sum(r['stats'][i]['rank'] for r in results) / float(games)) for i in range(len(results[0]['stats'])))
        print('stat ranks: %s = %s' % (names, ranks))
        print('people met: %d, avg top rank: %d, rank-10s: %.2f' % (avg(lambda r: len(r['people'])), avg(lambda r: r['best']['rank'] if r['best'] else 0),
                                                                    sum(len(r['endings']) for r in results) / float(games)))
        print('slots: %s, tempted: %d, fired: %.2f, missed moments: %.2f' % (results[0]['kinds'], avg(lambda r: r['tempted']),
                                                                             sum(len(r['fired']) for r in results) / float(games),
                                                                             sum(len(r['missed']) for r in results) / float(games)))
        print('jobs: %s' % ' | '.join('+'.join(r['jobsHeld']) for r in results[:3]))
        ro = [r['romance'] for r in results]
        first = [x['history'][0]['from'] for x in ro if x['history']]
        ended = sum(len([h for h in x['history'] if h['ended']]) for x in ro)
        by_them = sum(len([h for h in x['history'] if h['ended'] == 'them']) for x in ro)
        print('romance: dating at end %d/%d, ever dated %d, avg first day %s, breakups %d (%d by them), dates %d, milestones %s' % (
            len([x for x in ro if x['partner']]), games, len(first), int(round(sum(first) / float(len(first)))) if first else '-', ended, by_them,
            avg(lambda r: r['romance']['dates']), ','.join(str(len(x['partner']['milestones'])) for x in ro if x['partner'])))


if __name__ == '__main__':
    main()
