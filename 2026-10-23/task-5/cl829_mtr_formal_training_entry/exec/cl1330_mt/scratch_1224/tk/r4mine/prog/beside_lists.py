"""What else differs between the same state with and without the two, states made by hand left out: the list of folders and the list of failed tries. Neither decides anything unless a folder that holds a due record is lost.
Usage: beside_lists.py <closing|live> <two plan> <base out> <two out>"""
import collections
import json
import sys
from pathlib import Path

from lib import strip

rows = lambda p: {x['id']: x for x in map(json.loads, Path(p).read_text().splitlines())}
live = sys.argv[1] == 'live'
plan, one, two = map(rows, sys.argv[2:5])
c, bad = collections.Counter(), []


def handed(d):
    h = (d.get('handed') or (d.get('close') or {}).get('handed') or {}) if live else d.get('handed') or {}
    g = h.get('handed') or h
    return h, g


for i, s in plan.items():
    if not live and any(v in ('swap', 'dupe') for x in s['two'] for v in x.values()):
        continue
    a, b = one[s['of']]['d'], strip(two[i]['d'])
    (ha, ga), (hb, gb) = handed(a), handed(b)
    c['compared'] += 1
    c['handed in both'] += bool(ha) and bool(hb)
    if bool(ha) != bool(hb):
        bad.append((i, 'handed in one only'))
        continue
    fa, fb = ha.get('folders') or [], hb.get('folders') or []
    if fa != fb:
        same_set = sorted(fa) == sorted(fb)
        more = set(fa) ^ set(fb)
        c['folders: ' + ('another order only' if same_set else 'one more or less')] += 1
        if not same_set and (fa[0] != fb[0] or not all(Path(x.replace('\\', '/')).name.startswith('finish_') for x in more)):
            bad.append((i, 'folders', fa, fb))
        if not same_set:
            c['   of these: more with the two' if set(fa) < set(fb) else '   of these: fewer with the two' if set(fb) < set(fa) else '   of these: neither'] += 1
    ra, rb = (g.get('receipts') for g in (ga, gb))
    if ra != rb:
        c['receipts differ'] += 1
        bad.append((i, 'receipts', ra, rb))
    if (ga.get('unrecorded') or {}) != (gb.get('unrecorded') or {}):
        c['failed tries named'] += 1
        if not set(ga.get('unrecorded') or {}) <= set(gb.get('unrecorded') or {}):
            c['   of these: fewer with the two'] += 1
print(sys.argv[1], dict(c))
print('bad', len(bad), json.dumps(bad[:4])[:1500])
