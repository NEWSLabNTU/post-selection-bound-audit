"""Does the shortened fit of try53.py give what the fit of the read gives? native.fit_seed itself, all arms, S_donor and N6-1se, on the same rows and the same made-up truth; W4, W2
and W1 of every window must be equal to the last bit. The gate and item 12a, which come before and after the fit, are taken out (they need rows this file does not have).
Usage: same53.py <kept.npz> <truth as for try53.py fit>"""
import sys
from types import SimpleNamespace as NS

import numpy as np

import try53
from fit29 import main, native

D = try53.load(sys.argv[1])
name, axis, metres, size_a, push_b, items, *of = sys.argv[2].split(',')
y = try53.truth(D, name, axis, float(metres), float(size_a), float(push_b), items, *of)[0]
short = None
lib = main.library()
lib.items = NS(cl197_bootstrap=lambda *a: None, usability_gate=lambda s: {'pass': True})
native.placebo = lambda *a: None
rows = [NS(key=k, lex=int(D.lex[i]), L=int(D.L[i]), v=D.v[i], X=D.X[i], kind=np.r_[0, np.full(len(D.Y[i]) - 1, 2)], Y=D.Y[i], M6=D.M6[i], k0=int(D.k0[i]), y=y[i], base=None) for i, k in enumerate(D.ids)]
z = native.fit_seed(lib, rows, None, np.zeros((20000, D.n), np.int16), 20261006)
f = try53.fit(D, y)
got = dict(W4=f.totals['N6|F0'] - f.baseline, W2=f.totals['S|F0'] - f.totals['N6|F0'], W1=f.totals['S|F0'] - f.baseline)
same = {k: bool(np.array_equal(getattr(z, k), v)) for k, v in got.items()}
same.update(choice=bool(np.array_equal(z.fit.s_choice, f.s_choice)), arms_of_the_read=len(z.fit.totals), acted=int(f.acted['S|F0'].sum()), W2_not_all_zero=bool(got['W2'].any()), W4_not_all_zero=bool(got['W4'].any()))
print('SAME', same)
sys.exit(0 if all(v for v in same.values()) else 1)
