# Game logic. No Ren'Py here: the screens and labels call these functions, and tools/simulate.py runs them headless.
# All content comes from lifesim.data; nothing here names a specific activity, job or person.
#
# Dialogue lives in game/story/*.rpy. Where the engine used to hand the UI lines of dialogue, it now hands back
# label names (see the *_label helpers below), and the Ren'Py side calls them.
#
# State is a plain dict of dicts and lists, so it pickles into Ren'Py saves and is easy to inspect.

import datetime
import random as _random
import re

from lifesim import data as D

cfg = D.config
rc = cfg['romance']

SLOTS = ['morning', 'afternoon', 'evening', 'late']
SLOT_NAME = {'morning': 'Morning', 'afternoon': 'Afternoon', 'evening': 'Evening', 'late': 'Late Night'}
WEEKDAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
STAT_IDS = [st['id'] for st in D.stats]
STAT = {st['id']: st for st in D.stats}
PEOPLE = {p['id']: p for p in D.people}
JOBS = {j['id']: j for j in D.jobs}
ACTS = {a['id']: a for a in D.activities}
EVENTS = {e['id']: e for e in D.events}
LOCS = {l['id']: l for l in D.locations}
DATES = {d['id']: d for d in D.dates}
PLACE_LOC = {}
for _l in D.locations:
    for _pl in _l.get('places', []):
        PLACE_LOC[_pl] = _l['id']
GENDERS = ['woman', 'man', 'nonbinary']


def loc_of(src, place=None):
    """Which map location something happens at: its own `loc`, else the location that lists its place label."""
    if src and src.get('loc'):
        return src['loc']
    return PLACE_LOC.get(place or (src and src.get('place')), 'home')


# Randomness goes through one function, so Ren'Py can swap in renpy.random and the simulator can seed it.
_rng = _random.random


def set_rng(fn):
    global _rng
    _rng = fn


def rand():
    return _rng()


def pick(arr):
    return arr[int(rand() * len(arr))]


def money(n):
    n = int(round(n))
    return ('−$' if n < 0 else '$') + '{:,}'.format(abs(n))


def fill(tpl, vars):
    return re.sub(r'\{(\w+)\}', lambda m: str(vars[m.group(1)]) if m.group(1) in vars else m.group(0), str(tpl))


def clamp(n):
    return max(0, min(100, int(round(n))))


# ── Calendar ───────────────────────────────────────────

def _hash(n):
    # The same hash as the old JS version (mulberry32 step), so the weather is unchanged.
    M = 0xffffffff

    def imul(a, b):
        return ((a & M) * (b & M)) & M

    t = (n + 0x6d2b79f5) & M
    t = imul(t ^ (t >> 15), t | 1)
    t = t ^ ((t + imul(t ^ (t >> 7), t | 61)) & M)
    return ((t ^ (t >> 14)) & M) / 4294967296.0


def _build_days():
    C = D.calendar
    start = datetime.date.fromisoformat(C['start'])
    key = {}
    for iso, what, typ in C['keyDates']:
        names = [x.strip() for x in what.split(';')]
        types = [x.strip() for x in typ.split(';')]
        key[iso] = [{'name': nm, 'type': types[i] if i < len(types) else types[0]} for i, nm in enumerate(names)]
    out = []
    for i in range(C['length']):
        d = start + datetime.timedelta(days=i)
        iso = d.isoformat()
        wd = (d.weekday() + 1) % 7  # Sunday = 0, like the data files
        events = [e for e in key.get(iso, []) if e['type'] != 'Bills']
        season = C['seasons'][0]['season']
        for s in C['seasons']:
            if iso >= s['from']:
                season = s['season']
        wx = C['weather'][season]
        r, acc, weather = _hash(i * 7919 + 101), 0, 'clear'
        for k, v in wx.items():
            acc += v
            if r < acc:
                weather = k
                break
        out.append({
            'index': i, 'num': i + 1, 'iso': iso, 'wd': wd, 'weekday': WEEKDAYS[wd], 'month': d.month - 1, 'monthName': MONTHS[d.month - 1],
            'dom': d.day, 'events': events, 'rent': d.day == 1, 'weekend': wd in (0, 6),
            'federal': any('Federal holiday' in e['type'] for e in events), 'season': season, 'weather': weather,
        })
    return out


DAYS = _build_days()
DAY_INDEX = {d['iso']: d['index'] for d in DAYS}


def day_label(i):
    if 0 <= i < len(DAYS):
        d = DAYS[i]
        return '%s %s %d' % (d['weekday'][:3], d['monthName'][:3], d['dom'])
    return ''


def has_event(day, name):
    return any(e['name'] == name for e in day['events'])


def tod(slot):
    """Background time of day for a slot."""
    return 'evening' if slot == 'evening' else 'night' if slot == 'late' else 'day'


def bonus_rules_for(day):
    out = []
    for r in cfg['bonusRules']:
        w = r['when']
        if w.get('weather') and w['weather'] != day['weather']:
            continue
        if 'weekend' in w and w['weekend'] != day['weekend']:
            continue
        if w.get('federal') and not day['federal']:
            continue
        if w.get('event') and not has_event(day, w['event']):
            continue
        out.append(r)
    return out


# ── State ──────────────────────────────────────────────

def new_game(name, gender):
    s = {
        'v': 3, 'name': name or 'You', 'day': 0, 'slot': 0, 'cash': cfg['startCash'],
        'player': {'gender': gender if gender in GENDERS else 'nonbinary'},
        'romance': new_romance(), 'queue': [],
        'stats': {sid: 0 for sid in STAT_IDS},
        'people': {p['id']: new_person() for p in D.people},
        'jobs': [], 'applications': [], 'overslept': False, 'today': {},
        'texts': [], 'textSeq': 0, 'invites': [], 'offers': [],
        'inventory': {'gifts': 0}, 'ledger': [], 'flags': {}, 'missedRents': 0, 'ended': None, 'pending': None,
        'log': {
            'counts': {}, 'kinds': {'work': 0, 'stat': 0, 'social': 0, 'money': 0, 'scroll': 0, 'other': 0, 'lost': 0},
            'earned': 0, 'spent': 0, 'spentBy': {}, 'events': [], 'moments': [], 'missed': [], 'tempted': 0, 'rankUps': [], 'statRanks': [],
            'shifts': 0, 'jobsHeld': [], 'firedFrom': [], 'gifts': 0, 'bestDay': None, 'dates': 0,
        },
    }
    start_day(s, {})
    return s


def new_person():
    return {'met': False, 'pts': 0, 'rank': 0, 'last': -1, 'signaled': False, 'gateSignaled': 0, 'stalled': False, 'choices': [], 'momentsDone': []}


def new_romance():
    return {'partner': None, 'since': -1, 'closeness': 0, 'lastSeen': -1, 'caught': 0, 'dates': 0, 'milestones': [], 'planned': None,
            'exes': [], 'history': [], 'flirt': {}, 'decayNoted': False}


def upgrade(s):
    """Older saves: fill in anything added since they were made. Returns the same object."""
    if not s:
        return s
    s.setdefault('player', {'gender': None})
    s.setdefault('romance', new_romance())
    s.setdefault('queue', [])
    for p in D.people:
        s['people'].setdefault(p['id'], new_person())
    # People taken out of the game (June, December 2026).
    gone = [pid for pid in s['people'] if pid not in PEOPLE]
    for pid in gone:
        del s['people'][pid]
    if gone:
        s['queue'] = [q for q in s['queue'] if q.get('pid') not in gone]
        s['texts'] = [t for t in s['texts'] if t.get('from') not in gone]
        if s.get('pending') and s['pending'].get('pid') in gone:
            s['pending'] = None
    s['log'].setdefault('dates', 0)
    s['v'] = 3
    return s


def set_gender(s, g):
    if g in GENDERS:
        s['player']['gender'] = g


# ── Money ──────────────────────────────────────────────

def earn(s, amt, label):
    amt = int(round(amt))
    s['cash'] += amt
    s['log']['earned'] += amt
    s['ledger'].insert(0, {'day': s['day'], 'amount': amt, 'label': label})
    del s['ledger'][120:]
    return amt


def spend(s, amt, label, cat=None):
    amt = int(round(amt))
    if not amt:
        return 0
    s['cash'] -= amt
    s['log']['spent'] += amt
    cat = cat or 'other'
    s['log']['spentBy'][cat] = s['log']['spentBy'].get(cat, 0) + amt
    s['ledger'].insert(0, {'day': s['day'], 'amount': -amt, 'label': label, 'cat': cat})
    del s['ledger'][120:]
    return amt


# ── Texts ──────────────────────────────────────────────

def contact_name(cid):
    if cid in PEOPLE:
        return PEOPLE[cid]['short']
    c = D.texts['contacts'].get(cid)
    return c['name'] if c else cid


def add_text(s, frm, body, action=None, me=False):
    """A text in the thread with `frm`. `me` marks one the player sent."""
    s['textSeq'] += 1
    s['texts'].append({'id': s['textSeq'], 'from': frm, 'body': fill(body, {'name': s['name']}), 'day': s['day'], 'slot': s['slot'],
                       'read': me, 'action': action, 'me': me})
    if len(s['texts']) > 300:
        s['texts'].pop(0)


# ── Stats ──────────────────────────────────────────────

def stat_rank(s, sid):
    p = s['stats'][sid]
    return sum(1 for t in cfg['statThresholds'] if p >= t)


def stat_info(s, sid):
    rank = stat_rank(s, sid)
    pts = s['stats'][sid]
    th = cfg['statThresholds']
    nxt = th[rank] if rank < len(th) else None
    prev = th[rank - 1] if rank >= 1 else 0
    return {'id': sid, 'name': STAT[sid]['name'], 'rank': rank, 'title': STAT[sid]['ranks'][rank - 1] if rank >= 1 else '', 'pts': pts,
            'next': nxt, 'progress': 1 if nxt is None else (pts - prev) / float(nxt - prev)}


