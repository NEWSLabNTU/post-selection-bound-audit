"""A stand-in of the real size: the 400 kept windows taken <copies> times under new names (new noise, new folds), menus cut to at most <most> replacements before the truth is made.
Bands by the normal approximation, mean +- 1.96 sd/sqrt(n). Usage: big.py <out.jsonl> <copies> <most, 0 = S is not scored> <design;design;...>"""
import json, sys, time
from hashlib import sha256
import numpy as np
import lab
from lab import try53, X, NS, K9, C
from fit29 import features
import math

def grow(D, copies, most):
    r = np.random.default_rng(1)
    ix = np.tile(np.arange(D.n), copies)
    ids = ['%s-%d' % (D.ids[i], k // D.n) for k, i in enumerate(ix)]
    Y = []
    for i in ix:
        m = D.menus[i]
        if most and len(m) > most: m = m[np.sort(r.choice(len(m), most, replace=False))]
        Y.append(np.concatenate([D.S0[i][None], m if most else m[:200]]))
    return NS(ids=ids, lex=np.arange(len(ix)), L=D.L[ix], v=D.v[ix], X=D.X[ix], M6=D.M6[ix], k0=D.k0[ix], Y=Y, n=len(ix), S0=D.S0[ix], menus=[y[1:] for y in Y], index='', fold=np.array([features.scenario_fold(k) for k in ids]))

def band(x): m, s = x.mean(), 1.96 * x.std() / math.sqrt(len(x)); return float(m), float(m - s), float(m + s)

if __name__ == '__main__':
    t0 = time.time()
    copies, most = int(sys.argv[2]), int(sys.argv[3])
    D = grow(try53.load(str(lab.K / 'cut400.npz')), copies, most)
    if not most: X.pass2_window = lab.nothing
    fits = []
    keep = K9.n6_fit
    def seen(r, s):
        o = keep(r, s); fits.append(o); return o
    K9.n6_fit = seen
    for text in sys.argv[4].split(';'):
        t = time.time(); fits.clear()
        name, axis, metres, a, b, items, *of = text.split(',')
        y, e, A, B, place = try53.truth(D, name, axis, float(metres), float(a), float(b), items, *of)
        f = try53.fit(D, y); n6, s, c0 = f.totals['N6|F0'], f.totals['S|F0'], f.baseline
        share = [float((w[:, 0] ** 2).sum() / (w ** 2).sum()) for o in fits for w, _ in o.values()]
        r = dict(truth=text, n=D.n, can=int((D.L >= 1).sum()), W4=band(n6 - c0), W2=band(s - n6) if most else None, W1=band(s - c0) if most else None, C=float(c0.mean()), S0=float(try53.ade(D.S0 - y).mean()), noise=float(np.median(try53.ade(e))),
                 B=float(np.median(try53.ade(B[D.L >= 1]))), acted=[int(f.acted['N6|F0'].sum()), int(f.acted['S|F0'].sum())], xshare=[float(q) for q in np.quantile(share, (.05, .5, .95))], s=round(time.time() - t))
        with open(sys.argv[1], 'a') as g: g.write(json.dumps(r) + '\n')
        g3 = lambda v: '%7.3f [%7.3f %7.3f]' % tuple(v) if v else '-'
        print('%-30s W4 %s W2 %s W1 %s C %6.2f S0 %.0f noise %.0f B %.0f acted %s xshare %s %ds' % (text, g3(r['W4']), g3(r['W2']), g3(r['W1']), r['C'], r['S0'], r['noise'], r['B'], r['acted'], np.round(r['xshare'], 2), r['s']), flush=True)
    print('total %.0f s, n %d' % (time.time() - t0, D.n))
