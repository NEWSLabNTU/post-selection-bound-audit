"""How far apart can the two calculations of W3 lie by rounding alone? The formula of cl244_core.corr_gain with analysis_core.CorrectionTable against the
one of independent.check_train, on 5,858 windows with errors of the size given."""
import sys
from pathlib import Path
import numpy as np
pkg = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(pkg / 'code')]
from fit29 import independent, analysis_core, cl244_core as Q
for size in (1., 30., 300., 3000.):
    worst = 0.
    for k in range(5):
        g = np.random.default_rng(k); n = 5858
        cut = np.sort(g.uniform(.5, 30, 9)); med = np.cumsum(g.normal(size=(10, 30, 2)) * .1, 1)
        v = np.where(g.random(n) < .2, g.random(n) * .5, g.gamma(2, 4, n)); v[:9] = cut
        Y = np.cumsum(g.normal(size=(n, 30, 2)), 1) * 10; y = Y - np.cumsum(g.standard_t(3, (n, 30, 2)), 1) * size / 30
        E = Y - y
        own = Q.corr_gain(E, analysis_core.CorrectionTable(cut, med)(v))
        est = independent.check_train([str(i) for i in range(n)], (cut, med), v.tolist(), Y, y, own, 1e-8)
        worst = max(worst, float(abs(own - est).max()))
    print('errors up to %.0f m: largest distance of W3 %.2e mm; the receipt would have to miss more than 1e-9' % (np.linalg.norm(E, axis=-1).max(), worst))
