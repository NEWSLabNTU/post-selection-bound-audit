"""Own check of the findings on the design. Fit = try53.fit, unchanged. Bands: joint.band on the registered draws for the 400 rows; for the enlarged set mean +- 1.96 sd/sqrt(n).
Usage: mine.py <out.jsonl> <copies, 1 = the 400 rows as they are> <most replacements, 0 = all> <fault> <design> [...]"""
import json, math, sys, time
from pathlib import Path
from types import SimpleNamespace as NS
K = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(K / 'kit/rehearsal'), str(K / 'kit/code')]
import numpy as np
import common41, truths53, try53
from fit29 import analysis_core as AC, cl298_core as X, cl259_core as K9, features, joint

out, copies, most, fault = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
D = try53.load(str(K / 'cut400.npz'))
if copies > 1:
    g = np.random.default_rng(77)
    ix = np.repeat(np.arange(D.n), copies)
    ids = ['rfd%05d' % i for i in range(len(ix))]
    menus = []
    for i in ix:
        m = D.menus[i]
        menus.append(m[np.sort(g.permutation(len(m))[:most])] if most and len(m) > most else m)
    D = NS(ids=ids, lex=np.arange(len(ix)), L=D.L[ix], v=D.v[ix], X=D.X[ix], M6=D.M6[ix], k0=D.k0[ix], S0=D.S0[ix], menus=menus, Y=[np.concatenate([D.S0[i][None], m]) for i, m in zip(ix, menus)],
           n=len(ix), index='', fold=np.array([features.scenario_fold(k) for k in ids]))
can = np.flatnonzero(D.L >= 1)
nxt = np.arange(D.n); nxt[can] = np.roll(can, -1)
M = common41.registered(D.n) if copies == 1 else None

def band(x):
    if M is not None: return [float(v) for v in joint.band(x, M)]
    s = 1.96 * x.std() / math.sqrt(len(x)); return [float(x.mean()), float(x.mean() - s), float(x.mean() + s)]

tables, shapes = AC.correction_tables, []
nf = K9.n6_fit
def seen(r, s):
    o = nf(r, s); shapes.extend((v[:, 0] ** 2).sum() / (v ** 2).sum() for v, _ in o.values()); return o
K9.n6_fit = seen
if fault == 'table_fold':
    AC.correction_tables = lambda dev, e, keys, elig, strict: (lambda z: {k: z[frozenset((q + 1) % 5 for q in k)] for k in keys})(tables(dev, e, keys, elig, strict))
if fault == 'no_S':
    X.pass2_window = lambda G, k: (k, *[(np.full(len(G['pri_run']), np.nan), np.full(len(G['pri_run']), -1), np.full(len(G['pri_run']), np.nan))] * 2)
for text in sys.argv[5:]:
    t = time.time(); shapes.clear()
    name, axis, metres, a, b, items, *of = text.split(',')
    B0 = NS(**vars(D))
    if fault == 'reader_next':     # the reader gives the wrong forecasts; the truth is made from them
        B0.S0, B0.menus, B0.Y, B0.M6, B0.k0 = D.S0[nxt], [D.menus[k] for k in nxt], [D.Y[k] for k in nxt], D.M6[nxt], D.k0[nxt]
    y, e, A, B, place = try53.truth(B0, name, axis, float(metres), float(a), float(b), items, *of)
    F = B0
    if fault == 'menu_next':       # the right S0, the displacements of the next window's menu; the truth was made with the right menu
        F = NS(**vars(B0)); F.Y = [np.concatenate([B0.Y[i][:1], B0.S0[i] + B0.menus[nxt[i]] - B0.S0[nxt[i]]]) if D.L[i] >= 1 else B0.Y[i] for i in range(D.n)]
    f = try53.fit(F, y); n6, s, c0 = f.totals['N6|F0'], f.totals['S|F0'], f.baseline
    r = dict(truth=text, fault=fault, n=D.n, most=most, W4=band(n6 - c0), W2=band(s - n6), W1=band(s - c0), acted=[int(f.acted['N6|F0'].sum()), int(f.acted['S|F0'].sum())],
             noise=float(np.median(try53.ade(e))), B=float(np.median(try53.ade(B[can]))), share_x=[float(q) for q in np.quantile(shapes, (.05, .5, .95))], s=round(time.time() - t))
    with open(out, 'a') as h: h.write(json.dumps(r) + '\n')
    p = lambda v: '%7.3f [%7.3f %7.3f]' % tuple(v)
    print('%-28s %-11s W4 %s W2 %s W1 %s acted %s noise %.0f B %.0f x-share %s %ds' % (text, fault, p(r['W4']), p(r['W2']), p(r['W1']), r['acted'], r['noise'], r['B'], np.round(r['share_x'], 2), r['s']), flush=True)
