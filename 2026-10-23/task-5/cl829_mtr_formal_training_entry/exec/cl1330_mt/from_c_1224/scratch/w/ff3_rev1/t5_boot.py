"""Reviewer's check 5: the 1000 replicates of site 7 and the intervals, from own per-window counts; small raw-ID cells; decode of raw IDs."""
import json, sys
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
sys.path[:0] = [str(F)]
import made32 as d
import numpy as np
from fit29 import native
R = Path(sys.argv[1])
nn = lambda v: np.sqrt((v ** 2).sum(-1))
for tag in ('s06', 's07', 's08'):
    f = R / tag
    seed, large, good, kind = json.loads((f / 'receipts.json').read_bytes())['args']
    pairs = json.loads((f / 'test_only.json').read_bytes())['pairs']
    P = json.loads((f / 'F_projection').read_bytes().split(b'\n', 1)[0])['document']
    Q, U, cast = [], [], []
    for i in range(d.n):
        m, raw, y, cv, _ = d.window(seed, i, large, good == 'good', kind)
        a = native.decode('MTR', m.slots, m.outs, m.physical, raw)
        cast.append((str(raw['traj'].dtype), str(a.q.dtype), np.array_equal(a.q, raw['traj']), np.array_equal(a.k, raw['kept_ids'])))
        k = [j for j, t in enumerate(m.physical) if t[0] != 2]
        q = raw['traj'][k].astype(float)
        J = 1000 * nn(q - y).mean(-1)
        s = [min((J[r, z], z) for z in raw['kept_ids'][j])[1] for r, j in enumerate(k)]
        x = q[np.arange(len(k)), s]
        e = x[0] - y
        l = nn(e)[:, None]
        U.append(np.divide(e, l, out=np.zeros_like(e), where=l > 0))
        Q.append((x, y, J[np.arange(len(k)), s]))
    rows = np.zeros((d.n, 17), int)
    for i, (x, y, J) in enumerate(Q):
        dl = (x - x[0])[1:]; D = (J[0] - J)[1:]
        g = -1000 * (U[i] * dl).sum(-1).mean(-1)
        r, u = nn(x[0] - y), nn(dl)
        with np.errstate(all='ignore'):
            b = 1000 * np.where(r > 0, np.minimum(u ** 2 / (2 * r), 2 * u), 2 * u).mean(-1)
        on = abs(D) > 1
        rows[i, :5] = [((D < -1) & (g < 0)).sum(), (D < -1).sum(), (on & ((g < 0) | (g > b))).sum(), on.sum(), (on & (np.sign(g) == np.sign(D))).sum()]
        if pairs[i]:
            alt = np.stack([-(U[z] * dl).sum(-1).mean(-1) for z in pairs[i]])
            c = [[sum(int((np.sign(v[..., w]) == s).sum()) for v in [val]) for s in (-1, 0, 1)] for val in (g[None], alt) for w in (D > 1, D < -1)]
            rows[i, 5:] = np.ravel(c)
    order = sorted(range(d.n), key=lambda i: d.ids[i].encode())
    G = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261122, 35, 7])))
    out = np.full((1000, 5), np.nan)
    for r in range(1000):
        t = rows[order][G.integers(0, d.n, size=d.n, dtype=np.int64)].sum(0)
        tv = lambda h: abs(h[:3] / h[:3].sum() - h[3:] / h[3:].sum()).sum() / 2
        out[r] = [t[0] / t[1], t[2] / t[3], t[4] / t[3], tv(t[5:11]), tv(t[11:])]
    got = np.array(P['replicates'], float)
    iv = [abs(np.quantile(out[:, j], [.025, .975]) - P['intervals'][k]['interval']).max() for j, k in enumerate(('L', 'K', 'p', 'TV_own', 'TV_donor'))]
    print(tag, 'largest replicate difference', abs(out - got).max(), 'intervals', max(iv), '| decode', set(cast))