def add_stat(s, sid, pts, res=None):
    before = stat_rank(s, sid)
    s['stats'][sid] += pts
    after = stat_rank(s, sid)
    g = {'stat': sid, 'name': STAT[sid]['name'], 'pts': pts}
    if after > before:
        g['rankUp'] = after
        g['title'] = STAT[sid]['ranks'][after - 1]
        s['log']['statRanks'].append({'day': s['day'], 'stat': sid, 'rank': after})
    if res is not None:
        res['gains'].append(g)
    return g


def req_met(s, req):
    return all(stat_rank(s, k) >= v for k, v in (req or {}).items())


def req_text(req):
    return ', '.join('%s %d' % (STAT[k]['name'], v) for k, v in (req or {}).items())


def compute_gains(s, gains, ctx):
    day = DAYS[s['day']]
    rules = [r for r in bonus_rules_for(day)
             if (not r.get('slots') or ctx['slot'] in r['slots']) and (not r.get('tags') or any(t in r['tags'] for t in (ctx.get('tags') or [])))]
    out = {}
    for st, v in (gains or {}).items():
        for r in rules:
            if not r.get('stats') or st in r['stats']:
                v *= r['mult']
        out[st] = int(round(v))
    return out


def apply_gains(s, gains, ctx, res):
    for st, v in compute_gains(s, gains, ctx).items():
        if v:
            add_stat(s, st, v, res)


# ── People ─────────────────────────────────────────────

def thr(r):
    t = cfg['affectionThresholds']
    return t[r] if 0 <= r < len(t) else None


def gate_for(df, rank):
    need = (df.get('gates') or {}).get(str(rank)) or (df.get('gates') or {}).get(rank)
    return {'stat': df['gateStat'], 'rank': need} if need else None


def can_rank_up(s, pid):
    p, df = s['people'][pid], PEOPLE[pid]
    if not p['met'] or p['rank'] >= 10:
        return False
    if p['pts'] < thr(p['rank'] + 1):
        return False
    g = gate_for(df, p['rank'] + 1)
    return not g or stat_rank(s, g['stat']) >= g['rank']


def can_rank_up_if(s, pid):
    p, df = s['people'][pid], PEOPLE[pid]
    if p['rank'] >= 10:
        return False
    g = gate_for(df, p['rank'] + 1)
    return not g or stat_rank(s, g['stat']) >= g['rank']


def signal_check(s, pid):
    p, df = s['people'][pid], PEOPLE[pid]
    if not p['met'] or p['rank'] >= 10 or p['pts'] < thr(p['rank'] + 1):
        return
    g = gate_for(df, p['rank'] + 1)
    if g and stat_rank(s, g['stat']) < g['rank']:
        if p['gateSignaled'] != p['rank'] + 1:
            p['gateSignaled'] = p['rank'] + 1
            add_text(s, pid, fill(df['gatedText'], {'rank': g['rank']}))
    elif not p['signaled']:
        p['signaled'] = True
        add_text(s, pid, df['readyText'])


def add_affection(s, pid, pts):
    p = s['people'][pid]
    p['pts'] = max(thr(p['rank']) or 0, p['pts'] + pts)
    signal_check(s, pid)


def _fits(f, day, slot):
    return (day['wd'] in f['days'] and slot in f['slots'] and (not f.get('seasons') or day['season'] in f['seasons'])
            and not (f.get('closed') == 'federal' and day['federal']))


def free_at(df, day, slot):
    return any(_fits(f, day, slot) for f in (df.get('free') or [])) or any(_fits(f, day, slot) for f in (df.get('spots') or []))


def spot_at(df, day, slot):
    for f in (df.get('spots') or []):
        if _fits(f, day, slot):
            return f
    return None


def is_birthday(df, day):
    return bool(df.get('birthday')) and df['birthday'][5:] == day['iso'][5:]


def spend_time(s, pid, pts, res, why):
    """Spend a slot with someone: affection, then a rank-up scene if they're ready, otherwise a short hangout."""
    p, df, day = s['people'][pid], PEOPLE[pid], DAYS[s['day']]
    total = pts
    notes = []
    if is_birthday(df, day):
        total += cfg['birthdayBonus']
        notes.append("It's %s's birthday!" % df['short'])
    gift_day = is_birthday(df, day) or has_event(day, 'Christmas Eve') or has_event(day, 'Christmas Day') or has_event(day, "Valentine's Day")
    if gift_day and s['inventory']['gifts'] > 0:
        s['inventory']['gifts'] -= 1
        s['log']['gifts'] += 1
        total += cfg['giftPoints']
        notes.append(fill(D.texts['giftGiven'], {'person': df['short']}))
    if day['events']:
        total += cfg['holidayTogetherBonus']
    p['last'] = s['day']
    p['stalled'] = False
    if s['romance']['partner'] == pid:
        see_partner(s, rc['hangoutCloseness'])
        res['notes'].append('%s is glad you came. (Closeness %d)' % (df['short'], s['romance']['closeness']))
    before = p['pts']
    p['pts'] = max(thr(p['rank']) or 0, p['pts'] + total)
    res['people'].append({'pid': pid, 'name': df['short'], 'mood': why, 'delta': p['pts'] - before})
    for n in notes:
        res['lines'].append(n)
    if can_rank_up(s, pid):
        s['pending'] = {'type': 'rank', 'pid': pid, 'rank': p['rank'] + 1}
        res['scene'] = {'type': 'rank', 'pid': pid, 'rank': p['rank'] + 1}
    else:
        signal_check(s, pid)
        pool = [i for i, h in enumerate(df['hangouts']) if h['min'] <= p['rank']]
        if pool and why == 'hangout':
            res['labels'].append(hangout_label(pid, pick(pool)))


def start_intro(s, pid, res):
    s['pending'] = {'type': 'rank', 'pid': pid, 'rank': 1}
    res['scene'] = {'type': 'rank', 'pid': pid, 'rank': 1}


# ── Label names (the dialogue in game/story/*.rpy) ─────

def rank_label(pid, rank, romantic=False):
    return '%s_rank%d%s' % (pid, rank, '_romance' if romantic else '')


def hangout_label(pid, i):
    return '%s_hangout%d' % (pid, i + 1)


def moment_label(pid, mid):
    return '%s_moment_%s' % (pid, mid)


def romance_label(pid, what):
    """what: confess_warm, confess_phone, jealous, breakup, dumped, first, kiss, night, secret, date_love, date_hate."""
    return '%s_%s' % (pid, what)


def date_label(spot):
    return 'date_%s' % spot


def person_date_label(pid, spot=None, generic=None):
    return '%s_date_%s' % (pid, spot) if spot else '%s_date_generic%d' % (pid, generic + 1)


# ── Romance ────────────────────────────────────────────

def R(s):
    return s['romance']


def interested(s, pid):
    """Is this person open to dating the player at all?"""
    df = PEOPLE[pid]
    return bool(df.get('romanceable') and df.get('romance') and s['player']['gender'] in (df.get('interestedIn') or []))


def can_confess(s, pid, rank=None):
    """Can the player start dating them right now?"""
    return (interested(s, pid) and not R(s)['partner'] and pid not in R(s)['exes'] and s['people'][pid]['met']
            and (rank or s['people'][pid]['rank']) >= 9)


def see_partner(s, amt):
    r = R(s)
    r['lastSeen'] = s['day']
    r['decayNoted'] = False
    r['closeness'] = clamp(r['closeness'] + amt)


def start_dating(s, pid, how):
    r = R(s)
    r.update({'partner': pid, 'since': s['day'], 'lastSeen': s['day'], 'caught': 0, 'dates': 0, 'milestones': [], 'planned': None, 'decayNoted': False})
    r['closeness'] = rc['startClosenessWarm'] if r['flirt'].get(pid, 0) >= rc['warmFlirts'] else rc['startCloseness']
    r['history'].append({'pid': pid, 'from': s['day'], 'to': None, 'how': how})


def end_relationship(s, who):
    """End the relationship. who: 'them' (they ended it) or 'you'."""
    r = R(s)
    pid = r['partner']
    if not pid:
        return None
    if r['history']:
        r['history'][-1]['to'] = s['day']
        r['history'][-1]['ended'] = who
    r['exes'].append(pid)
    r['partner'] = None
    r['planned'] = None
    p = s['people'][pid]
    p['pts'] = max(thr(p['rank']) or 0, p['pts'] - rc['breakupAffection'])
    return pid


def queue_scene(s, sc):
    s['queue'].append(sc)
    del s['queue'][:-6]


def breakup_scene(s, pid, why):
    df = PEOPLE[pid]
    queue_scene(s, {'pid': pid, 'label': romance_label(pid, 'dumped' if why == 'you' else 'breakup'),
                    'banner': {'k': "IT'S OVER" if why == 'you' else 'HEARTBREAK', 'n': df['short'],
                               'tt': 'You ended it.' if why == 'you' else '%s ended it.' % df['short']}})


def risk_caught(s, other_pid, chance, res=None):
    """The player was flirting with or dating someone else. Maybe the partner finds out."""
    r = R(s)
    if not r['partner'] or r['partner'] == other_pid or rand() >= chance:
        return False
    pid = r['partner']
    df = PEOPLE[pid]
    r['caught'] += 1
    r['closeness'] = clamp(r['closeness'] - rc['caughtCloseness'])
    other = PEOPLE[other_pid]['short']
    queue_scene(s, {'pid': pid, 'label': romance_label(pid, 'jealous'), 'other': other,
                    'banner': {'k': 'CAUGHT', 'n': df['short'], 'tt': '%s found out about %s.' % (df['short'], other)}})
    if res is not None:
        res['notes'].append('\U0001f494 %s found out about you and %s.' % (df['short'], other))
    if r['caught'] >= rc['caughtToBreakup'] or r['closeness'] < rc['breakupBelow']:
        end_relationship(s, 'them')
        breakup_scene(s, pid, 'them')
        add_text(s, pid, df['romance'].get('breakupText') or "I need some space. Please don't text me for a while.")
    return True


