"""tau3.py <seed>: the N6 axes and scores of the two computations side by side, on d.window() itself in float64 (nothing of makeup41 in it)."""
import sys
from pathlib import Path
from types import ModuleType, SimpleNamespace as NS
Q = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Q / 'rehearsal'))
import makeup41 as M
import numpy as np
from fit29 import main, independent, cl298_core, cl259_core, items18_k31
d, seed = M.d, int(sys.argv[1])
large = int(sys.argv[2]) if len(sys.argv) > 2 else 2
text = Path(independent.__file__).read_text('utf-8')
for a, b in (("coeff[b]=(axis,np.median(length(rt)))", "coeff[b]=(axis,np.median(length(rt)));DUMP['axis'][tuple(sorted(K)),int(b)]=(axis,rt)"),
             ("score[i]=abs(proj)\n", "score[i]=abs(proj);DUMP['score'][outer,a,int(i)]=abs(proj)\n")):
    assert text.count(a) == 1
    text = text.replace(a, b)
copy = ModuleType('independent_dump')
copy.DUMP = DUMP = dict(axis={}, score={})
exec(compile(text, 'independent_dump', 'exec'), copy.__dict__)
rows = [d.window(seed, i, large, True) for i in range(d.n)]
fits, order, inner = [], [], []
fit_, corr_ = cl259_core.n6_fit, cl259_core.n6_inner
cl259_core.n6_fit = lambda r, s: fits.append((fit_(r, s), np.array(r), np.array(s))) or fits[-1][0]
def second():
    for m, a, y, cv, o in rows:
        L = len(m.outs)
        common, ctx = main.features.history_columns(m.history, d.occupied(m) + L, L)
        yield m, a, [0.] * 18 if ctx is None else ctx, common[4], y
def compare(observed, reference, eps):
    for arm, key in [('N6', 'N6|F0')]:
        for a in range(5):
            h, v = observed.per_fold[key][a]['chosen'], reference['parameters'][arm, a]
            print(arm, a, {k: h[k] for k in ('alpha', 'p', 'grid', 'tau', 'U')}, v)
independent.fit_view, independent.compare_fold = copy.fit_view, compare
try:
    main.summarize_one('MTR', seed, d.ids, list(range(d.n)), rows, (8., 15.), (np.arange(1, 10) * .5, np.full((10, 30, 2), .007)), d.draws, second(), (1e-8, 1e-9))
except Exception as e:
    print('end', type(e).__name__)
from itertools import combinations
keys = [()] + [(a,) for a in range(5)] + list(combinations(range(5), 2))
print('fits', len(fits), 'keys', len(keys))
bad = 0
for (K, b), (axis, rt) in sorted(DUMP['axis'].items()):
    if len(K) != 2: continue
    best = min((float(np.abs(np.abs((f[b][0] * axis).sum()) - np.abs((axis * axis).sum()))), j) for j, (f, r, s) in enumerate(fits) if b in f and (s == b).sum() == len(rt) and np.allclose(r[s == b], rt))[:2] if any(b in f and (s == b).sum() == len(rt) and np.allclose(r[s == b], rt) for f, r, s in fits) else None
    sv = np.linalg.svd(rt.reshape(len(rt), 60), compute_uv=False)
    if best is None or best[0] > 1e-9:
        bad += 1
        print('axis differs', K, 'band', b, 'rows', len(rt), 'match', best, 'singular values', sv[:3], 'x sum', axis[:, 0].sum())
print('axes compared', len(DUMP['axis']), 'different', bad)
