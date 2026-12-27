"""Finding 1, two points left by v1_donor_info.py, on the same made-up run.
E  rank of the derivative of the journal numbers to the truth in every replaceable window (60 = the journal fixes the truth locally, so F_gain adds nothing about it)
F  the donor window with five neighbours: many directions, the second truth taken as far as the journal numbers allow; which places of F_pick change
Reads only the made-up data and run named in the task. Writes nothing."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v1_donor_info as V                                # runs A to D once more

ranks = []
for i, (m, raw, o) in enumerate(zip(V.ms, V.D.shards(V.L['F']), V.D.shards(V.L['O']))):
    if not m.outs:
        continue
    a = V.native.decode('MTR', m.slots, m.outs, m.physical, raw)
    order = o['traj'][np.arange(len(o['probs'])), o['probs'].argmax(1)].astype(float)
    V.keep[i] = (a, order, V.D.cv(m, V.rule), 31)
    A = np.nan_to_num(V.derivative(i, V.y[i]), nan=0.)   # a path that touches the truth in a frame has no direction there
    s = np.linalg.svd(A, compute_uv=False)
    ranks.append((int(np.linalg.matrix_rank(A)), float(s[-1] / s[0])))
    V.keep[i] = None
print('E  replaceable windows', len(ranks), '| ranks', sorted({r for r, _ in ranks}), '| smallest ratio of the singular values %.1e' % min(x for _, x in ranks))

i = next(x[3] for x in V.table if x[0] == 5)
want, changed, far = V.numbers(i, V.y[i]), set(), 0.
for seed in range(12):
    rng, t = np.random.default_rng(100 + seed), V.y[i].copy()
    way = rng.normal(size=60)
    for _ in range(400):
        A = V.derivative(i, t)
        d = way - np.linalg.pinv(A) @ (A @ way)
        for step in (.02, .005, .001):
            u = t + step * (d / np.linalg.norm(d)).reshape(30, 2)
            for _ in range(8):
                u = u - (np.linalg.pinv(V.derivative(i, u)) @ (V.numbers(i, u) - want)).reshape(30, 2)
            if abs(V.numbers(i, u) - want).max() < 1e-8:
                break
        else:
            break
        t = u
    far = max(far, float(np.linalg.norm(t - V.y[i], axis=1).mean()))
    truth = V.y.copy()
    truth[i] = t
    after, other = V.picks(truth)
    where = np.argwhere(other['pick'] != V.mine['pick'])
    assert after[1] == V.base[1] and all(V.base[1][w][d] == i for w, d in where)
    changed |= {tuple(map(int, x)) for x in where}
print('F  window with five neighbours: twelve other truths with the same journal numbers (1e-8 mm), up to %.3f m away on average; places of F_pick that tell some of them from the first: %d of %d draws'
      % (far, len(changed), len(V.drawn[i])))