def is_romantic_rank10(s, pid, rank):
    df = PEOPLE[pid]
    return rank == 10 and R(s)['partner'] == pid and bool(df.get('romance') and df['romance'].get('scene10'))


def scene_for(s, pid, rank):
    """A rank scene as it plays for this player: the romance variant at Rank 10 if you're dating them.
    The options' text lives in the label; here each option has its score and whether it's a flirt.
    Option ids are their position in the data list, or 'confess' for the Rank 9 confession."""
    df = PEOPLE[pid]
    romantic = is_romantic_rank10(s, pid, rank)
    sc = df['romance']['scene10'] if romantic else df['scenes'][str(rank)]
    return sc, romantic


def option_visible(s, pid, rank, opt_id):
    """Should this option show in the scene's menu? Flirts only for people who could be into you; the confession only when it can happen."""
    if opt_id == 'confess':
        return rank == 9 and can_confess(s, pid, 9)
    sc, _ = scene_for(s, pid, rank)
    o = sc['choice']['options'][opt_id]
    return not o.get('flirt') or interested(s, pid)


def pending_scene(s):
    """The scene waiting to play: a rank-up or a date. Same shape either way."""
    pend = s['pending']
    if not pend:
        return None
    df = PEOPLE[pend['pid']]
    if pend['type'] == 'date':
        sp = DATES[pend['spot']]
        return {'pid': pend['pid'], 'kind': 'date', 'loc': sp['loc'], 'title': sp['name'], 'label': date_label(sp['id']),
                'person_labels': list(pend.get('labels') or []),
                'banner': {'k': 'A SECRET DATE' if pend.get('cheat') else (sp['on'].upper() if sp.get('on') else 'DATE'), 'n': sp['name'],
                           'tt': 'with %s' % df['short']}}
    sc, romantic = scene_for(s, pend['pid'], pend['rank'])
    if pend['rank'] == 1:
        banner = {'k': 'NEW FACE', 'n': df['name'], 'tt': df['title']}
    else:
        banner = {'k': '%s · RANK %d%s' % (df['short'].upper(), pend['rank'], ' · ♥' if romantic else ''), 'n': sc['title'], 'tt': df['title']}
    return {'pid': pend['pid'], 'kind': 'rank', 'rank': pend['rank'], 'loc': sc.get('loc'), 'title': sc['title'], 'banner': banner,
            'label': rank_label(pend['pid'], pend['rank'], romantic)}


def scene_options(s):
    """The options the pending scene's menu shows, as {id, score, flirt, confess}. For the simulator and tests."""
    pend = s['pending']
    if not pend:
        return []
    if pend['type'] == 'date':
        return [{'id': i, 'score': o['score'], 'flirt': bool(o.get('flirt')), 'confess': False} for i, o in enumerate(DATES[pend['spot']]['choice']['options'])]
    sc, _ = scene_for(s, pend['pid'], pend['rank'])
    if not sc.get('choice'):
        return []
    out = [{'id': i, 'score': o['score'], 'flirt': bool(o.get('flirt')), 'confess': False}
           for i, o in enumerate(sc['choice']['options']) if option_visible(s, pend['pid'], pend['rank'], i)]
    if option_visible(s, pend['pid'], pend['rank'], 'confess'):
        out.append({'id': 'confess', 'score': 'great', 'flirt': True, 'confess': True})
    return out


def _date_person_labels(s, pid, spot_id, cheat):
    ro = PEOPLE[pid]['romance']
    out = []
    if cheat and ro.get('secretDate'):
        out.append(romance_label(pid, 'secret'))
    if spot_id in (ro.get('dateLines') or {}):
        out.append(person_date_label(pid, spot_id))
    elif ro.get('dateGeneric'):
        out.append(person_date_label(pid, generic=int(rand() * ro['dateGeneric'])))
    return out


def resolve_scene(s, opt_id=0):
    """Called from a scene's menu once an option is picked (or with None for a scene with no choice).
    Returns what happened, including `extra`: labels to play after the option's reply."""
    pend = s['pending']
    if not pend:
        return None
    if pend['type'] == 'date':
        return resolve_date(s, opt_id)
    sc, romantic = scene_for(s, pend['pid'], pend['rank'])
    s['pending'] = None
    pid = pend['pid']
    df, p = PEOPLE[pid], s['people'][pid]
    if opt_id == 'confess':
        opt = {'score': 'great', 'flirt': True, 'confess': True}
    elif sc.get('choice') and opt_id is not None:
        opt = sc['choice']['options'][opt_id]
    else:
        opt = None
    delta = cfg['choicePoints'][opt['score']] if opt else 0
    if pend['rank'] == 1:
        p['met'] = True
        p['last'] = s['day']
    p['rank'] = pend['rank']
    p['pts'] = max(thr(p['rank']), p['pts'] + delta)
    p['signaled'] = False
    p['choices'].append({'rank': pend['rank'], 'score': opt['score'] if opt else None, 'day': s['day'], 'flirt': bool(opt and opt.get('flirt'))})
    s['log']['rankUps'].append({'day': s['day'], 'pid': pid, 'rank': p['rank']})
    extra = []
    romance = None
    if opt and opt.get('flirt'):
        R(s)['flirt'][pid] = R(s)['flirt'].get(pid, 0) + 1
        if not opt.get('confess'):
            risk_caught(s, pid, rc['flirtCaughtChance'])
    if opt and opt.get('confess'):
        start_dating(s, pid, 'rank9')
        if R(s)['closeness'] >= rc['startClosenessWarm'] and df['romance']['confess'].get('warm'):
            extra.append(romance_label(pid, 'confess_warm'))
        romance = 'dating'
    if R(s)['partner'] == pid:
        see_partner(s, rc['hangoutCloseness'])
    signal_check(s, pid)
    return {'score': opt['score'] if opt else None, 'rank': p['rank'], 'name': df['short'], 'pid': pid, 'romance': romance, 'kind': 'rank', 'extra': extra}


def resolve_date(s, opt_id):
    pend, r = s['pending'], R(s)
    s['pending'] = None
    pid = pend['pid']
    df, sp = PEOPLE[pid], DATES[pend['spot']]
    ro = df['romance']
    opt = sp['choice']['options'][opt_id or 0]
    extra = []
    pref = 'loves' if sp['id'] in (ro.get('dateLoves') or []) else 'hates' if sp['id'] in (ro.get('dateHates') or []) else 'neutral'
    gain = rc['dateCloseness'][opt['score']] + rc['datePref'].get(pref, 0)
    if pref == 'loves' and ro.get('dateLoveLine'):
        extra.append(romance_label(pid, 'date_love'))
    if pref == 'hates' and ro.get('dateHateLine'):
        extra.append(romance_label(pid, 'date_hate'))
    before = s['people'][pid]['pts']
    add_affection(s, pid, rc['dateAffection'] + (2 if opt['score'] == 'great' else 0))
    affection = s['people'][pid]['pts'] - before
    milestone = None
    if pend.get('cheat'):
        r['flirt'][pid] = r['flirt'].get(pid, 0) + 1
        risk_caught(s, pid, rc['secretDateCaughtChance'] + (rc['publicBonus'] if sp.get('public') else 0))
    elif r['partner'] == pid:
        r['dates'] += 1
        see_partner(s, gain)
        ms = rc['milestones']
        has = r['milestones'].__contains__
        if not has('first'):
            milestone = 'first'
        elif not has('kiss') and r['dates'] >= ms['kiss']['dates'] and r['closeness'] >= ms['kiss']['closeness']:
            milestone = 'kiss'
        elif has('kiss') and not has('night') and r['dates'] >= ms['night']['dates'] and r['closeness'] >= ms['night']['closeness']:
            milestone = 'night'
        if milestone:
            r['milestones'].append(milestone)
            if ro.get(milestone):
                extra.append(romance_label(pid, milestone))
    s['log']['dates'] = s['log'].get('dates', 0) + 1
    cheat = bool(pend.get('cheat'))
    return {'score': opt['score'], 'name': df['short'], 'pid': pid, 'kind': 'date', 'closeness': None if cheat else r['closeness'],
            'gain': 0 if cheat else gain, 'pref': pref, 'milestone': milestone, 'affection': affection, 'rank': s['people'][pid]['rank'], 'extra': extra}


def confess(s, pid):
    """Phone: tell someone at Rank 9+ how you feel (when it didn't happen in their Rank 9 scene)."""
    if not can_confess(s, pid):
        return None
    df = PEOPLE[pid]
    ro = df['romance']
    R(s)['flirt'][pid] = R(s)['flirt'].get(pid, 0) + 1
    start_dating(s, pid, 'phone')
    labels = [romance_label(pid, 'confess_phone')]
    if R(s)['closeness'] >= rc['startClosenessWarm'] and ro['confess'].get('warm'):
        labels.append(romance_label(pid, 'confess_warm'))
    return {'pid': pid, 'banner': {'k': 'CONFESSION', 'n': df['short'], 'tt': df['title']}, 'labels': labels}


def break_up(s):
    pid = R(s)['partner']
    if not pid:
        return None
    end_relationship(s, 'you')
    df = PEOPLE[pid]
    return {'pid': pid, 'banner': {'k': "IT'S OVER", 'n': df['short'], 'tt': 'You ended it.'}, 'labels': [romance_label(pid, 'dumped')]}


