"""Review of the design of truths53.py: the quick fit of try53.py on the 400 kept windows, with one part of the pipeline broken at a time. Nothing outside this folder is written.
Usage: lab.py <out.jsonl> <design as try53> <fault>[+quick] [...]    quick: S is not scored (N6 only)"""
import json, sys, time
from pathlib import Path
import numpy as np
K = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(K / 'kit/rehearsal'), str(K / 'kit/code')]
import common41 as c, truths53, try53
from fit29 import analysis_core as AC, cl298_core as X, cl259_core as K9, cl240_core as C, cl243_core as P, joint
from types import SimpleNamespace as NS

KEEP = dict(n6=K9.n6_corr, stack=K9.prior_stack, p2=X.pass2_window, tab=AC.correction_tables, real=X.realize_menu, fit=K9.n6_fit)
DRAWS = c.registered(400)
BOX = {}


def rolled(can, a):
    ix = np.flatnonzero(can); b = list(range(len(can)))
    for i, j in zip(ix, np.roll(ix, -1)): b[i] = int(j)
    return b


def broken(D, y, fault):
    K9.n6_corr, K9.prior_stack, X.pass2_window, AC.correction_tables, X.realize_menu, K9.n6_fit = (KEEP[k] for k in ('n6', 'stack', 'p2', 'tab', 'real', 'fit'))
    BOX['fits'] = []
    def fits(r, s):
        out = KEEP['fit'](r, s); BOX['fits'].append(out); return out
    K9.n6_fit = fits
    D = NS(**vars(D)); can = D.L >= 1; b = rolled(can, None)
    if fault == 'n6_no_sign':
        def f(ip, V, mk, has, kappa):
            cc, a, ok = KEEP['n6'](np.abs(ip), V, mk, has, kappa); return cc, a, ok
        K9.n6_corr = f
    elif fault == 'n6_flipped':
        def f(ip, V, mk, has, kappa):
            cc, a, ok = KEEP['n6'](ip, V, mk, has, kappa); return -cc, a, ok
        K9.n6_corr = f
    elif fault == 's_flipped':
        K9.prior_stack = lambda base, lams: -KEEP['stack'](base, lams)
    elif fault == 'X_next':
        D.X = D.X[b]
    elif fault == 'y_next':
        y = y[np.r_[1:D.n, 0]]
    elif fault == 'menu_next':
        D.Y = [np.concatenate([D.Y[i][:1], D.Y[i][:1] + D.Y[b[i]][1:] - D.Y[b[i]][:1]]) if can[i] else D.Y[i] for i in range(D.n)]
    elif fault == 'menu_reversed_when_realised':
        X.realize_menu = lambda Y, s0, sw, r, a, j: KEEP['real'](np.concatenate([Y[:1], Y[1:][::-1]]), s0, sw, r, a, j)
    elif fault == 'table_fold':
        def t(dev, e, keys, elig, strict):
            z = KEEP['tab'](dev, e, keys, elig, strict); return {k: z[frozenset((q + 1) % 5 for q in k)] for k in keys}
        AC.correction_tables = t
    elif fault not in ('none', 'quick'):
        raise SystemExit(fault)
    return D, y


def nothing(G, k):
    p = len(G['pri_run']); v = (np.full(p, np.nan), np.full(p, -1, np.int64), np.full(p, np.nan)); return k, v, v


def run(D, text, fault, quick):
    t = time.time()
    name, axis, metres, a, b, items, *of = text.split(',')
    base = D
    if fault == 'reader_next':            # the reader gives every replaceable window the forecasts of the next one; the truth is made from what the reader gives
        can = D.L >= 1; j = rolled(can, None); base = NS(**vars(D))
        base.Y = [D.Y[k] for k in j]; base.S0 = D.S0[j]; base.menus = [D.menus[k] for k in j]; base.M6 = D.M6[j]; base.k0 = D.k0[j]
        fault = 'none'
    y, e, A, B, place = try53.truth(base, name, axis, float(metres), float(a), float(b), items, *of)
    F, z = broken(base, y, fault)
    if quick: X.pass2_window = nothing
    f = try53.fit(F, z)
    n6, s, c0 = f.totals['N6|F0'], f.totals['S|F0'], f.baseline
    out = dict(truth=text, fault=sys.argv[0] and fault, W4=joint.band(n6 - c0, DRAWS), W2=joint.band(s - n6, DRAWS), W1=joint.band(s - c0, DRAWS), C=float(c0.mean()),
               acted=[int(f.acted['N6|F0'].sum()), int(f.acted['S|F0'].sum())], s=round(time.time() - t))
    v = [w for o in BOX['fits'] for w, _ in o.values()]
    share = [float((w[:, 0] ** 2).sum() / (w ** 2).sum()) for w in v]
    out['share_of_N6_shape_along_x'] = [float(q) for q in np.quantile(share, (.05, .25, .5, .75, .95))]
    return out


if __name__ == '__main__':
    D = try53.load(str(K / 'cut400.npz'))
    for job in sys.argv[3:]:
        fault, *q = job.split('+')
        for text in sys.argv[2].split(';'):
            r = run(D, text, fault, bool(q)); r['fault'] = job
            with open(sys.argv[1], 'a') as g: g.write(json.dumps(r) + '\n')
            g3 = lambda v: '%8.3f [%8.3f %8.3f]' % tuple(v)
            print('%-32s %-28s W4 %s W2 %s W1 %s C %.2f acted %s x-share %s %ds' % (text, job, g3(r['W4']), g3(r['W2']), g3(r['W1']), r['C'], r['acted'], np.round(r['share_of_N6_shape_along_x'], 2), r['s']), flush=True)
