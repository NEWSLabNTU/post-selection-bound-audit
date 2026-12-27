"""The differences of property B in classes, over all states. Usage: kinds.py <two plan> <base out> <two out>"""
import collections
import json
import sys
from pathlib import Path

from lib import BOTH, base, strip

rows = lambda p: {x['id']: x for x in map(json.loads, Path(p).read_text().splitlines())}
plan, one, two = map(rows, sys.argv[1:4])
hand = lambda s: sorted({v for c in s['two'] for v in c.values()} & {'swap', 'dupe'})
FREE = {'unrecorded'}                                    # inside 'handed'
kinds, ex, n = collections.Counter(), {}, collections.Counter()


def q(d):
    x = (d['question'] or [{}])[-1]
    return {k: sorted(v) if isinstance(v, list) else v for k, v in x.items() if k in ('open', 'changed', 'unlogged', 'passed_over', 'differs', 'rc', 'state')}


for i, s in plan.items():
    a, b = one[s['of']]['d'], strip(two[i]['d'])
    by = 'by hand: ' + ','.join(hand(s)) if hand(s) else 'natural'
    n[by] += 1
    ha, hb = a.get('handed'), b.get('handed')
    k = []
    if bool(ha) != bool(hb):
        k.append('handed over -> refused with ' + b['first'] if ha else 'refused -> handed over')
    if a['first'] == 'done' and b['first'] == 'acceptance_refused':
        k.append('nobody asked -> a person asked, about %s' % sorted(x for x in q(b) if x not in ('rc', 'state')))
    elif a['first'] != b['first']:
        k.append('first word %s -> %s' % (a['first'], b['first']))
    elif q(a) != q(b):
        k.append('the question names more or other: %s' % sorted(x for x in {*q(a), *q(b)} if q(a).get(x) != q(b).get(x)))
    if ha and hb:
        if ha['folders'][0] != hb['folders'][0]:
            k.append('ANOTHER STAGE COUNTS')
        elif ha['folders'] != hb['folders']:
            k.append('(finish folders listed)')
        ra, rb = ha['handed'], hb['handed']
        k += [x + ' differs' for x in ('receipts', 'failure', 'item12', 'record_error') if ra[x] != rb[x]]
        k += [x + ' differs' for x in ('open', 'changed', 'unlogged', 'passed_over', 'differs') if sorted(ha.get(x, [])) != sorted(hb.get(x, []))]
        k += [x + ' differs' for x in ('acceptance', 'judged') if ha[x] != hb[x]]
        k += ['(unrecorded)'] * (ra['unrecorded'] != rb['unrecorded'])
    if k:
        key = by, '; '.join(k)
        kinds[key] += 1
        ex.setdefault(key, i)
print('states', dict(n))
for (by, k), v in sorted(kinds.items(), key=lambda x: (x[0][0] != 'natural', -x[1])):
    print('%6d  %s | %s | e.g. %s' % (v, by, k, ex[by, k]))
tot = collections.Counter()
for (by, k), v in kinds.items():
    tot[by, 'a decision' if [x for x in k.split('; ') if x[0] != '('] else 'names only'] += v
print(dict(tot))
print('\nnatural states in which a question changed: the registered record named, was it in the STATE without a log line')
for (by, k), i in ex.items():
    if by == 'natural' and 'unlogged' in k:
        s = plan[i]
        print(' ', i, 'states', s['states'], 'STATE names records without a log line:', s['unl'], 'spare', s['spare'])
        for st in s['stages']:
            print('     ', {a: c for a, c in st['arms'].items() if c != 'ok'}, 'C', st['C'])
        print('     without the two:', one[s['of']]['d']['first'], q(one[s['of']]['d']), '\n     with them:', two[i]['d']['first'], q(two[i]['d']))
print(all(plan[i]['unl'] for (by, k), i in ex.items() if by == 'natural' and 'unlogged' in k))