def date_available(df, sp, day, slot):
    if slot not in sp['slots'] or sp.get('on'):
        return False
    if sp.get('days') and day['wd'] not in sp['days']:
        return False
    if sp.get('seasons') and day['season'] not in sp['seasons']:
        return False
    if sp.get('closed') == 'federal' and day['federal']:
        return False
    return not any(day['wd'] in b['days'] and slot in b['slots'] for b in (df['romance'].get('busy') or []))


def date_options(s, pid):
    """Date spots and times the player could ask this person out for, over the next week."""
    df = PEOPLE[pid]
    if not df.get('romance'):
        return []
    out = []
    for d in range(s['day'], min(s['day'] + 7, len(DAYS) - 1) + 1):
        day = DAYS[d]
        for si, slot in enumerate(SLOTS):
            if d == s['day'] and si < s['slot']:
                continue
            if shifts_at(s, d, slot):
                continue  # you're working then
            for sp in D.dates:
                if not date_available(df, sp, day, slot):
                    continue
                cost = sp.get('cost') or 0
                out.append({'spot': sp['id'], 'name': sp['name'], 'loc': sp['loc'], 'cost': cost, 'day': d, 'slot': slot,
                            'label': '%s · %s · %s%s' % (day_label(d), SLOT_NAME[slot], sp['name'], ' (%s)' % money(cost) if cost else ''),
                            'loved': s['people'][pid]['rank'] >= 5 and sp['id'] in (df['romance'].get('dateLoves') or [])})
    return out


def plan_date(s, pid, spot_id, d, slot):
    df, sp, r = PEOPLE.get(pid), DATES.get(spot_id), R(s)
    if not df or not sp:
        return 'No such date.'
    if r['planned']:
        return 'You already have a date planned: %s.' % day_label(r['planned']['day'])
    cheat = r['partner'] != pid
    if cheat and not (interested(s, pid) and s['people'][pid]['rank'] >= rc['secretDateRank'] and pid not in r['exes']):
        return "%s isn't interested in that." % df['short']
    if not date_available(df, sp, DAYS[d], slot) or d < s['day'] or (d == s['day'] and SLOTS.index(slot) < s['slot']):
        return "%s can't make that time." % df['short']
    if shifts_at(s, d, slot):
        return "You're working then."
    r['planned'] = {'pid': pid, 'spot': spot_id, 'day': d, 'slot': slot, 'cheat': cheat}
    add_text(s, pid, fill(pick(df['romance'].get('yesTexts') or ["Yes. {spot}, {when}. It's a date."]),
                          {'spot': sp['name'], 'when': '%s %s' % (DAYS[d]['weekday'], SLOT_NAME[slot].lower())}))
    return None


def cancel_date(s):
    r = R(s)
    if not r['planned']:
        return
    pid = r['planned']['pid']
    if r['partner'] == pid:
        r['closeness'] = clamp(r['closeness'] - rc['cancelCloseness'])
    r['planned'] = None
    add_text(s, pid, PEOPLE[pid]['romance'].get('cancelText') or 'Oh. Okay. Another time.')


def romance_summary(s):
    r = R(s)
    people = []
    for df in D.people:
        if not df.get('romanceable'):
            continue
        p = s['people'][df['id']]
        people.append({
            'id': df['id'], 'short': df['short'], 'met': p['met'], 'rank': p['rank'], 'interested': interested(s, df['id']),
            'partner': r['partner'] == df['id'], 'ex': df['id'] in r['exes'], 'canConfess': can_confess(s, df['id']),
            'canSecretDate': bool(r['partner']) and r['partner'] != df['id'] and interested(s, df['id']) and p['rank'] >= rc['secretDateRank'] and df['id'] not in r['exes'],
            'flirts': r['flirt'].get(df['id'], 0),
        })
    return {'partner': r['partner'], 'closeness': r['closeness'], 'since': r['since'], 'dates': r['dates'], 'caught': r['caught'],
            'milestones': r['milestones'], 'planned': r['planned'], 'exes': r['exes'], 'people': people,
            'daysApart': s['day'] - r['lastSeen'] if r['partner'] else 0}


def romance_day(s):
    """Morning check on the relationship: time apart cools things down, and too cold means it ends."""
    r = R(s)
    if not r['partner']:
        return
    pid = r['partner']
    df, day = PEOPLE[pid], DAYS[s['day']]
    ro = df['romance']
    if is_birthday(df, day):
        add_text(s, pid, ro.get('birthdayText') or df['birthdayText'])
    apart = s['day'] - r['lastSeen']
    if apart > rc['decayAfterDays']:
        r['closeness'] = clamp(r['closeness'] - rc['decayPerDay'])
        if not r['decayNoted']:
            r['decayNoted'] = True
            add_text(s, pid, ro.get('missText') or 'I miss you. Are we okay?')
    elif rand() < rc['sweetTextChance'] and ro.get('sweetTexts'):
        add_text(s, pid, pick(ro['sweetTexts']))
    if r['closeness'] < rc['breakupBelow']:
        end_relationship(s, 'them')
        breakup_scene(s, pid, 'them')
        add_text(s, pid, ro.get('breakupText') or "I think we both know. I'm sorry.")


def stand_up_check(s, notes):
    """End of day: a planned date that didn't happen means you stood them up."""
    r = R(s)
    if not r['planned'] or r['planned']['day'] != s['day']:
        return
    pid = r['planned']['pid']
    df = PEOPLE[pid]
    if r['partner'] == pid:
        r['closeness'] = clamp(r['closeness'] - rc['standUpCloseness'])
    add_affection(s, pid, -rc['standUpAffection'])
    r['planned'] = None
    add_text(s, pid, df['romance'].get('stoodUpText') or "I waited an hour. Don't.")
    notes.append('You stood %s up.' % df['short'])


def date_fx(df, sp, cheat):
    fx = []
    if sp.get('cost'):
        fx.append({'t': '−' + money(sp['cost']), 'c': 'cost'})
    fx.append({'t': '%s ♥♥' % df['short'].upper(), 'c': 'love'})
    if cheat:
        fx.append({'t': 'RISKY', 'c': 'cost'})
    return fx


def date_opts_now(s, day, slot):
    """Date options for the current slot: the one you planned, plus holiday dates with your partner."""
    r, out = R(s), []
    pl = r['planned']
    if pl and pl['day'] == s['day'] and pl['slot'] == slot:
        sp, df = DATES[pl['spot']], PEOPLE[pl['pid']]
        out.append({'key': 'date:%s:%s' % (df['id'], sp['id']), 'kind': 'date', 'pid': df['id'], 'loc': sp['loc'], 'label': 'Date: %s' % sp['name'],
                    'place': LOCS[sp['loc']]['name'] if sp['loc'] in LOCS else sp['name'],
                    'desc': ("With %s. You're seeing %s." % (df['short'], PEOPLE[r['partner']]['short'])) if pl['cheat'] else 'With %s.' % df['short'],
                    'cost': sp.get('cost') or 0, 'fx': date_fx(df, sp, pl['cheat'])})
    if r['partner']:
        df = PEOPLE[r['partner']]
        for sp in D.dates:
            if sp.get('on') and has_event(day, sp['on']) and slot in sp['slots'] and not any(o['key'].endswith(':' + sp['id']) for o in out):
                out.append({'key': 'date:%s:%s' % (df['id'], sp['id']), 'kind': 'date', 'pid': df['id'], 'loc': sp['loc'], 'label': '%s with %s' % (sp['name'], df['short']),
                            'place': LOCS[sp['loc']]['name'] if sp['loc'] in LOCS else sp['name'], 'desc': sp.get('blurb') or '%s with %s.' % (sp['on'], df['short']),
                            'cost': sp.get('cost') or 0, 'fx': date_fx(df, sp, False)})
    for o in out:
        o['locked'] = bool(o['cost']) and o['cost'] > s['cash']
        o['reason'] = 'Not enough cash' if o['locked'] else None
    return out


def do_date(s, pid, spot_id, res):
    sp, r = DATES[spot_id], R(s)
    pl = r['planned']
    mine = bool(pl and pl['pid'] == pid and pl['spot'] == spot_id)
    cheat = bool(mine and pl['cheat'])
    if mine:
        r['planned'] = None
    if sp.get('cost'):
        spend(s, sp['cost'], sp['name'], 'dates')
        res['money'].append({'label': 'Spent', 'amount': -sp['cost']})
    if sp.get('gains'):
        apply_gains(s, sp['gains'], {'slot': SLOTS[s['slot']], 'tags': sp.get('tags') or []}, res)
    p = s['people'][pid]
    p['last'] = s['day']
    p['stalled'] = False
    s['log']['kinds']['social'] += 1
    s['pending'] = {'type': 'date', 'pid': pid, 'spot': spot_id, 'cheat': cheat, 'labels': _date_person_labels(s, pid, spot_id, cheat)}
    res['scene'] = {'type': 'date', 'pid': pid}
    res['people'].append({'pid': pid, 'name': PEOPLE[pid]['short'], 'mood': 'date', 'delta': 0})


# ── Jobs ───────────────────────────────────────────────

def shifts_at(s, day_idx, slot):
    day = DAYS[day_idx]
    out = []
    for j in s['jobs']:
        df = JOBS[j['id']]
        if day_idx <= j['hired'] or day_idx in j['daysOff']:
            continue
        regular = next((sh for sh in df['shifts'] if sh['slot'] == slot and day['wd'] in sh['days']), None)
        crunch = next((c for c in (df.get('crunch') or []) if c['date'] == day['iso'] and slot in c['slots']), None)
        extra = next((e for e in j['extra'] if e['day'] == day_idx and e['slot'] == slot), None)
        if day['federal'] and df.get('holidays') != 'open' and not crunch:
            continue
        if regular or crunch or extra:
            out.append({'job': j, 'def': df, 'heavy': bool((regular and regular.get('heavy')) or (extra and extra.get('heavy')) or slot == 'late'),
                        'extra': not regular and not crunch, 'crunch': bool(crunch)})
    return out


