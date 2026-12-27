"""Property B of the closings, put in order: does one of F_gain / F_pick in a bad condition change whether a person is asked, what is open, which stage is handed over, or only what the state files say beside it?
Usage: sort_B.py <two plan> <base out of W> <two out of W>"""
import collections
import json
import sys
from pathlib import Path

from lib import strip

rows = lambda p: {x['id']: x for x in map(json.loads, Path(p).read_text().splitlines())}
plan, one, two = map(rows, sys.argv[1:4])


def core(d):
    h, q = d.get('handed') or {}, (d['question'] or [{}])[-1]
    return dict(answer=d['first'], second=d.get('second'), handed=bool(h), stage=(h.get('folders') or [None])[0], open=h.get('open'), judged=h.get('judged'), acceptance=h.get('acceptance'), open_asked=sorted(q.get('open') or []))


def names(d):
    h, q = d.get('handed') or {}, (d['question'] or [{}])[-1]
    return {k: sorted(set(h.get(k) or []) | set(q.get(k) or [])) for k in ('changed', 'unlogged', 'passed_over', 'differs')}


out, example = collections.Counter(), {}
for i, s in plan.items():
    if i not in two or s['of'] not in one:
        out['not there'] += 1
        continue
    a, b = one[s['of']]['d'], strip(two[i]['d'])
    hand = any(v in ('swap', 'dupe') for c in s['two'] for v in c.values())
    x, y, m, n = core(a), core(b), names(a), names(b)
    what = [k for k in x if x[k] != y[k]] + ['names in ' + k for k in m if m[k] != n[k]]
    k = ('copied by hand' if hand else 'natural', ', '.join(what) or 'the same')
    out[k] += 1
    if what:
        example.setdefault(k, (i, {w: (x.get(w, m.get(w[9:])), y.get(w, n.get(w[9:]))) for w in what}))
for hand in ('natural', 'copied by hand'):
    n = sum(v for k, v in out.items() if k[0] == hand)
    print('%s: compared %d, the same %d, different %d' % (hand, n, out[hand, 'the same'], n - out[hand, 'the same']))
print('not there', out['not there'])
for k, v in sorted(((k, v) for k, v in out.items() if type(k) is tuple), key=lambda t: (t[0][0] != 'natural', -t[1])):
    print('%7d  %s | %s' % (v, *k))
for k, (i, d) in example.items():
    print('\nEXAMPLE', *k, '|', i, json.dumps(d)[:500])
