"""Is the distance 0 of the gains real? The two formulas on one window, term by term, and on numbers that are not on a grid."""
import sys
from pathlib import Path
import numpy as np
sys.path[:0] = [str(Path(sys.argv[1]) / 'rehearsal'), str(Path(sys.argv[1]) / 'code')]
import direct41 as D, check_records42 as K
from fit29 import cl240_core as C
parts = D.made(sys.argv[2]); seed = 20261006
L, s = parts['ledgers'][str(seed)], parts['labels']['seeds'][str(seed)]
z = D.opened(s['truth']['path'], s['truth']['sha256']); y = z['y'].astype(float)
raw = next(D.shards(L['F'])); q = raw['traj'][np.arange(len(raw['probs'])), raw['probs'].argmax(1)].astype(float)
grid = lambda x: next((k for k in range(0, 60) if np.array_equal(np.round(x * 2. ** k), x * 2. ** k)), None)
print('truth on a grid of 2^-k, k =', grid(y[0]), '| forecasts k =', grid(q))
r = np.random.default_rng(1)
for name, Y, t in (('made-up window', q, y[0]), ('numbers off the grid', q + r.normal(size=q.shape), y[0] + r.normal(size=(30, 2)))):
    c = r.normal(size=(30, 2)) * .3
    a = C.gains(Y, 0, Y[0] - ((Y[0] - t) - c))
    d = Y - c - t; b = 1000 * np.hypot(d[..., 0], d[..., 1]).sum(-1) / 30; b = b[0] - b
    print(name, 'largest distance %.2e mm, equal bits in %d of %d' % (np.abs(a - b).max(), (a == b).sum(), len(a)))
x = K.record(Path(sys.argv[3]).read_bytes())[1]['gain']
print('stored gains: first five', x[:5].tolist(), '| zeros', int((x == 0).sum()), 'of', len(x))
