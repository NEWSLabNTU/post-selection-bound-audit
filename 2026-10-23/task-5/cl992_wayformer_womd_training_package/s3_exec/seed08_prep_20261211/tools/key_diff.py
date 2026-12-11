# Seed-08 preparation (2026-12-11): per-key difference of two JSON files, flattened to dotted paths
# (list items as [i]).  Prints "SAME n" then one line per differing path: path | A value | B value.
# usage: python -I -B key_diff.py A.json B.json
import json, sys


def flat(x, p, out):
    if isinstance(x, dict):
        for k in sorted(x):
            flat(x[k], '%s.%s' % (p, k) if p else k, out)
        if not x:
            out[p] = {}
    elif isinstance(x, list) and x and any(isinstance(v, (dict, list)) for v in x):
        for i, v in enumerate(x):
            flat(v, '%s[%d]' % (p, i), out)
    else:
        out[p] = x


a, b = {}, {}
flat(json.load(open(sys.argv[1], encoding='utf-8')), '', a)
flat(json.load(open(sys.argv[2], encoding='utf-8')), '', b)
keys = sorted(set(a) | set(b))
same = [k for k in keys if k in a and k in b and a[k] == b[k]]
print('A', sys.argv[1]); print('B', sys.argv[2])
print('PATHS', len(keys), 'SAME', len(same), 'DIFFERENT', len(keys) - len(same))
M = object()
for k in keys:
    va, vb = a.get(k, M), b.get(k, M)
    if va != vb:
        f = lambda v: '<absent>' if v is M else json.dumps(v, ensure_ascii=False)
        print('%s | %s | %s' % (k, f(va), f(vb)))
