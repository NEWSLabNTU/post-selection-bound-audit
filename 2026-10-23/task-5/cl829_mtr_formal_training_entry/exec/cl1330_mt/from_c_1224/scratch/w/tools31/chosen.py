import json, sys, collections
from pathlib import Path
W = Path(sys.argv[1])
keys, supports, ranges = collections.defaultdict(collections.Counter), collections.Counter(), collections.Counter()
for f in ('s06', 's07', 's08', 'x06', 's06_menus', 's06_flat', 's07_refused'):
    h = json.loads((W / f / 'F_statistics').read_bytes().partition(b'\n')[0])
    for arm, x in (h.get('choices') or {}).items():
        for r in x:
            for k, v in r['chosen'].items():
                keys[arm][k + ' ' + type(v).__name__] += 1
            ranges[str(sorted(r))] += 1
    for k, v in (h['table'] or {}).items():
        if isinstance(v, dict) and 'support' in v:
            supports[v['support']] += 1
for a, c in keys.items():
    print(a, dict(c))
print(supports, ranges)
