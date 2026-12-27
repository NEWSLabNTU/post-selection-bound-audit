"""Property A: the same base states, two versions, every word the same. Property B: a state with the two against the same state without them, their names left out.
Usage: compare.py A <base plan> <out of one> <out of other>      compare.py B <two plan> <base out of W> <two out of W>"""
import collections
import json
import sys
from pathlib import Path

import lib
from lib import BOTH, base, strip

rows = lambda p: {x['id']: x for x in map(json.loads, Path(p).read_text().splitlines())}
mode, plan, one, two = sys.argv[1], *map(rows, sys.argv[2:5])


def parts(d):
    """The decision in pieces, so that a difference has a name."""
    h, q = d.get('handed') or {}, (d['question'] or [{}])[-1]
    word = d['first']
    flat = lambda v: sorted(v) if isinstance(v, list) else v
    c = h.get('handed') or {}
    return dict(first=word, asks={k: flat(q[k]) for k in ('open', 'changed', 'unlogged', 'passed_over', 'differs', 'spare', 'rc', 'state') if k in q}, second=d.get('second'), asked_again=d.get('asked_again'),
                more_states=d.get('more_states'), handed=bool(h), folders=h.get('folders'), open=h.get('open'), changed=h.get('changed', []), unlogged=h.get('unlogged', []), passed_over=h.get('passed_over', []),
                differs=sorted(h.get('differs', [])), spare=h.get('spare', 'there or not needed'), acceptance=h.get('acceptance'), judged=h.get('judged'), closed=h.get('closed'), receipts=c.get('receipts'), failure=c.get('failure'), item12=c.get('item12'), record_error=c.get('record_error'), unrecorded=c.get('unrecorded'), new_state=len(d['new']))


def lists(d):
    h = d.get('handed') or (d['new'] or [{}])[-1]
    return {k: sorted(a for a in h.get(k) or () if base(a) in BOTH) for k in ('changed', 'unlogged', 'differs')}


kinds, example, n, same, words = collections.Counter(), {}, 0, 0, collections.Counter()
for i, s in plan.items():
    if mode == 'A' and (i not in one or i not in two):
        continue
    a, b = (one[i]['d'], two[i]['d']) if mode == 'A' else (one[s['of']]['d'], strip(two[i]['d']))
    n += 1
    pa, pb = parts(a), parts(b)
    words[pa['first'], pa['handed'], json.dumps((pa['folders'] or ['-'])[0][-8:]), pa['judged']] += 1
    diff = [k for k in pa if pa[k] != pb[k]]
    if mode == 'B':                                      # a new STATE may be written because a list of names grew; everything else is a decision
        grew = [k for k in diff if k == 'new_state']
        diff = [k for k in diff if k != 'new_state']
        kinds['(only a new STATE was written, its lists name the two)'] += bool(grew) and not diff
    if not diff and (mode == 'B' or a == b):
        same += 1
        continue
    k = ('by hand ' if mode == 'B' and any(v in ('swap', 'dupe') for c in s['two'] for v in c.values()) else '') + (', '.join(diff) or 'text only')
    kinds[k] += 1
    example.setdefault(k, (s, {x: (pa[x], pb[x]) for x in diff}))
print('%s compared %d, the same decision %d, different %d' % (mode, n, same, n - same))
for k, v in kinds.most_common():
    print('  %6d  %s' % (v, k))
for k, (s, d) in example.items():
    print('\nEXAMPLE', k)
    print('  state', json.dumps({x: s[x] for x in s if x != 'stages'}))
    for st in s['stages']:
        print('   stage', {a: c for a, c in st['arms'].items() if c != 'ok'}, 'C', st['C'], 'fin', st['fin'], st['made'])
    for x, (p, q) in d.items():
        print('   ', x, '\n        one', json.dumps(p)[:260], '\n        two', json.dumps(q)[:260])
print('\nwhat came out in the first of the two (word, handed over, folder, judged):')
for k, v in words.most_common(30):
    print('  %6d  %s' % (v, k))
if mode == 'B':                                          # how the two are named, by their condition in the stage that counts
    table = collections.Counter()
    for i, s in plan.items():
        d = two[i]['d']
        h = d.get('handed') or (d['new'] or [None])[-1]
        if not h:
            continue
        k = int(h['folders'][0][-2:]) - 1
        named = lists(d)
        for a in BOTH:
            other = {c[a] for j, c in enumerate(s['two']) if j != k}
            where = [x for x in ('changed', 'unlogged', 'differs') if any(base(y) == a for y in named[x])]
            table[s['two'][k][a], ','.join(where) or 'not named'] += 1
    print('\ncondition of one of the two in the stage that counts -> the lists that name it')
    for k, v in sorted(table.items()):
        print('  %-10s %-28s %6d' % (*k, v))
