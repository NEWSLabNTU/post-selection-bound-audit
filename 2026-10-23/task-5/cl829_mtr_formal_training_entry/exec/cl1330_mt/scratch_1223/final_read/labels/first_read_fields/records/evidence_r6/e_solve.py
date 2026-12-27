"""Can the 2,000 replicate means in F_endpoint be turned back into numbers of single windows? The draws are the public
PCG64(20261115) matrix. Part 1: the sealed made-up seed. Part 2: 5,858 windows through endpoint34.seed itself."""
import json, math, sys
from pathlib import Path
from types import SimpleNamespace as NS
HERE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
FF6 = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff6')
sys.path.insert(0, str(HERE))
import made35 as d
import numpy as np
import endpoint34, profile33


def counts(M, cols):
    return np.stack([np.bincount(r, minlength=M.shape[1])[cols] for r in M]).astype(float)


def solve(doc, M, k, cols):
    n = M.shape[1]
    R = np.array(doc['replicates'])[:, k]
    A = counts(M, cols)
    G = A.T @ A
    x = np.linalg.solve(G, A.T @ (R * n))
    return x + np.linalg.solve(G, A.T @ (R * n - A @ x))


# ---- part 1
doc = json.loads((FF6 / 's06/F_endpoint').read_bytes().partition(b'\n')[0])['document']
true = []
for i in range(d.n):
    m, raw, y, _, _ = d.window(d.SEEDS[0], i, 6, True, 'raw')
    e = 1000 * np.linalg.norm(raw['traj'][np.arange(len(raw['probs'])), raw['probs'].argmax(1), 29].astype(float) - y[29], axis=-1)
    kind = np.array(raw['a_type'])
    true.append([e[0], max(0, (e[0] - e[kind == 2]).max(initial=0))])
true = np.array(true)
for k, name in enumerate(('E_FDE', 'H_FDE')):
    x = solve(doc, d.draws[:2000], k, np.arange(d.n))
    print('sealed s06, %s of each of %d windows from F_endpoint alone: largest error %.1e mm; e.g. %s against %s' % (
        name, d.n, np.abs(x - true[:, k]).max(), np.round(x[:3], 6).tolist(), np.round(true[:3, k], 6).tolist()))

# ---- part 2
n = 5858
M = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, (2000, n))
rng = np.random.default_rng(7)
for with_outside, share in ((1500, .4), (1950, .4), (4500, .35)):
    on = np.sort(rng.choice(n, with_outside, replace=False))
    has = np.zeros(n, bool); has[on] = True
    act6, actS = has & (rng.random(n) < share / 2), has & (rng.random(n) < share / 2)
    ends = profile33.Held(None)
    y = 1.5 * rng.normal(size=(n, 2)); swaps, dels = [], []
    for i in range(n):
        s = .4 * rng.normal(size=(62 if has[i] else 0, 2)); q = .3 * rng.normal(size=(31, 2))
        swaps.append(s); dels.append(q)
        nr = endpoint34.norm
        e0 = nr(-y[i])
        ends.rows.append(((e0, max(0, (e0 - nr(s - y[i])).max(initial=0)), max(0, (e0 - nr(q - y[i])).max()) if has[i] else 0.), -y[i], s - y[i]))
    fit = NS(calibration=.05 * rng.normal(size=(n, 30, 2)), n6_fixed=.2 * rng.normal(size=(n, 30, 2)),
             s_choice=np.where(actS, rng.integers(0, 62, n), -1), acted={'S|F0': actS, 'N6|F0': act6})
    doc = endpoint34.seed(20261006, n, ends, M, fit)
    X = np.column_stack((np.array([r[0] for r in ends.rows]), endpoint34.pairs(ends.rows, fit)))
    print('n %d, windows with an outside candidate %d, N6 or S acted in %d; status %s' % (n, with_outside, (act6 | actS).sum(), doc['status']))
    for k, name, cols in ((1, 'H_FDE', on), (2, 'Hdel_FDE', on), (3, 'W4_FDE', np.flatnonzero(act6)), (4, 'W2_FDE', np.flatnonzero(act6 | actS))):
        if len(cols) >= 2000:
            print('   %-9s %d unknowns in 2,000 equations: not solved' % (name, len(cols))); continue
        x = solve(doc, M, k, cols)
        print('   %-9s of each of %d windows: largest error %.1e mm (typical value %.0f mm)' % (name, len(cols), np.abs(x - X[cols, k]).max(), np.abs(X[cols, k]).mean()))
    if with_outside == 1500:                                      # the true end point from H and Hdel and the known forecasts
        h, g = solve(doc, M, 1, on), solve(doc, M, 2, on)
        g1 = np.linspace(-6, 6, 601); P = np.stack(np.meshgrid(g1, g1), -1).reshape(-1, 2)
        def both(p, i):
            e0 = 1000 * np.linalg.norm(p, axis=-1)
            f = lambda s: e0 - 1000 * np.linalg.norm(p[:, None] - s, axis=-1).min(1)
            return np.stack([f(swaps[i]), f(dels[i])], -1)
        done = 0
        for a, i in enumerate(on):
            if h[a] < 50 or g[a] < 50: continue
            want = np.array([h[a], g[a]])
            r = np.abs(both(P, i) - want).max(1)
            cand = P[np.argsort(r)[:400]]
            step = .02
            for _ in range(60):                                   # shrink around every candidate
                trial = (cand[:, None] + step * rng.normal(size=(len(cand), 60, 2))).reshape(-1, 2)
                v = np.abs(both(trial, i) - want).max(1).reshape(len(cand), 60)
                now = np.abs(both(cand, i) - want).max(1)
                j = v.argmin(1); better = v[np.arange(len(cand)), j] < now
                cand = np.where(better[:, None], trial.reshape(len(cand), 60, 2)[np.arange(len(cand)), j], cand); step *= .75
            ok = cand[np.abs(both(cand, i) - want).max(1) < .01]
            uniq = np.unique(np.round(ok, 3), axis=0)
            near = np.linalg.norm(ok - y[i], axis=1).min() * 1000 if len(ok) else math.nan
            print('   window %d: true end point (%.3f, %.3f) m; points that fit both numbers: %d; the nearest is %.3f mm away' % (i, *y[i], len(uniq), near))
            done += 1
            if done == 4: break
