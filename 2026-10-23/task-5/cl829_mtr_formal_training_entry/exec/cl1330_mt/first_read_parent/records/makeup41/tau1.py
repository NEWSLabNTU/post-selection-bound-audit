"""tau1.py <seed> [kinds ...]: how far the two computations of the registered fit are apart on the made-up windows, for four versions of the inputs:
as written; without the changed masks; with the made stage; exactly d.window() in float64."""
import sys
from collections import Counter
from pathlib import Path
Q = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Q / 'rehearsal'))
import makeup41 as M
import numpy as np
from types import SimpleNamespace as NS
from fit29 import main, independent, items18_k31
print('fit29 from', {Path(m.__file__).parent.parent.name for k, m in sys.modules.items() if k.startswith('fit29.')})
d, seed, kinds = M.d, int(sys.argv[1]), tuple(sys.argv[2:])
made = M.Made(kinds)
table = (np.arange(1, 10) * .5, np.full((10, 30, 2), .007))


def run(name, rows, cuts):
    seen, right = [], independent.compare_fold
    def compare(observed, reference, eps):
        for arm, key in [('N6', 'N6|F0'), ('S', 'S|F0')]:
            for a in range(5):
                h, v = observed.per_fold[key][a]['chosen'], reference['parameters'][arm, a]
                same = (h['alpha'], h['p' if arm == 'N6' else 'lam'], h['grid']) == v[:3]
                seen.append((arm, a, same, 0. if h['tau'] == v[3] else abs(h['tau'] - v[3]), h['tau']))
        u = observed.totals
        far = max(float(np.abs(x - reference[k]).max()) for k, x in (('C', observed.baseline), ('W4', u['N6|F0'] - observed.baseline), ('W1', u['S|F0'] - observed.baseline)))
        seen.append(('values', far))
        right(observed, reference, eps)
    independent.compare_fold = compare
    def second():
        for m, a, y, cv, o in rows:
            L = len(m.outs)
            common, ctx = main.features.history_columns(m.history, d.occupied(m) + L, L)
            yield m, a, [0.] * 18 if ctx is None else ctx, common[4], y
    try:
        main.summarize_one('MTR', seed, d.ids, [m.superset_index for m, *_ in rows], rows, cuts, table, d.draws, second(), (1e-8, 1e-9))
        end = 'taken at 1e-8'
    except Exception as e:
        end = 'refused at 1e-8 ' + type(e).__name__
    independent.compare_fold = right
    print('%-34s %s | same choices %s | largest tau difference %.3g mm | largest value difference %.3g mm' % (name, end, [x[2] for x in seen[:10]].count(True), max(x[3] for x in seen[:10]), seen[-1][1]))
    for x in seen[:10]:
        if x[3] > 1e-9: print('       ', x)


cuts = items18_k31.history_tertile_cuts([f.stage for f in made.fixed])
base = [(r.m, r.F, r.y, r.cv, r.order) for r in made.rows(seed)]
run('as written', base, cuts)
def with_(m, **k): return NS(**dict(vars(m), **k))
def masks(m):
    s = np.ones((32, 21), bool); s[0] = m.history['s0_obj_trajs_mask'][0]
    return with_(m, history=dict(m.history, s0_obj_trajs_mask=s))
run('neighbour masks all true, as made', [(masks(m), *r) for m, *r in base], cuts)
if not kinds:
    plain = [d.window(seed, i, 2, True) for i in range(d.n)]
    run('d.window() itself, float64', plain, (8., 15.))