def shift_pay(s, j, df):
    day = DAYS[s['day']]
    pay = df['pay'] + (j.get('raise') or 0)
    tips = 0
    if df.get('tips'):
        t = df['tips']
        tips = t['base'] + t['perRank'] * max(0, stat_rank(s, t['stat']) - 1)
    tips = int(round(tips * (0.8 + rand() * 0.4)))
    mult = cfg['holidayPay'] if day['federal'] else 1
    return {'pay': int(round(pay * mult)), 'tips': tips, 'holiday': mult > 1}


def strike(s, j, res, why):
    df = JOBS[j['id']]
    j['strikes'] += 1
    j['lastStrike'] = s['day']
    res['notes'].append('%s at %s: strike %d of %d.' % (why, df['employer'], j['strikes'], cfg['strikesToFire']))
    if j['strikes'] >= cfg['strikesToFire']:
        s['jobs'] = [x for x in s['jobs'] if x is not j]
        s['log']['firedFrom'].append(df['id'])
        add_text(s, 'jobs', fill(D.texts['fired']['body'], {'boss': df['boss']}))
        res['notes'].append('You were fired from %s.' % df['employer'])
    else:
        add_text(s, 'jobs', fill(D.texts['strike']['body'], {'boss': df['boss'], 'strikes': j['strikes'], 'max': cfg['strikesToFire']}))


def do_shift(s, sh, res):
    j, df = sh['job'], sh['def']
    p = shift_pay(s, j, df)
    earn(s, p['pay'] + p['tips'], '%s shift' % df['employer'])
    res['money'].append({'label': 'Holiday pay' if p['holiday'] else 'Pay', 'amount': p['pay']})
    if p['tips']:
        res['money'].append({'label': 'Tips', 'amount': p['tips']})
    apply_gains(s, df['gains'], {'slot': SLOTS[s['slot']], 'tags': []}, res)
    j['shifts'] += 1
    s['log']['shifts'] += 1
    s['log']['kinds']['work'] += 1
    if sh['heavy']:
        s['overslept'] = True
    res['lines'].append(pick(D.texts['shiftLines']))
    cw = df.get('coworker')
    if cw:
        cp = s['people'][cw]
        if not cp['met']:
            if not s['pending']:
                start_intro(s, cw, res)
        else:
            add_affection(s, cw, cfg['coworkerShiftPoints'])
            res['people'].append({'pid': cw, 'name': PEOPLE[cw]['short'], 'mood': 'coworker', 'delta': cfg['coworkerShiftPoints']})
    pr = df.get('promotion')
    if pr and not j['promoted'] and j['shifts'] >= pr['shifts'] and stat_rank(s, pr['stat']) >= pr['rank']:
        j['promoted'] = True
        j['raise'] = (j.get('raise') or 0) + pr['raise']
        j['title'] = pr['title']
        add_text(s, 'jobs', fill(D.texts['promoted']['body'], {'boss': df['boss'], 'title': pr['title'], 'raise': money(pr['raise'])}))
        res['notes'].append('Promoted to %s! +%s a shift.' % (pr['title'], money(pr['raise'])))


def apply_job(s, job_id):
    df = JOBS[job_id]
    if any(j['id'] == job_id for j in s['jobs']):
        return 'You already work there.'
    if job_id in s['applications']:
        return 'Already applied.'
    if len(s['jobs']) >= cfg['maxJobs']:
        return 'You can hold at most %d jobs.' % cfg['maxJobs']
    if not req_met(s, df.get('req')):
        return 'Needs %s.' % req_text(df.get('req'))
    s['applications'].append(job_id)
    add_text(s, 'jobs', fill(D.texts['interviewReady'], {'employer': df['employer']}))
    return None


def quit_job(s, job_id):
    s['jobs'] = [j for j in s['jobs'] if j['id'] != job_id]


def hire(s, job_id):
    df = JOBS[job_id]
    s['applications'] = [a for a in s['applications'] if a != job_id]
    s['jobs'].append({'id': job_id, 'hired': s['day'], 'strikes': 0, 'lastStrike': -1, 'shifts': 0, 'daysOff': [], 'extra': [], 'raise': 0,
                      'promoted': False, 'title': df['title']})
    if job_id not in s['log']['jobsHeld']:
        s['log']['jobsHeld'].append(job_id)
    add_text(s, 'jobs', fill(D.texts['hired']['body'], {'job': df['title'], 'employer': df['employer']}))


def request_day_off(s, job_id, day_idx):
    j = next((x for x in s['jobs'] if x['id'] == job_id), None)
    if not j:
        return 'No such job.'
    if day_idx < s['day'] + cfg['daysOffNotice']:
        return 'Ask at least %d days ahead.' % cfg['daysOffNotice']
    if not any(any(x['job'] is j for x in shifts_at(s, day_idx, sl)) for sl in SLOTS):
        return 'No shift that day.'
    m = DAYS[day_idx]['month']
    if len([d for d in j['daysOff'] if DAYS[d]['month'] == m]) >= cfg['daysOffPerMonth']:
        return 'Only %d days off a month.' % cfg['daysOffPerMonth']
    j['daysOff'].append(day_idx)
    add_text(s, 'jobs', fill(D.texts['dayOffOk']['body'], {'boss': JOBS[job_id]['boss'], 'date': day_label(day_idx)}))
    return None


def answer_offer(s, offer_id, accept):
    o = next((x for x in s['offers'] if x['id'] == offer_id), None)
    for t in s['texts']:
        if t['action'] and t['action'].get('offer') == offer_id:
            t['action']['done'] = 'accepted' if accept else 'declined'
    if not o:
        return 'That offer has expired.'
    s['offers'] = [x for x in s['offers'] if x is not o]
    j = next((x for x in s['jobs'] if x['id'] == o['job']), None)
    if accept and j:
        j['extra'].append({'day': o['day'], 'slot': o['slot'], 'heavy': o['heavy']})
    who = o.get('who') or (JOBS[o['job']]['boss'] if o['job'] in JOBS else '')
    add_text(s, 'jobs', D.texts['offerYesMe' if accept else 'offerNoMe']['body'], me=True)
    add_text(s, 'jobs', fill(D.texts['offerYes' if accept else 'offerNo']['body'], {'who': who}))
    return None


# ── What can happen in this slot ───────────────────────

def activity_status(s, act, day, slot, ignore_cash=False):
    if slot not in act['slots']:
        return None
    if act.get('days') and day['wd'] not in act['days']:
        return None
    if act.get('seasons') and day['season'] not in act['seasons']:
        return None
    if 'outdoor' in (act.get('tags') or []) and day['weather'] in ('rain', 'snow'):
        return {'locked': True, 'reason': 'Rained out' if day['weather'] == 'rain' else 'Snowed out'}
    if act.get('closed') == 'federal' and day['federal']:
        return {'locked': True, 'reason': 'Closed for the holiday'}
    if act.get('req') and not req_met(s, act['req']):
        return {'locked': True, 'reason': 'Needs %s' % req_text(act['req'])}
    if not ignore_cash and act.get('cost') and act['cost'] > s['cash']:
        return {'locked': True, 'reason': 'Not enough cash'}
    return {'locked': False}


def fx_for(s, gains, ctx):
    g = compute_gains(s, gains, ctx)
    return [{'t': '%s +%d%s' % (STAT[k]['name'].upper(), v, ' ★' if v > (gains or {}).get(k, 0) else ''), 'c': 'stat'} for k, v in g.items() if v]


def companions_for(s, day, slot):
    return [df['id'] for df in D.people if s['people'][df['id']]['met'] and free_at(df, day, slot)]


def earn_estimate(s, e):
    return e['base'] + e['perRank'] * max(0, stat_rank(s, e['stat']) - 1)


ORDER = {'shift': 0, 'date': 1, 'moment': 1, 'invite': 2, 'interview': 3, 'event': 4, 'meet': 5, 'hangout': 6, 'activity': 7, 'scroll': 9}
CAT_ORDER = {'stat': 0, 'money': 1, 'other': 2}


