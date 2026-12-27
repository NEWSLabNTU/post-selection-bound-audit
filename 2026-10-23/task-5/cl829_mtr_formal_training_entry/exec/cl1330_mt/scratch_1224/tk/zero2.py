"""Why are the distances of kept_try49 exactly 0? The C-eval of the fit, its grid, and both formulas with it."""
import sys
from pathlib import Path
import numpy as np
W, DATA, RUN = map(Path, sys.argv[1:4])
sys.path[:0] = [str(W / 'rehearsal'), str(W / 'code')]
import direct41 as D, check_records42 as K
from fit29 import cl298_core, cl240_core as C
out = Path(sys.argv[4]); out.mkdir()
box, right = {}, cl298_core.score_ext
def keeping(*a, **k):
    box['fit'] = right(*a, **k); box['E'] = a[3]; box['acts'] = a[4]; return box['fit']
cl298_core.score_ext = keeping
D.one(str(DATA), str(RUN), str(out / 'again'), 20261006, False)
c = box['fit'].calibration
grid = lambda x: next((k for k in range(0, 80) if np.array_equal(np.round(x * 2. ** k), x * 2. ** k)), None)
parts = D.made(DATA); L, s = parts['ledgers']['20261006'], parts['labels']['seeds']['20261006']
z = D.opened(s['truth']['path'], s['truth']['sha256']); y = z['y'].astype(float)
print('dtype of truth in the file', z['y'].dtype, '| of E', box['E'].dtype, '| of the menu', box['acts'][0]['Y'].dtype, '| of C-eval', c.dtype)
print('grids 2^-k: truth', grid(y), '| E', grid(box['E']), '| menu', grid(np.concatenate([a['Y'].ravel() for a in box['acts'].values()])), '| C-eval', grid(c))
stored = K.record((RUN / 'records_20261006/stage_01/F_gain').read_bytes())[1]
at, worst, same, n = 0, 0, 0, 0
for i, raw in enumerate(D.shards(L['F'])):
    k = int(stored['replacements'][i])
    if not k: continue
    q = raw['traj'][np.arange(len(raw['probs'])), raw['probs'].argmax(1)].astype(float)
    V, g = q[-k:], stored['gain'][at:at + k]; at += k
    f = lambda p: 1000 * np.hypot(*np.moveaxis(p - y[i], -1, 0)).sum(-1) / 30
    own = f(q[0] - c[i]) - f(V - c[i])
    prog = C.gains(box['acts'][i]['Y'], 0, box['acts'][i]['Y'][0] - (box['E'][i] - c[i]))[-k:]
    worst, same, n = max(worst, np.abs(own - g).max()), same + int((own == g).sum()), n + k
    if i < 2: print(i, 'stored', repr(g[:2]), 'own', repr(own[:2]), 'program', repr(prog[:2]))
print('largest distance', worst, '| equal bits', same, 'of', n, '| used', at, 'of', len(stored['gain']))
