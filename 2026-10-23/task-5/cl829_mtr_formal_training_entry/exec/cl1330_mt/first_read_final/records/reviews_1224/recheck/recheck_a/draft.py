import json, sys
from pathlib import Path
a, b = (json.loads(Path(p).read_bytes()) for p in sys.argv[1:3])
print('keys only in pass', sorted(set(a) - set(b)), 'only in draft', sorted(set(b) - set(a)))
for k in sorted(set(a) | set(b)):
    print(k, 'EQUAL' if a.get(k) == b.get(k) else 'DIFFERS', '' if a.get(k) == b.get(k) else (json.dumps(a.get(k), ensure_ascii=False)[:160], json.dumps(b.get(k), ensure_ascii=False)[:260]))
def walk(o, at=''):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, at + '/' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, at + '/%d' % i)
    elif o == 'TO_BE_FILLED': yield at
print(list(walk(b)))
print('hours', (a['expires_ns'] - a['valid_from_ns']) / 3.6e12)
print(json.dumps(b['conditions'], ensure_ascii=False, indent=1)[:2500]); print(json.dumps(b.get('disclosures'), ensure_ascii=False, indent=1)[:2500]); print(json.dumps(b.get('science'), ensure_ascii=False)[:900])
