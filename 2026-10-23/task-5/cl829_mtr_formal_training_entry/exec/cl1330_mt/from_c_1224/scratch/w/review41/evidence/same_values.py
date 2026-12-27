"""Records completed by finish() against those of the undisturbed run: the same but for the name in the header. Reads only."""
import json, re, sys
from pathlib import Path
V = Path(sys.argv[1])
def last(run, seed):
    x = json.loads((V / run / 'root/admin' / ('HANDED_%s.json' % seed)).read_bytes())
    out = {}
    for f in x['folders']:
        f = Path(str(f))
        for p in f.iterdir():
            m = re.fullmatch(r'(F|C|(?:F|C)_[a-z]+)(?:_(\d+))?', p.name)
            if m and int(m[2] or 1) >= out.get(m[1], (0,))[0]:
                out[m[1]] = int(m[2] or 1), p
    return out
for run in sys.argv[2:]:
    for s in ('20261006', '20261007', '20261008'):
        a, b = last('plain_02', s), last(run, s)
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                print(run, s, k, 'only in one'); continue
            x, y = a[k][1].read_bytes(), b[k][1].read_bytes()
            if x == y: continue
            (h, _, u), (g, _, v) = x.partition(b'\n'), y.partition(b'\n')
            h, g = json.loads(h), json.loads(g)
            n = (h.pop('arm'), g.pop('arm'))
            print(run, s, n, 'same but for the name:', u == v and h == g)
print('done')
