"""Every reason executed29 can give, and every category the four analyses can give, against SHAPES38.txt."""
from common import *
import re, ast
import fit29.executed29 as X
tree = ast.parse(Path(X.__file__).read_text('utf-8')); words = {'identity'}
for q in ast.walk(tree):
    if isinstance(q, ast.Call) and getattr(q.func, 'id', '') in ('need', 'flags', 'vector'):
        words |= {a.value for a in q.args if isinstance(a, ast.Constant) and isinstance(a.value, str)}
h = json.loads((S / 's06/F_product').read_bytes().split(b'\n', 1)[0])
print('executed absent, refused:', sorted(w for w in words if K.unknown('F_product', dict(h, executed={'absent': w}))), 'of', len(words))
case('executed share absent: independent W2', 's06', F_product=head(lambda x: x.update(executed={'absent': 'independent W2'})))
case('executed share absent: executed N6 share', 's06', F_product=head(lambda x: x.update(executed={'absent': 'executed N6 share'})))
# the registered function itself: a second computation that differs from the first in the sum but not in any window is not possible
n = 5858; r = np.random.default_rng(1); w1 = r.normal(size=n) * 5e3; a = r.random(n) < .3; w1[~a] = 0; w4 = r.normal(size=n) * 5e3
for off in (0., .99e-8, 1.2e-8):
    e = dict(W1=w1 + 0, W4=w4 + off, W2=(w1 - w4) + off)
    try: print('second computation off by', off, {k: v for k, v in X.seed(w1, w4, w1 - w4, a, np.where(a, 3, -1).tolist(), [2] * n, e, int(a.sum()), 1e-8).items() if k in ('acted', 'empty', 'windows')})
    except X.CAUGHT as z: print('second computation off by', off, 'absent:', z)
