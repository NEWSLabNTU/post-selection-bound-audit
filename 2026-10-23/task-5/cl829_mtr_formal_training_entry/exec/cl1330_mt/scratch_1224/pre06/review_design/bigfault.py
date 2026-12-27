"""big.py with one part broken. Usage: bigfault.py <out.jsonl> <copies> <most> <design> <fault> [...]"""
import json, sys, time
import numpy as np
import big, lab
from lab import try53, X, NS
from fit29 import cl244_core as Q

D = big.grow(try53.load(str(lab.K / 'cut400.npz')), int(sys.argv[2]), int(sys.argv[3]))
Ridge = Q.Ridge
text = sys.argv[4]
name, axis, metres, a, b, items, *of = text.split(',')
y, e, A, B, place = try53.truth(D, name, axis, float(metres), float(a), float(b), items, *of)
for fault in sys.argv[5:]:
    t = time.time()
    Q.Ridge = Ridge
    if fault == 'ridge_sees_the_test_folds':               # every fit on all windows; the residual of a window outside the training folds still from its own exclusion set
        E = {}
        allX = D.X[D.L >= 1]
        class Leak(Ridge):
            pass
        real = X.score_ext
        F, z = lab.broken(D, y, 'none')
        # allowed[K] enters through np.isin(fold, K) only in score_ext; emulate by giving Ridge all rows of the residual of the same K
        import inspect, types
        src = inspect.getsource(X.score_ext).replace("m = allowed[K] & repl\n            fits", "m = repl\n            fits")
        assert src != inspect.getsource(X.score_ext)
        ns = dict(X.__dict__); exec(compile(src, 'leak', 'exec'), ns)
        ns['pass2_window'] = X.pass2_window
        def f_(*p, **k): return ns['score_ext'](*p, **k)
        X.score_ext = f_
        f = try53.fit(F, z); X.score_ext = real
    else:
        F, z = lab.broken(D, y, fault)
        f = try53.fit(F, z)
    n6, s, c0 = f.totals['N6|F0'], f.totals['S|F0'], f.baseline
    r = dict(truth=text, fault=fault, W4=big.band(n6 - c0), W2=big.band(s - n6), W1=big.band(s - c0), C=float(c0.mean()), acted=[int(f.acted['N6|F0'].sum()), int(f.acted['S|F0'].sum())])
    with open(sys.argv[1], 'a') as g: g.write(json.dumps(r) + '\n')
    g3 = lambda v: '%7.3f [%7.3f %7.3f]' % tuple(v)
    print('%-26s %-28s W4 %s W2 %s W1 %s C %.2f acted %s %ds' % (text, fault, g3(r['W4']), g3(r['W2']), g3(r['W1']), r['C'], r['acted'], time.time() - t), flush=True)
