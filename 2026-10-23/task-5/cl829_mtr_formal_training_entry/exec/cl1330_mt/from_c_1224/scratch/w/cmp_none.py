"""Two runs on the same made-up set, 'an empty set' against 'no label rows' for a window without annotation: which sealed values differ?"""
import json, sys
from pathlib import Path
a, b = (Path(x) for x in sys.argv[1:3])
def load(root, s, arm):
    p, = list((root / 'root').glob('records_%s/stage_01/%s' % (s, arm)))
    return p.read_bytes()
def walk(x, p=()):
    if isinstance(x, dict):
        for k, v in x.items(): yield from walk(v, p + (k,))
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from walk(v, p + (i,))
    else: yield p, x
for s in ('20261006', '20261007', '20261008'):
    for arm in ('F', 'F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint', 'C', 'C_product', 'C_profile'):
        x, y = load(a, s, arm), load(b, s, arm)
        if x == y:
            print(s, arm, 'same'); continue
        try:
            u, v = dict(walk(json.loads(x))), dict(walk(json.loads(y)))
        except ValueError:
            print(s, arm, 'binary, differs,', len(x), len(y), 'bytes'); continue
        d = sorted({k for k in set(u) | set(v) if u.get(k) != v.get(k)}, key=str)
        names = sorted({next((str(q) for q in k if str(q).startswith('label')), '/'.join(map(str, k))) for k in d})
        print(s, arm, len(d), 'values differ:', names[:40])