def options(s):
    if s['ended']:
        return []
    day, slot = DAYS[s['day']], SLOTS[s['slot']]
    opts = []
    shifts = shifts_at(s, s['day'], slot)
    if slot == 'morning' and s['overslept']:
        return [{'key': 'oversleep', 'kind': 'oversleep', 'label': 'Sleep through the morning', 'place': 'Apartment 4B', 'loc': 'home',
                 'desc': ("You were out late, and you have a shift this morning. You're going to miss it." if shifts else 'Last night took this morning with it.'),
                 'fx': [{'t': 'MISSES SHIFT', 'c': 'cost'}] if shifts else []}]
    for sh in shifts:
        p = sh['def']['pay'] + (sh['job'].get('raise') or 0)
        fx = [{'t': '+%s%s' % (money(round(p * (cfg['holidayPay'] if day['federal'] else 1))), ' + TIPS' if sh['def'].get('tips') else ''), 'c': 'cash'}]
        if day['federal']:
            fx.append({'t': 'HOLIDAY PAY', 'c': 'gold'})
        if sh['heavy']:
            fx.append({'t': 'LOSE NEXT MORNING', 'c': 'cost'})
        opts.append({'key': 'shift:' + sh['job']['id'], 'kind': 'shift', 'label': 'Work: %s' % sh['def']['title'], 'place': sh['def']['employer'],
                     'loc': loc_of(sh['def'], sh['def']['employer']),
                     'desc': 'Holiday rush. Mandatory.' if sh['crunch'] else 'The extra shift you agreed to cover.' if sh['extra'] else 'Your scheduled shift.', 'fx': fx})
    for df in D.people:
        p = s['people'][df['id']]
        for m in (df.get('moments') or []):
            if m['date'] == day['iso'] and m['slot'] == slot and p['met'] and p['rank'] >= m['minRank'] and m['id'] not in p['momentsDone']:
                opts.append({'key': 'moment:%s:%s' % (df['id'], m['id']), 'kind': 'moment', 'pid': df['id'], 'loc': loc_of(m), 'label': m['name'], 'place': m['place'],
                             'desc': 'One night only.', 'fx': [{'t': '%s ♥♥' % df['short'].upper(), 'c': 'love'}]})
    for inv in [i for i in s['invites'] if i['day'] == s['day'] and i['slot'] == slot]:
        act, df = ACTS[inv['act']], PEOPLE[inv['pid']]
        st = activity_status(s, act, day, slot)
        if not st:
            continue
        fx = [{'t': '%s ♥' % df['short'].upper(), 'c': 'love'}]
        if act.get('cost'):
            fx.insert(0, {'t': '−' + money(act['cost']), 'c': 'cost'})
        opts.append({'key': 'invite:' + inv['pid'], 'kind': 'invite', 'pid': df['id'], 'loc': loc_of(act), 'label': '%s with %s' % (act['name'], df['short']),
                     'place': act['place'], 'desc': '%s invited you.' % df['short'], 'fx': fx + fx_for(s, act['gains'], {'slot': slot, 'tags': act.get('tags')}),
                     'locked': st['locked'], 'reason': st.get('reason')})
    if slot in ('morning', 'afternoon') and not day['weekend'] and not day['federal']:
        for jid in s['applications']:
            df = JOBS[jid]
            ok = stat_rank(s, 'courage') >= df['interviewCourage']
            opts.append({'key': 'interview:' + jid, 'kind': 'interview', 'loc': loc_of(df, df['employer']), 'label': 'Job interview: %s' % df['title'],
                         'place': df['employer'], 'desc': 'Get hired today if it goes well.', 'fx': [{'t': 'COURAGE +1', 'c': 'stat'}, {'t': 'JOB', 'c': 'gold'}],
                         'locked': not ok, 'reason': None if ok else 'Too nervous. Needs Courage %d' % df['interviewCourage']})
    for ev in D.events:
        if not has_event(day, ev['on']) or slot not in ev['slots']:
            continue
        locked = bool(ev.get('cost')) and ev['cost'] > s['cash']
        fx = []
        if ev.get('cost'):
            fx.append({'t': '−' + money(ev['cost']), 'c': 'cost'})
        fx += fx_for(s, ev.get('gains'), {'slot': slot, 'tags': ev.get('tags')})
        if ev.get('earn'):
            fx.append({'t': '+' + money(earn_estimate(s, ev['earn'])), 'c': 'cash'})
        if ev.get('gift'):
            fx.append({'t': 'GIFT +1', 'c': 'gold'})
        if ev.get('meet') and not s['people'][ev['meet']]['met']:
            fx.append({'t': 'NEW FACE', 'c': 'gold'})
        if ev.get('group') and any(s['people'][p['id']]['met'] for p in D.people):
            fx.append({'t': 'EVERYONE ♥', 'c': 'love'})
        comps = companions_for(s, day, slot) if ev.get('invite') else []
        if comps:
            fx.append({'t': '+ FRIEND', 'c': 'love'})
        opts.append({'key': 'event:' + ev['id'], 'kind': 'event', 'loc': loc_of(ev), 'label': ev['name'], 'place': ev['place'], 'desc': ev['on'], 'fx': fx,
                     'locked': locked, 'reason': 'Not enough cash' if locked else None, 'companions': comps})
    for df in D.people:
        sp = spot_at(df, day, slot)
        if not sp:
            continue
        p = s['people'][df['id']]
        locked = bool(sp.get('cost')) and sp['cost'] > s['cash']
        fx = []
        if sp.get('cost'):
            fx.append({'t': '−' + money(sp['cost']), 'c': 'cost'})
        fx += fx_for(s, sp.get('gains'), {'slot': slot, 'tags': []})
        if not p['met']:
            fx.append({'t': 'NEW FACE', 'c': 'gold'})
            opts.append({'key': 'meet:' + df['id'], 'kind': 'meet', 'pid': df['id'], 'loc': loc_of(sp), 'label': 'Go to %s' % sp['place'], 'place': sp['place'],
                         'desc': df['meetTeaser'], 'fx': fx, 'locked': locked, 'reason': 'Not enough cash' if locked else None})
        else:
            nxt = thr(p['rank'] + 1)
            ready = can_rank_up(s, df['id']) or (nxt is not None and p['pts'] + cfg['hangoutPoints'] >= nxt and can_rank_up_if(s, df['id']))
            fx.append({'t': '%s ♥ RANK UP' % df['short'].upper() if ready else '%s ♥' % df['short'].upper(), 'c': 'love'})
            opts.append({'key': 'hangout:' + df['id'], 'kind': 'hangout', 'pid': df['id'], 'loc': loc_of(sp), 'label': 'Hang out with %s' % df['short'],
                         'place': sp['place'], 'partner': s['romance']['partner'] == df['id'], 'desc': 'Rank %d · %s' % (p['rank'], df['title']), 'fx': fx,
                         'locked': locked, 'reason': 'Not enough cash' if locked else None, 'ready': ready})
    for act in D.activities:
        st = activity_status(s, act, day, slot)
        if not st:
            continue
        fx = []
        if act.get('cost'):
            fx.append({'t': '−' + money(act['cost']), 'c': 'cost'})
        fx += fx_for(s, act['gains'], {'slot': slot, 'tags': act.get('tags')})
        if act.get('earn'):
            fx.append({'t': '+' + money(earn_estimate(s, act['earn'])), 'c': 'cash'})
        if act.get('gift'):
            fx.append({'t': 'GIFT +1', 'c': 'gold'})
        if act.get('heavy'):
            fx.append({'t': 'LOSE NEXT MORNING', 'c': 'cost'})
        comps = companions_for(s, day, slot) if act.get('invite') else []
        if comps and not st['locked']:
            fx.append({'t': '+ FRIEND', 'c': 'love'})
        opts.append({'key': 'act:' + act['id'], 'kind': 'scroll' if act.get('scroll') else 'activity', 'cat': act.get('cat'), 'loc': loc_of(act),
                     'label': act['name'], 'place': act['place'], 'desc': '', 'fx': fx, 'locked': st['locked'], 'reason': st.get('reason'), 'companions': comps})
    opts += date_opts_now(s, day, slot)
    if shifts:
        for o in opts:
            if o['kind'] != 'shift':
                o['fx'] = [{'t': 'CALL OUT', 'c': 'cost'}] + o['fx']
    indexed = list(enumerate(opts))
    indexed.sort(key=lambda x: (bool(x[1].get('locked')), ORDER[x[1]['kind']], CAT_ORDER.get(x[1].get('cat'), 0), x[0]))
    return [o for _, o in indexed]


# ── Doing things ───────────────────────────────────────

def pref_for(df, act_id):
    if act_id in df['loves']:
        return 'loves'
    if act_id in df['likes']:
        return 'likes'
    if act_id in df['hates']:
        return 'hates'
    return 'neutral'


def do_activity(s, act, res, companion=None, extra_pts=0):
    slot = SLOTS[s['slot']]
    if 'focus' in (act.get('tags') or []) and not companion:
        temp = cfg['phoneTemptation']
        i = max(0, stat_rank(s, 'discipline') - 1)
        p = temp[i] if 0 <= i < len(temp) else 0
        if rand() < p:
            res['tempted'] = True
            s['log']['tempted'] += 1
            s['log']['kinds']['scroll'] += 1
            res['lines'].append(pick(D.texts['phoneTemptation']))
            res['notes'].append('The phone won. (Higher Discipline makes this rarer.)')
            return
    if act.get('cost'):
        spend(s, act['cost'], act['name'], 'activities')
        res['money'].append({'label': 'Spent', 'amount': -act['cost']})
    apply_gains(s, act.get('gains'), {'slot': slot, 'tags': act.get('tags')}, res)
    if act.get('earn'):
        amt = int(round(earn_estimate(s, act['earn']) * (0.85 + rand() * 0.3)))
        earn(s, amt, act['name'])
        res['money'].append({'label': 'Earned', 'amount': amt})
    if act.get('gift'):
        s['inventory']['gifts'] += 1
        g = s['inventory']['gifts']
        res['notes'].append("You now have %d gift%s to give (on a birthday, Christmas or Valentine's Day)." % (g, 's' if g > 1 else ''))
    if act.get('heavy'):
        s['overslept'] = True
    if act.get('text'):
        res['lines'].append(pick(act['text']))
    s['log']['counts'][act['name']] = s['log']['counts'].get(act['name'], 0) + 1
    if act.get('scroll'):
        kind = 'scroll'
    elif companion:
        kind = 'social'
    else:
        kind = {'money': 'money', 'other': 'other'}.get(act.get('cat'), 'stat')
    s['log']['kinds'][kind] += 1
    if companion:
        df = PEOPLE[companion]
        pref = pref_for(df, act['id'])
        spend_time(s, companion, cfg['invitePoints'][pref] + (extra_pts or 0), res, pref)


class NotAnOption(Exception):
    pass


