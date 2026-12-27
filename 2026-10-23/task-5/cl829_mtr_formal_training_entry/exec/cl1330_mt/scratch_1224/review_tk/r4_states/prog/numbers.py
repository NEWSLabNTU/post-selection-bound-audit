import collections, json
from pathlib import Path
from lib import BOTH, base
rows = lambda p: {x['id']: x for x in map(json.loads, Path(p).read_text().splitlines())}
P, V, W = rows('plan_full/base.jsonl'), rows('full/base_V.jsonl'), rows('full/base_W.jsonl')
c = collections.Counter()
for i, s in P.items():
    d = [st['arms'].get('F_decision', 'never') for st in s['stages']]
    c['states'] += 1
    c['F_decision not ok in some stage'] += any(x != 'ok' for x in d)
    q = (V[i]['d']['question'] or [{}])[-1]
    names = [a for k in ('changed', 'unlogged', 'differs') for a in q.get(k, [])]
    c['a question names F_decision'] += any(base(a) == 'F_decision' for a in names)
    c['a question about F_decision alone'] += bool(names) and all(base(a) == 'F_decision' for a in names) and not q.get('open') and not q.get('passed_over') and q['rc'] in (0, 3)
    c['stages %d' % len(s['stages'])] += 1
    c['a whole later stage was chosen over an earlier one'] += bool(V[i]['d'].get('handed')) and not V[i]['d']['handed']['folders'][0].endswith('01')
print(dict(c))
T, W2 = rows('plan_full/two.jsonl'), rows('full/two_W.jsonl')
c, ex = collections.Counter(), {}
for i, s in T.items():
    h = W2[i]['d'].get('handed')
    o = W[s['of']]['d'].get('handed')
    by = {v for x in s['two'] for v in x.values()}
    if h:
        k = int(h['folders'][0][-2:]) - 1
        for a in BOTH:
            if s['two'][k][a] in ('unlogged', 'unlother') and any(base(y) == a for y in h.get('changed', [])):
                c['whole, without a log line, but named as changed'] += 1
                if len(s['stages']) == 2 and s['id'][0] == 'k':
                    ex.setdefault('mis', (i, s['two'], s['states'], h['folders'][0][-8:], h['changed'], h['unlogged']))
    if 'swap' in by and 'dupe' not in by and h and o and h['folders'][0] != o['folders'][0]:
        c['swap: another stage counts'] += 1
        if i[0] == 'k':
            ex.setdefault('swap', (i, s['two'], s['states'], o['folders'][0][-8:], h['folders'][0][-8:], h['open'], h['passed_over']))
    if 'swap' in by and 'dupe' not in by and (W2[i]['d']['question'] or [{}])[-1].get('passed_over') != (W[s['of']]['d']['question'] or [{}])[-1].get('passed_over'):
        c['swap: a STATE is passed over and a person asked about it'] += 1
    if 'dupe' in by:
        c['dupe states'] += 1
        c['dupe refused'] += W2[i]['d']['first'] == 'records_changed'
print(dict(c))
for k, v in ex.items():
    print(k, v)
