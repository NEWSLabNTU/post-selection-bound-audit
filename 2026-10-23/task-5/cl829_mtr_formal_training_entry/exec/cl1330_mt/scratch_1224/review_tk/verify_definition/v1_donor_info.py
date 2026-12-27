"""Finding 1, on the finished made-up run plain_06 (seed 20261006).
A  item 12a and F_pick are worked out here from ledger and made-up truth; must be the stored F_pick (control).
B  per window: how many numbers the F journal holds, and the rank of their derivative to the 60 coordinates of the truth. Rank below 60: the journal does not fix the truth.
C  one donor window with nothing to replace and a rank below 60 gets another truth with the same journal numbers (the program's own Journal writes both); F_pick again.
D  windows with twenty draws and twenty times -1: the per-window placebo value of item 12a is exactly 0, so F_pick tells it.
Reads only the made-up data and run named in the task. Writes nothing."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

B = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
W, DATA, RUN = B / 'first_read_two_kept', B / 'scratch_1224/w/run41/v2/varied_ppp', B / 'scratch_1224/w/run41/v2/plain_06/root'
sys.path[:0] = [str(W / 'rehearsal'), str(W / 'code')]
import check_records42 as K
import direct41 as D
import kept43
import staged_r11 as staged
from fit29 import cl240_core, native

SEED = 20261006
parts = D.made(DATA)
ms, L, s = D.load(parts), parts['ledgers'][str(SEED)], parts['labels']['seeds'][str(SEED)]
z = D.opened(s['truth']['path'], s['truth']['sha256'])
y = z['y'].astype(float)
folder = Path(D.J(RUN / ('admin/HANDED_%d.json' % SEED))['folders'][0])
rule = D.J(RUN / 'admin/RELEASE.json')['science']['cv_rule']
rows, keep = [], []
for i, (m, raw, o) in enumerate(zip(ms, D.shards(L['F']), D.shards(L['O']))):
    a = native.decode('MTR', m.slots, m.outs, m.physical, raw)
    order = o['traj'][np.arange(len(o['probs'])), o['probs'].argmax(1)].astype(float) if len(o['probs']) else np.zeros((0, 30, 2))
    k = sum(x is not None for x in m.slots) - 1
    v = staged.main.features.history_columns(m.history, k + len(m.outs), len(m.outs))[0][4]
    rows.append(NS(key=m.sid, lex=m.lexical, L=len(m.outs), v=v, kind=np.array([t[0] for t in m.physical]), Y=a.Y, M6=a.q[0, a.k[0]], y=y[i]))
    keep.append((a, order, D.cv(m, rule), k) if not m.outs else None)          # the full 64 paths only where they are asked again
n = len(rows)
lib = NS(c240=cl240_core)
gate = json.loads((folder / 'F_product').read_bytes().partition(b'\n')[0])['gate']


def picks(truth):
    for r, t in zip(rows, truth):
        r.y = t
    placebo = native.placebo(lib, rows, SEED)
    out = NS(receipts={'F': 'ab' * 32}, index='cd' * 32, product=NS(gate=gate))
    E = np.stack([r.Y[0] - r.y for r in rows])
    box = dict(E=E, acts={i: dict(Y=r.Y, kind=r.kind) for i, r in enumerate(rows) if r.L})
    return placebo, kept43.picks(out, NS(placebo=placebo, fixed_menu=[(r.key, 0, 0, 0) for r in rows]), box)[1]


base, mine = picks(y)
h, stored = K.record((folder / 'F_pick').read_bytes())
print('A  windows', n, '| F_pick worked out here is the stored one:', np.array_equal(mine['pick'], stored['pick']) and np.array_equal(mine['draws'], stored['draws']))


def numbers(i, t):
    a, order, cv, k = keep[i]
    b = native.losses(a, t)
    out = [b.J, b.weighted, b.minimum, 1000 * np.linalg.norm(order - t, axis=2).mean(1)]
    return np.concatenate(out + ([np.array([1000 * np.linalg.norm(cv - t, axis=1).mean()])] if cv is not None else []))


def derivative(i, t):
    a, order, cv, k = keep[i]
    unit = lambda x: 1000 * (t - x) / np.linalg.norm(t - x, axis=-1, keepdims=True) / 30
    best = native.losses(a, t).best
    out = [unit(a.Y), np.einsum('ab,abtc->atc', a.p, unit(a.q)), unit(a.q[np.arange(len(best)), best]), unit(order)]
    return np.concatenate(out + ([unit(cv)[None]] if cv is not None else [])).reshape(-1, 60)


table = []
for i, r in enumerate(rows):
    if keep[i] is None:
        continue
    A = derivative(i, y[i])
    table.append((keep[i][3], len(A), int(np.linalg.matrix_rank(A)), i))
print('B  windows with nothing to replace', len(table), '| (neighbours, journal numbers, rank), distinct:', sorted({x[:3] for x in table}))
least = min(2 * 0 + 3 * len(r.kind) for r in rows if r.L)
print('   replaceable windows: fewest actions', min(len(r.kind) for r in rows if r.L), ', fewest losses in the journal without the order rows', least)

drawn = {i: [(w, d) for w, pair in enumerate(base[1]) for d, k in enumerate(pair) if k == i and rows[w].L] for *_, i in table}
print('   windows with nothing to replace that are donors of a replaceable window', sum(bool(x) for x in drawn.values()))

rng = np.random.default_rng(3)
free = sorted((x for x in table if x[2] < 60 and drawn[x[3]]), key=lambda x: (-x[0], -len(drawn[x[3]])))
for k, m_, rank, i in free[:2] + free[-2:]:
    want, t, way = numbers(i, y[i]), y[i].copy(), rng.normal(size=60)
    for _ in range(300):
        A = derivative(i, t)
        d = way - np.linalg.pinv(A) @ (A @ way)
        u = t + .02 * (d / np.linalg.norm(d)).reshape(30, 2)
        for _ in range(6):
            u = u - (np.linalg.pinv(derivative(i, u)) @ (numbers(i, u) - want)).reshape(30, 2)
        if abs(numbers(i, u) - want).max() > 1e-8:
            break
        t = u
    truth = y.copy()
    truth[i] = t
    after, other = picks(truth)
    where = np.argwhere(other['pick'] != mine['pick'])
    print('C  donor window with %d neighbours, %d journal numbers, rank %d: second truth %.3f m away on average, journal numbers differ by at most %.1e mm; same draws %s; drawn %d times by replaceable windows; '
          'places in F_pick that change %d, all in draws of this window %s' % (k, m_, rank, np.linalg.norm(t - y[i], axis=1).mean(), abs(numbers(i, t) - want).max(), after[1] == base[1],
                                                                            len(drawn[i]), len(where), all(base[1][w][d] == i for w, d in where)))
picks(y)
cell = base[0]['swap', 'donor']
none = [i for i in range(n) if stored['draws'][i] == 20 and (stored['pick'][i] == -1).all()]
print('D  windows with twenty draws and twenty times -1:', len(none), ', of them replaceable', sum(rows[i].L > 0 for i in none), '| the per-window placebo value is 0 in every one:', bool((cell[none] == 0).all()),
      '| single draws with -1 in replaceable windows (largest gain told as 0):', int(sum((stored['pick'][i] == -1).sum() for i in range(n) if rows[i].L and stored['draws'][i])))