def choose(s, key, companion=None):
    """Do one option for this slot. `res` says what happened: gains, money, notes, narration `lines`,
    `labels` (hangout dialogue to play) and `scene` (a rank-up, date or moment to play)."""
    if s['pending']:
        raise NotAnOption('Resolve the current scene first.')
    opt = next((o for o in options(s) if o['key'] == key), None)
    if not opt:
        raise NotAnOption('Not an option right now: ' + key)
    if opt.get('locked'):
        raise NotAnOption('Locked: %s' % opt.get('reason'))
    day, slot = DAYS[s['day']], SLOTS[s['slot']]
    res = {'key': key, 'title': opt['label'], 'place': opt['place'], 'kind': opt['kind'], 'loc': opt.get('loc'), 'pid': opt.get('pid'), 'companion': companion,
           'lines': [], 'labels': [], 'gains': [], 'money': [], 'notes': [], 'people': [], 'scene': None, 'dayEnd': None, 'tod': tod(slot)}
    cash_before = s['cash']

    shifts = shifts_at(s, s['day'], slot)
    worked = key[6:] if opt['kind'] == 'shift' else None
    for sh in shifts:
        if sh['job']['id'] != worked:
            strike(s, sh['job'], res, 'Overslept through a shift' if opt['kind'] == 'oversleep' else 'Called out')

    parts = key.split(':')
    kind = parts[0]
    oid = parts[1] if len(parts) > 1 else None
    sub = parts[2] if len(parts) > 2 else None
    if kind == 'oversleep':
        s['overslept'] = False
        s['log']['kinds']['lost'] += 1
        res['lines'].append('You wake up at noon with your face in the pillow. The morning is gone.')
    elif kind == 'shift':
        do_shift(s, next(sh for sh in shifts if sh['job']['id'] == oid), res)
    elif kind == 'act':
        do_activity(s, ACTS[oid], res, companion)
    elif kind == 'event':
        ev = EVENTS[oid]
        do_activity(s, ev, res, companion)
        s['log']['events'].append({'day': s['day'], 'name': ev['name']})
        if ev.get('meet') and not s['people'][ev['meet']]['met'] and not s['pending']:
            start_intro(s, ev['meet'], res)
        if ev.get('group'):
            for df in D.people:
                p = s['people'][df['id']]
                if not p['met'] or df['id'] == companion:
                    continue
                p['last'] = s['day']
                p['stalled'] = False
                add_affection(s, df['id'], cfg['hangoutPoints'] + cfg['holidayTogetherBonus'])
                res['people'].append({'pid': df['id'], 'name': df['short'], 'mood': 'group', 'delta': cfg['hangoutPoints'] + cfg['holidayTogetherBonus']})
    elif kind == 'invite':
        inv = next(i for i in s['invites'] if i['pid'] == oid and i['day'] == s['day'] and i['slot'] == slot)
        s['invites'] = [i for i in s['invites'] if i is not inv]
        do_activity(s, ACTS[inv['act']], res, oid, cfg['invitedByThemBonus'])
    elif kind == 'interview':
        df = JOBS[oid]
        add_stat(s, 'courage', 1, res)
        hire(s, oid)
        s['log']['kinds']['other'] += 1
        res['lines'].append('The interview at %s goes better than you feared. They shake your hand at the end.' % df['employer'])
        res['notes'].append('Hired: %s at %s. Shifts start tomorrow. Check the planner.' % (df['title'], df['employer']))
    elif kind in ('meet', 'hangout'):
        df = PEOPLE[oid]
        sp = spot_at(df, day, slot)
        if sp.get('cost'):
            spend(s, sp['cost'], sp['place'], 'activities')
            res['money'].append({'label': 'Spent', 'amount': -sp['cost']})
        apply_gains(s, sp.get('gains'), {'slot': slot, 'tags': []}, res)
        s['log']['kinds']['social'] += 1
        if kind == 'meet':
            start_intro(s, oid, res)
        else:
            spend_time(s, oid, cfg['hangoutPoints'], res, 'hangout')
    elif kind == 'date':
        do_date(s, oid, sub, res)
    elif kind == 'moment':
        df = PEOPLE[oid]
        m = next(x for x in df['moments'] if x['id'] == sub)
        p = s['people'][oid]
        p['momentsDone'].append(m['id'])
        p['last'] = s['day']
        p['stalled'] = False
        s['log']['moments'].append({'day': s['day'], 'pid': oid, 'name': m['name']})
        s['log']['kinds']['social'] += 1
        res['scene'] = {'type': 'moment', 'pid': oid, 'label': moment_label(oid, m['id'])}
        before = p['pts']
        add_affection(s, oid, m['points'])
        res['people'].append({'pid': oid, 'name': df['short'], 'mood': 'moment', 'delta': p['pts'] - before})

    s['today'][slot] = {'label': opt['label'], 'kind': opt['kind']}
    res['cashDelta'] = s['cash'] - cash_before
    advance(s, res)
    return res


def advance(s, res):
    s['slot'] += 1
    if s['slot'] >= len(SLOTS):
        res['dayEnd'] = end_day(s)


def end_day(s):
    day = DAYS[s['day']]
    notes = []
    for j in s['jobs']:
        df = JOBS[j['id']]
        if day['federal'] and df.get('holidays') == 'paid' and s['day'] > j['hired']:
            n = len([sh for sh in df['shifts'] if day['wd'] in sh['days']])
            if n:
                amt = earn(s, df['pay'] * n, '%s paid holiday' % df['employer'])
                notes.append('Paid holiday from %s: +%s' % (df['employer'], money(amt)))
    if day['rent']:
        if s['cash'] < cfg['rent']:
            s['missedRents'] += 1
            spend(s, cfg['rent'] + cfg['lateFee'], 'Rent + late fee', 'rent')
            add_text(s, 'landlord', fill(D.texts['rentLate']['body'], {'fee': money(cfg['lateFee'])}))
            notes.append('Rent was short. Charged %s + %s late fee. Balance: %s.' % (money(cfg['rent']), money(cfg['lateFee']), money(s['cash'])))
            if s['missedRents'] == cfg['evictAfterMissedRents'] - 1:
                add_text(s, 'landlord', D.texts['evictionWarning']['body'])
            if s['missedRents'] >= cfg['evictAfterMissedRents']:
                s['ended'] = 'evicted'
        else:
            s['missedRents'] = 0
            spend(s, cfg['rent'], 'Rent', 'rent')
            add_text(s, 'bank', fill(D.texts['rentPaid']['body'], {'amount': money(cfg['rent']), 'balance': money(s['cash'])}))
            notes.append('Rent paid: %s.' % ('−' + money(cfg['rent'])))
    for b in cfg['bills']:
        if b['dayOfMonth'] == day['dom']:
            spend(s, b['amount'], b['name'], 'bills')
            notes.append('%s: %s.' % (b['name'], '−' + money(b['amount'])))
    if any(b['dayOfMonth'] == day['dom'] for b in cfg['bills']) and s['cash'] < 0:
        add_text(s, 'bank', fill(D.texts['overdrawn']['body'], {'balance': money(s['cash'])}))
    for df in D.people:
        p = s['people'][df['id']]
        for m in (df.get('moments') or []):
            if m['date'] == day['iso'] and p['met'] and p['rank'] >= m['minRank'] and m['id'] not in p['momentsDone']:
                s['log']['missed'].append({'day': s['day'], 'pid': df['id'], 'name': m['name']})
    stand_up_check(s, notes)
    s['invites'] = [i for i in s['invites'] if i['day'] > s['day']]
    s['offers'] = [o for o in s['offers'] if o['day'] > s['day']]
    s['day'] += 1
    s['slot'] = 0
    s['today'] = {}
    if s['day'] >= len(DAYS) and not s['ended']:
        s['ended'] = 'complete'
    morning = []
    if not s['ended']:
        start_day(s, {'notes': morning})
    return {'notes': notes, 'morning': morning, 'ended': s['ended']}


def start_day(s, ctx):
    day = DAYS[s['day']]
    notes = ctx.get('notes', [])
    if day['wd'] == cfg['groceries']['weekday']:
        spend(s, cfg['groceries']['amount'], 'Groceries', 'groceries')
        notes.append('Groceries: %s.' % ('−' + money(cfg['groceries']['amount'])))
    for t in D.texts['scheduled']:
        if t['date'] == day['iso']:
            add_text(s, t['from'], t['body'])
    ahead_i = s['day'] + D.texts['rentReminder']['daysBefore']
    if ahead_i < len(DAYS) and DAYS[ahead_i]['rent']:
        add_text(s, 'landlord', fill(D.texts['rentReminder']['body'], {'amount': money(cfg['rent'])}))
    if s['day'] > 2 and rand() < D.texts['momChance']:
        add_text(s, 'mom', pick(D.texts['mom']))
    for j in s['jobs']:
        if j['strikes'] > 0 and s['day'] - j['lastStrike'] >= cfg['strikeDecayDays']:
            j['strikes'] -= 1
            j['lastStrike'] = s['day']
        df = JOBS[j['id']]
        for c in (df.get('crunch') or []):
            idx = DAY_INDEX.get(c['date'], -1)
            if idx - s['day'] == 3 and not s['flags'].get('crunch:%s:%s' % (j['id'], c['date'])):
                s['flags']['crunch:%s:%s' % (j['id'], c['date'])] = True
                nk = 'crunchNote:%s:%d' % (j['id'], DAYS[idx]['month'])
                if not s['flags'].get(nk):
                    s['flags'][nk] = True
                    add_text(s, 'jobs', fill(D.texts['crunch']['body'], {'boss': df['boss']}))
    for df in D.people:
        p = s['people'][df['id']]
        if not p['met']:
            continue
        if is_birthday(df, day):
            add_text(s, df['id'], df['birthdayText'])
        if p['rank'] >= 2 and not p['stalled'] and s['day'] - p['last'] > cfg['stallDays']:
            p['stalled'] = True
            add_text(s, df['id'], df['stallText'])
        for m in (df.get('moments') or []):
            idx = DAY_INDEX.get(m['date'], -1)
            if idx - s['day'] == 3 and p['rank'] >= m['minRank']:
                add_text(s, df['id'], fill(D.texts['momentReminder'], {'moment': m['name'], 'date': day_label(idx), 'slot': SLOT_NAME[m['slot']]}))
        if day['wd'] == 1 and p['rank'] >= 2 and not p['stalled'] and rand() < cfg['weeklyInviteChance']:
            create_invite(s, df)
    for j in s['jobs']:
        if rand() < cfg['shiftOfferChance']:
            create_offer(s, j)
    romance_day(s)


