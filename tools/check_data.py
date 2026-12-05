"""Checks the game data against the story scripts, without Ren'Py.

- Every scene label the engine can ask for exists in game/**/*.rpy.
- Every place, stat, activity and date spot the data names is real.
- No story label is left that nothing can reach (warning only).

Ren'Py's own Lint (renpy.sh <project> lint) checks the script itself: missing images, characters, bad statements.

Usage: python3 tools/check_data.py
"""
import glob
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'game')
sys.path.insert(0, ROOT)

from lifesim import data as D  # noqa: E402
from lifesim import engine as E  # noqa: E402

errors = []
warnings = []


def err(msg):
    errors.append(msg)


defined = set()
for f in glob.glob(os.path.join(ROOT, '**', '*.rpy'), recursive=True):
    with open(f, encoding='utf-8') as fh:
        for m in re.finditer(r'^\s*label\s+([A-Za-z0-9_]+)\s*(?:\(.*\))?\s*:', fh.read(), re.M):
            if m.group(1) in defined:
                err('label %s is defined twice' % m.group(1))
            defined.add(m.group(1))

needed = {'story_opening', 'story_evicted', 'story_finale'}
for df in D.people:
    pid = df['id']
    for r in df['scenes']:
        needed.add(E.rank_label(pid, int(r)))
    for i in range(len(df['hangouts'])):
        needed.add(E.hangout_label(pid, i))
    for m in df.get('moments') or []:
        needed.add(E.moment_label(pid, m['id']))
        if E.loc_of(m) not in E.LOCS:
            err('%s moment %s: place %r is not on the map' % (pid, m['id'], m.get('place')))
    ro = df.get('romance')
    if df.get('romanceable') and not ro:
        err('%s is romanceable but has no romance block' % pid)
    if ro:
        if ro.get('scene10'):
            needed.add(E.rank_label(pid, 10, True))
        needed.add(E.romance_label(pid, 'confess_phone'))
        if (ro.get('confess') or {}).get('warm'):
            needed.add(E.romance_label(pid, 'confess_warm'))
        for what in ('jealous', 'breakup', 'dumped', 'first', 'kiss', 'night'):
            if ro.get(what):
                needed.add(E.romance_label(pid, what))
        if ro.get('secretDate'):
            needed.add(E.romance_label(pid, 'secret'))
        if ro.get('dateLoveLine'):
            needed.add(E.romance_label(pid, 'date_love'))
        if ro.get('dateHateLine'):
            needed.add(E.romance_label(pid, 'date_hate'))
        for spot in ro.get('dateLines') or {}:
            needed.add(E.person_date_label(pid, spot))
            if spot not in E.DATES:
                err('%s has date lines for unknown spot %s' % (pid, spot))
        for g in range(ro.get('dateGeneric') or 0):
            needed.add(E.person_date_label(pid, generic=g))
        for spot in (ro.get('dateLoves') or []) + (ro.get('dateHates') or []):
            if spot not in E.DATES:
                err('%s loves/hates unknown date spot %s' % (pid, spot))
    if df['gateStat'] not in E.STAT:
        err('%s gateStat %s is not a stat' % (pid, df['gateStat']))
    for a in df['loves'] + df['likes'] + df['hates']:
        if a not in E.ACTS:
            err('%s loves/likes/hates unknown activity %s' % (pid, a))
    for sp in df['spots']:
        if E.loc_of(sp) not in E.LOCS or (sp.get('place') and sp['place'] not in E.PLACE_LOC):
            err('%s spot %r is not on the map' % (pid, sp.get('place')))

for sp in E.DATES.values():
    needed.add(E.date_label(sp['id']))
    if sp['loc'] not in E.LOCS:
        err('date %s: location %s is not on the map' % (sp['id'], sp['loc']))
for a in E.ACTS.values():
    if a.get('place') and a['place'] not in E.PLACE_LOC:
        err('activity %s: place %r is not on the map' % (a['id'], a['place']))
    for st in a.get('gains') or {}:
        if st not in E.STAT:
            err('activity %s gains unknown stat %s' % (a['id'], st))

for lbl in sorted(needed - defined):
    err('missing label %s' % lbl)

person_ids = '|'.join(p['id'] for p in D.people)
for lbl in sorted(defined - needed):
    if re.match(r'^(%s|date)_' % person_ids, lbl):
        warnings.append('label %s is never used' % lbl)

for w in warnings:
    print('warning: ' + w)
for e in errors:
    print('ERROR: ' + e)
print('check_data: %d scene labels needed, %d defined, %d errors, %d warnings' % (len(needed), len(defined), len(errors), len(warnings)))
sys.exit(1 if errors else 0)
