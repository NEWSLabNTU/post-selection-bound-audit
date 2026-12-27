"""1. Can the reader of the records see which windows acted? 2. The one byte hit in F of seed 08. 3. Registered files counted.
4. For weight only: do the registered ADE columns of the F journal alone already give back the future path of a window?"""
import json, math, sys
from pathlib import Path
HERE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
FF6 = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff6')
sys.path.insert(0, str(HERE))
import made35 as d
import numpy as np
import projection33
from d_tools import journal, record

for f in ('s06', 's07', 's08'):
    t = json.loads((FF6 / f / 'test_only.json').read_text('utf-8'))
    h, v = record(FF6 / f / 'F_statistics')
    print(f, 'N6 acted read from |N6 total - baseline| > 0:', np.array_equal(v['N6|F0'] != v['baseline'], np.array(t['acted']['N6'])),
          '| S acted read from S_choice >= 0:', np.array_equal(v['S_choice'] >= 0, np.array(t['acted']['S'])))
print('registered files checked by ready():', len({**projection33.PB.package_files(), **projection33.HELPERS}))
from d_hits import where
print('the hit in F of seed 08 (file offset, value, nearest FDE, on an 8-byte place of an array?):', where)

h, rows = journal(FF6 / 's06/F')
for i in (15, 24):
    m, raw, y, _, _ = d.window(d.SEEDS[0], i, 6, True, 'raw')
    r, x, o = rows[i]
    q, p = raw['traj'].astype(float), raw['probs']
    top = q[np.arange(len(q)), p.argmax(1)]
    S = np.concatenate([top, raw['traj'][1:32, 0].astype(float)])            # known forecasts; O runs of the made-up set are q[1:32, 0]
    goal = np.concatenate([x[:, 0], o[:, 0], x[:, 1]])
    z = top[0] + .05 * np.random.default_rng(0).normal(size=(30, 2))
    lam = 1e-3
    def model(z):
        e = z - S; n = np.linalg.norm(e, axis=-1)
        a, A = 1000 * n.mean(1), (1000 / 30 * e / n[..., None]).reshape(len(S), 60)
        e = z - q; n = np.linalg.norm(e, axis=-1)
        w, W = 1000 * (n.mean(-1) * p).sum(1), (1000 / 30 * np.einsum('ak,aktc->atc', p, e / n[..., None])).reshape(len(q), 60)
        return np.concatenate([a, w]) - goal, np.concatenate([A, W])
    f, J = model(z); c = (f ** 2).sum()
    for _ in range(400):
        H = J.T @ J
        step = np.linalg.solve(H + lam * np.diag(np.diag(H) + 1e-9), -J.T @ f).reshape(30, 2)
        g, K = model(z + step); c2 = (g ** 2).sum()
        if c2 < c: z, f, J, c, lam = z + step, g, K, c2, max(lam / 5, 1e-15)
        else: lam *= 4
        if lam > 1e12: break
    print('window %d: %d registered numbers, 60 unknowns; residual %.1e mm; error of the solved path: largest %.3f mm, at 3 s %.3f mm (S0 is %.0f mm off at 3 s)' % (
        i, len(goal), math.sqrt(c / len(goal)), 1000 * np.linalg.norm(z - y, axis=1).max(), 1000 * np.linalg.norm(z[29] - y[29]), 1000 * np.linalg.norm(top[0, 29] - y[29])))
