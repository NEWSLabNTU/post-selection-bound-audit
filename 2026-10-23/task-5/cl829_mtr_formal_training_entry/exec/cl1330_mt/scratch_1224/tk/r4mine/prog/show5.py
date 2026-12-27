"""The natural states in which one of the two changes whether a person is asked: the state itself and both answers in full. Usage: show5.py <two plan> <base out> <two out>"""
import json, sys
from pathlib import Path
from lib import strip
rows = lambda p: {x['id']: x for x in map(json.loads, Path(p).read_text().splitlines())}
plan, one, two = map(rows, sys.argv[1:4])
n = 0
for i, s in plan.items():
    if any(v in ('swap', 'dupe') for c in s['two'] for v in c.values()):
        continue
    a, b = one[s['of']]['d'], strip(two[i]['d'])
    if a['first'] != b['first']:
        n += 1
        print('\n##', i, json.dumps({k: v for k, v in s.items() if k not in ('id', 'of')})[:900])
        q = lambda d: (d['question'] or [{}])[-1]
        print('  without:', a['first'], '| asks', json.dumps(q(a))[:300], '| unlogged', (a.get('handed') or {}).get('unlogged'), '| rc', (a.get('handed') or {}).get('acceptance'))
        print('  with   :', b['first'], '| asks', json.dumps(q(b))[:300], '| unlogged', (b.get('handed') or {}).get('unlogged'), '| rc', (b.get('handed') or {}).get('acceptance'))
print(n)