def create_invite(s, df):
    cands = []
    for d in range(s['day'] + 1, min(s['day'] + 6, len(DAYS) - 1) + 1):
        day = DAYS[d]
        for slot in SLOTS:
            if not free_at(df, day, slot) or any(i['day'] == d and i['slot'] == slot for i in s['invites']):
                continue
            for aid in df['loves'] + df['likes']:
                act = ACTS.get(aid)
                if not act or not act.get('invite'):
                    continue
                st = activity_status(s, act, day, slot, True)
                if st and not st['locked']:
                    cands.append({'d': d, 'slot': slot, 'aid': aid, 'w': 2 if aid in df['loves'] else 1})
    if not cands:
        return
    weighted = [c for c in cands for _ in range(c['w'])]
    c = pick(weighted)
    s['invites'].append({'pid': df['id'], 'day': c['d'], 'slot': c['slot'], 'act': c['aid']})
    add_text(s, df['id'], fill(pick(df['inviteTexts']), {'act': ACTS[c['aid']]['name'], 'when': '%s %s' % (DAYS[c['d']]['weekday'], SLOT_NAME[c['slot']].lower())}))


def create_offer(s, j):
    df = JOBS[j['id']]
    if not df.get('offers'):
        return
    cands = []
    for d in range(s['day'] + 1, min(s['day'] + 4, len(DAYS) - 1) + 1):
        for o in df['offers']:
            if DAYS[d]['wd'] not in o['days']:
                continue
            if shifts_at(s, d, o['slot']):
                continue
            cands.append({'d': d, 'slot': o['slot'], 'heavy': bool(o.get('heavy'))})
    if not cands:
        return
    c = pick(cands)
    s['flags']['offerSeq'] = s['flags'].get('offerSeq', 0) + 1
    oid = s['flags']['offerSeq']
    pay = shift_pay(s, j, df)['pay']
    cw = df.get('coworker')
    who = PEOPLE[cw]['short'] if cw and s['people'][cw]['met'] else df['boss']
    s['offers'].append({'id': oid, 'job': j['id'], 'day': c['d'], 'slot': c['slot'], 'heavy': c['heavy'], 'pay': pay, 'who': who})
    add_text(s, 'jobs', fill(D.texts['shiftOffer']['body'], {'who': who, 'slot': SLOT_NAME[c['slot']].lower(), 'date': day_label(c['d']), 'pay': money(pay)}),
             {'type': 'offer', 'offer': oid})


def pop_scene(s):
    return s['queue'].pop(0) if s.get('queue') else None


# ── Phone app helpers ──────────────────────────────────

def upcoming_bills(s):
    out = []
    for d in range(s['day'], min(len(DAYS), s['day'] + 31)):
        day = DAYS[d]
        if day['rent']:
            out.append({'day': d, 'label': 'Rent', 'amount': cfg['rent']})
        for b in cfg['bills']:
            if b['dayOfMonth'] == day['dom']:
                out.append({'day': d, 'label': b['name'], 'amount': b['amount']})
        if d > s['day'] and day['wd'] == cfg['groceries']['weekday']:
            out.append({'day': d, 'label': 'Groceries', 'amount': cfg['groceries']['amount']})
    return out


def slot_plan(s, d, slot):
    day = DAYS[d]
    items = []
    for sh in shifts_at(s, d, slot):
        items.append({'t': sh['def']['employer'], 'c': 'shift'})
    for i in s['invites']:
        if i['day'] == d and i['slot'] == slot:
            items.append({'t': '%s: %s' % (PEOPLE[i['pid']]['short'], ACTS[i['act']]['name']), 'c': 'invite'})
    for df in D.people:
        for m in (df.get('moments') or []):
            if m['date'] == day['iso'] and m['slot'] == slot and s['people'][df['id']]['met'] and s['people'][df['id']]['rank'] >= m['minRank']:
                items.append({'t': m['name'], 'c': 'moment'})
    pl = s['romance']['planned']
    if pl and pl['day'] == d and pl['slot'] == slot:
        items.append({'t': 'Date: %s' % PEOPLE[pl['pid']]['short'], 'c': 'moment'})
    for ev in D.events:
        if has_event(day, ev['on']) and slot in ev['slots']:
            items.append({'t': ev['name'], 'c': 'event'})
    for df in D.people:
        if s['people'][df['id']]['met'] and spot_at(df, day, slot):
            items.append({'t': df['short'], 'c': 'person'})
    return items


def people_summary(s):
    out = []
    for df in D.people:
        p = s['people'][df['id']]
        g = gate_for(df, p['rank'] + 1)
        nxt = thr(p['rank'] + 1)
        ready = p['met'] and p['rank'] < 10 and p['pts'] >= nxt
        gated = ready and g and stat_rank(s, g['stat']) < g['rank']
        if p['rank'] >= 10:
            progress = 1
        elif p['met']:
            progress = min(1, (p['pts'] - thr(p['rank'])) / float(nxt - thr(p['rank'])))
        else:
            progress = 0
        out.append({
            'id': df['id'], 'met': p['met'], 'name': df['name'], 'short': df['short'], 'title': df['title'], 'color': df['color'], 'rank': p['rank'], 'bio': df['bio'],
            'ready': bool(ready and not gated), 'gated': '%s %d' % (STAT[g['stat']]['name'], g['rank']) if gated else None, 'stalled': p['stalled'],
            'progress': progress, 'birthday': df['birthday'], 'spots': df.get('spots'),
            'loves': [ACTS[a]['name'] for a in df['loves'] if a in ACTS] if p['rank'] >= 3 else None,
            'hates': [ACTS[a]['name'] for a in df['hates'] if a in ACTS] if p['rank'] >= 5 else None,
        })
    return out


def job_listings(s):
    out = []
    for df in D.jobs:
        out.append({
            'def': df, 'held': next((j for j in s['jobs'] if j['id'] == df['id']), None), 'applied': df['id'] in s['applications'],
            'reqOk': req_met(s, df.get('req')), 'reqText': req_text(df.get('req')) or 'None',
            'shiftText': ', '.join('%s %s' % ('/'.join(WEEKDAYS[d][:3] for d in sh['days']), SLOT_NAME[sh['slot']]) for sh in df['shifts']),
        })
    return out


# ── Year in review ─────────────────────────────────────

VERDICTS = {
    'work': 'A year of showing up. You kept the lights on, and then some.',
    'stats': 'A year of becoming someone. You spent it building yourself.',
    'people': 'A year of people. You came to a city of strangers and left it full of friends.',
    'phone': "A year on the phone. It went by fast. You're not sure where.",
}


def review(s):
    people = sorted([p for p in people_summary(s) if p['met']], key=lambda p: -p['rank'])
    counts = sorted(s['log']['counts'].items(), key=lambda kv: -kv[1])[:5]
    k = s['log']['kinds']
    top = sorted([('work', k['work']), ('stats', k['stat']), ('people', k['social']), ('phone', k['scroll'])], key=lambda kv: -kv[1])[0][0]
    partner = s['romance']['partner']
    endings = []
    for df in D.people:
        if s['people'][df['id']]['rank'] >= 10 or partner == df['id']:
            endings.append(df['romance']['ending'] if partner == df['id'] and df.get('romance') and df['romance'].get('ending') else df['ending'])
    return {
        'ended': s['ended'], 'name': s['name'], 'daysPlayed': min(s['day'], len(DAYS)), 'cash': s['cash'], 'earned': s['log']['earned'], 'spent': s['log']['spent'],
        'spentBy': s['log']['spentBy'], 'stats': [stat_info(s, sid) for sid in STAT_IDS], 'people': people, 'best': people[0] if people else None,
        'endings': endings, 'romance': review_romance(s),
        'kinds': k, 'topActivities': counts, 'events': s['log']['events'], 'moments': s['log']['moments'], 'missed': s['log']['missed'], 'tempted': s['log']['tempted'],
        'jobsHeld': [JOBS[i]['employer'] for i in s['log']['jobsHeld']], 'fired': [JOBS[i]['employer'] for i in s['log']['firedFrom']], 'shifts': s['log']['shifts'],
        'gifts': s['log']['gifts'],
        'verdict': 'The year ended early, with a notice on the door. Money was the wall you hit.' if s['ended'] == 'evicted' else VERDICTS[top],
    }


def review_romance(s):
    r = s['romance']
    last_day = min(s['day'], len(DAYS) - 1)
    history = [{'pid': h['pid'], 'name': PEOPLE[h['pid']]['short'], 'color': PEOPLE[h['pid']]['color'], 'from': h['from'], 'to': h['to'],
                'days': (last_day if h['to'] is None else h['to']) - h['from'], 'ended': h.get('ended')} for h in r['history']]
    partner = None
    if r['partner']:
        df = PEOPLE[r['partner']]
        partner = {'pid': r['partner'], 'name': df['name'], 'short': df['short'], 'color': df['color'], 'closeness': r['closeness'], 'dates': r['dates'],
                   'milestones': r['milestones'], 'days': last_day - r['since']}
    if partner:
        line = 'You ended the year with %s. %d days together, %d date%s.' % (partner['short'], partner['days'], partner['dates'], '' if partner['dates'] == 1 else 's')
    elif history:
        line = 'You loved and lost. %s. It still counts.' % ', then '.join(h['name'] for h in history)
    else:
        line = 'Single by choice. Or by schedule. Either way, the year was yours.'
    return {'partner': partner, 'history': history, 'line': line, 'dates': s['log'].get('dates', 0)}
