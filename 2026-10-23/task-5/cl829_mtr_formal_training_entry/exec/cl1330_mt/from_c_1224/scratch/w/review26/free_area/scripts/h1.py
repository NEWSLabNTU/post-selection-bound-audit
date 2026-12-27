"""prelabel41.run() in process, with known disturbances of the second fit / of the features. h1.py <case> <seed> <new folder>"""
import json, sys, io, contextlib
from pathlib import Path
import numpy as np
A = Path(__file__).resolve().parents[1]
case, seed, out = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3]).resolve()
sys.path[:0] = [str(A / 'pkg/rehearsal'), str(A / 'pkg/code')]
import free41, parent41, prelabel41
from fit29 import independent, main
DATA = A.parents[1] / 'run41/v2/varied_ppp'
out.mkdir(parents=True)
rel_path, pin = free41.issue(out, DATA)
rel = parent41.c.release(str(rel_path), pin)
r = parent41.prepare(rel, rel_path)
fit_view, rebuild = independent.fit_view, independent.rebuild
def view(*a, **k):
    z = fit_view(*a, **k)
    if case == 'small':
        z['C'][3] += 2e-9; z['W2'][7] -= 3e-9; z['W4'][5] += 5e-9; z['W1'][1] += 6e-9
        for (arm, a_), v in list(z['parameters'].items()):
            if arm == 'S' and np.isfinite(v[3]):
                z['parameters'][arm, a_] = (*v[:3], v[3] + 4e-9); print('moved', arm, a_); break
    if case == 'large':
        z['W1'][4] += 5e-8
    if case == 'inf':
        z['parameters']['N6', 1] = (*z['parameters']['N6', 1][:3], float('inf') if np.isfinite(z['parameters']['N6', 1][3]) else 1.)
    if case == 'choice':
        z['choice'][2] += 1
    return z
independent.fit_view = view
n = [0]
def reb(*a):
    o = rebuild(*a); n[0] += 1
    if case == 'feature_small' and n[0] == 9: o[1][22] += 5e-12
    if case == 'feature_large' and n[0] == 9: o[1][22] += 5e-10
    return o
independent.rebuild = reb
before = {k: getattr(independent, k) for k in ('review', 'rebuild', 'compare_fold')}
try:
    prelabel41.run(rel, seed)
except Exception as e:
    print('raised', type(e).__name__, str(e)[:100])
print('restored', all(getattr(independent, k) is v for k, v in before.items()))
p = r.path('PRELABEL', seed)
print('receipt', p.exists())
if p.exists():
    x = json.loads(p.read_bytes()); print({k: x[k] for k in ('apart_mm', 'apart_feature', 'below_a_hundredth', 'unequal', 'S0_F_to_C_mm')}); print(sorted(x))
