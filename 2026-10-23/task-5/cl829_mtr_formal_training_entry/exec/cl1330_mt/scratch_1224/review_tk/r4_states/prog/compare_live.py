"""compare_live.py A <plan> <one> <other>      the same scenarios in two versions: questions, answers allowed, states, hand-over, closing
compare_live.py B <plan two> <base out> <two out>      the same with and without the two, their names left out
compare_live.py counts <plan> <out>      what 'counts' says at each question where 'accept' is offered, against the stage that was handed over"""
import collections
import json
import sys
from pathlib import Path

import lib
from lib import BOTH, base, strip

rows = lambda p: {x['id']: x for x in map(json.loads, Path(p).read_text().splitlines())}


def parts(d):
    h, c = d.get('handed') or {}, d.get('close') or {}
    ch, q = c.get('handed') or {}, (c.get('question') or [{}])[-1]
    line = lambda w: dict({k: v for k, v in w.items() if k != 'differs'}, state=w['state'].replace('the registered F as before', 'F as before'))
    flat = lambda x: {k: (sorted(v) if isinstance(v, list) and all(isinstance(e, str) for e in v) else v) for k, v in x.items()}
    out = dict(end=d['end'], stages=d['stages'], questions=[{k: v for k, v in x.items() if k not in ('counts',)} for x in d['holds']], lines=[line(w) for w in d['lines']], states=d['states'])
    for name, x in (('handed', h), ('closing', ch)):
        got = x.get('handed') or {}
        out.update({name: bool(x), name + '.folders': x.get('folders'), name + '.open': x.get('open'), name + '.differs': sorted(x.get('differs', [])), name + '.acceptance': x.get('acceptance'), name + '.judged': x.get('judged'),
                    name + '.changed': x.get('changed', []), name + '.unlogged': x.get('unlogged', []), name + '.passed_over': x.get('passed_over', []), name + '.spare': x.get('spare', 'there or not needed'),
                    name + '.receipts': got.get('receipts'), name + '.failure': got.get('failure'), name + '.unrecorded': got.get('unrecorded'), name + '.item12': got.get('item12')})
    out.update({'closing.first': c.get('first'), 'closing.asks': flat({k: v for k, v in q.items()}), 'closing.second': c.get('second'), 'closing.asked_again': c.get('asked_again')})
    return out


mode, plan = sys.argv[1], rows(sys.argv[2])
if mode == 'counts':
    d, table, example, checked = rows(sys.argv[3]), collections.Counter(), {}, 0
    for i, s in plan.items():
        x = d[i]['d']
        for k, h in enumerate(x['holds']):
            if 'counts' not in h:
                if h['state'] in ('C_failed', 'F_differs') and h.get('differs'):
                    table[h['state'], 'NO counts though differs is not empty'] += 1
                continue
            ends = [s['attempts'][min(j, len(s['attempts']) - 1)]['end'] for j in range(h['given'])]
            F = [j + 1 for j, e in enumerate(ends) if e != 'early']                      # the stages that sealed an F so far
            n = int(h['folders'][0][-2:])                                                # what accept hands over: the folders of the question
            if h['answer'] == 'accept' and x.get('handed') and not any(y['state'] in ('C_failed', 'F_differs') for y in x['holds'][k + 1:]):
                checked += 1
                assert x['handed']['folders'][0] == h['folders'][0], i
            sealed_first = 'sealed first' in h['counts']
            word = ('true' if n == F[0] else 'FALSE, an earlier stage sealed F') if sealed_first else (
                'FALSE: this is the only F, or the first one' + (', and a later stage gave F again' if len(F) > 1 else '') if n == F[0] else 'true' if n == F[-1] else 'NOT THE LAST: a later stage gave F again too')
            key = h['state'], h['counts'], word
            table[key] += 1
            example.setdefault(key, (i, ends, h))
    print('counts, questions with the field:', sum(v for k, v in table.items() if len(k) == 3))
    print('accepted, and the folder of the question is the one handed over:', checked)
    for k, v in table.most_common():
        print('  %5d  %s' % (v, k))
    for k, (i, ends, h) in example.items():
        if 'true' != k[-1]:
            print('\nEXAMPLE', k, '\n  scenario', i, 'stages so far', ends, '\n  question', json.dumps({a: h[a] for a in ('state', 'counts', 'folders', 'differs', 'answer')}))
    sys.exit()
one, two = rows(sys.argv[3]), rows(sys.argv[4])
kinds, example, n, same, seen, counts = collections.Counter(), {}, 0, 0, collections.Counter(), collections.Counter()
for i, s in plan.items():
    a, b = (one[i]['d'], two[i]['d']) if mode == 'A' else (one[s['of']]['d'], strip(two[i]['d']))
    n += 1
    pa, pb = parts(a), parts(b)
    seen[str(pa['end']), 'handed' if pa['handed'] else 'closed' if pa['closing'] else 'not closed: %s' % pa['closing.first']] += 1
    counts['%d questions' % len(a['holds'])] += 1
    for x, y in zip(a['holds'], b['holds']):
        if x.get('counts') != y.get('counts'):
            counts['%s: counts %s -> %s' % (x['state'], x.get('counts'), y.get('counts'))] += 1
    diff = [k for k in pa if pa[k] != pb[k]]
    if not diff:
        same += 1
        continue
    kinds[', '.join(diff)] += 1
    example.setdefault(', '.join(diff), (s, {k: (pa[k], pb[k]) for k in diff}))
print('%s compared %d, the same %d, different %d' % (mode, n, same, n - same))
for k, v in kinds.most_common():
    print('  %6d  %s' % (v, k[:300]))
for k, (s, d) in list(example.items())[:12]:
    print('\nEXAMPLE', k[:300], '\n  scenario', s['id'], 'spare', s['spare'], 'gate', s['gate'], 'die', s['die'], 'rc', s['rc'], 'later', s['later'])
    for a in s['attempts']:
        print('   stage', a['end'], {x: c for x, c in a['arms'].items() if c != 'ok'}, 'C', a['C'])
    for x, (p, q) in d.items():
        print('   ', x, '\n        one', json.dumps(p)[:700], '\n        two', json.dumps(q)[:700])
print('\nhow they ended (in the first of the two):')
for k, v in seen.most_common():
    print('  %6d  %s' % (v, k))
for k, v in counts.most_common():
    print('  %6d  %s' % (v, k))
