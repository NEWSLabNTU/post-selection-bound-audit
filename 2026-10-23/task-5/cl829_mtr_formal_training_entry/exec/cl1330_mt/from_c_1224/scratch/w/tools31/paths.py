"""Structure of every record of the made-up seeds: which paths vary, and list lengths."""
import json, sys
from collections import defaultdict
from pathlib import Path
W = Path(sys.argv[1])
def walk(x, at=''):
    if isinstance(x, dict):
        yield at + '{}', None
        for k, v in x.items():
            yield from walk(v, at + '/' + k)
    elif isinstance(x, list):
        yield at + '[]', len(x)
        for v in x:
            yield from walk(v, at + '[]')
    else:
        yield at, type(x).__name__
for group in (('s06', 's07', 's08', 'x06', 'x07', 'x08'), ('s06_refused', 's07_refused', 's08_refused')):
    seen = defaultdict(lambda: defaultdict(set))
    count = defaultdict(int)
    for f in group:
        for arm in ('F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint', 'C_product', 'C_profile'):
            p = W / f / arm
            if not p.exists():
                continue
            count[arm] += 1
            for k, v in walk(json.loads(p.read_bytes().partition(b'\n')[0])):
                seen[arm][k].add((f, v))
    print('GROUP', group)
    for arm, d in seen.items():
        varying = {k: len({f for f, _ in v}) for k, v in d.items() if len({f for f, _ in v}) != count[arm]}
        lists = {k: sorted({n for _, n in v}, key=str) for k, v in d.items() if k.endswith('[]')}
        print(arm, 'paths', len(d), '| not in every seed:', list(varying.items())[:12], len(varying))
        print('    lists', dict(list(lists.items())[:40]))
        if arm in ('F_product', 'F_statistics'):
            print('    top', sorted({k.split('/')[1] if '/' in k else k for k in d}))
