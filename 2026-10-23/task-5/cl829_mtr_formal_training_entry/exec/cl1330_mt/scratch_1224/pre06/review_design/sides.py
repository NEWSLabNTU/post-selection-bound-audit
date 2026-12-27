"""How alike are the side of A and the side of B, by name; and how well is a side told by the ridge of the fit from the 36 columns alone (400 windows, five folds)."""
import numpy as np, lab
from lab import try53, truths53
from fit29 import cl244_core as Q
D = try53.load(str(lab.K / 'cut400.npz')); can = D.L >= 1
c, hit = [], []
for k in range(400):
    a, b = truths53.sides('n%d|A' % k, D.X, D.v, can)[can], truths53.sides('n%d|B' % k, D.X, D.v, can)[can]
    c.append(np.mean(a * b))
    if k < 60:
        p = np.empty(len(a)); f = D.fold[can]
        for g in range(5): p[f == g] = Q.Ridge(D.X[can][f != g], a[f != g][:, None], 10.).predict(D.X[can][f == g])[:, 0]
        hit.append(np.mean(np.sign(p) == a))
c = np.array(c)
print('mean of side A times side B over 400 names: sd %.3f, |.| above 0.2 in %.0f %%, above 0.3 in %.0f %%' % (c.std(), 100 * np.mean(abs(c) > .2), 100 * np.mean(abs(c) > .3)))
print('side told right from the 36 columns outside the training folds: mean %.2f, 5 and 95 %% %.2f %.2f' % (np.mean(hit), *np.quantile(hit, (.05, .95))))
print('t1:', np.mean(truths53.sides('t1|A', D.X, D.v, can)[can] * truths53.sides('t1|B', D.X, D.v, can)[can]), 'cal1:', np.mean(truths53.sides('cal1|A', D.X, D.v, can)[can] * truths53.sides('cal1|B', D.X, D.v, can)[can]))
print('speed is column 20 of X to the bit:', np.array_equal(D.X[:, 20], D.v), '| L is column 19 times 100:', np.allclose(D.X[:, 19] * 100, D.L))
