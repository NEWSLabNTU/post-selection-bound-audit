"""Made-up rows with the difficulties of real data, through the registered fit_seed and the two builders of kept43.
Compared with the definition of the note worked out here from the rows: no cl240/cl259/kept43 arithmetic, C-eval from the truth itself."""
import hashlib
import math
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

W = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code')
sys.path.insert(0, str(W))
import decision42
import kept43
from fit29 import independent, main, native

SEED = 20261006
n = 110
rng = np.random.default_rng(77)
t = .1 * np.arange(1, 31)
physical = lambda m, L: [(0, -1, -1)] + [(1, i, -1) for i in range(1, m + 1)] + [(2, i, j) for i in range(1, m + 1) for j in range(L)]

# speeds: tier 0 one window only (no donor), tier 1 eight windows (fewer than twenty others), the rest in tier 2
speed = np.concatenate(([.2], rng.uniform(.6, 4.9, 8), rng.uniform(5.1, 31., n - 9)))
order = rng.permutation(n)
speed = speed[order]
lone = int(np.flatnonzero(speed < .5)[0])
Ls = np.where(rng.random(n) < .3, 0, rng.integers(1, 6, n))
Ls[lone] = 0
slow = np.flatnonzero((speed >= .5) & (speed < 5))
Ls[slow[:4]] = [0, 2, 3, 1]
Ls[slow[4:]] = 2
big = [i for i in range(n) if Ls[i] > 0 and i not in slow][:3]
Ls[big] = [33, 32, 20]
sid = [hashlib.sha256(b'win%d' % i).hexdigest()[:16] for i in range(n)]
lex = np.sort(rng.choice(5867, n, replace=False))
direction = rng.normal(size=(6, 30, 2)).cumsum(1) * .05
rows, dup, same_as_s0 = [], 0, 0
for i in range(n):
    L = int(Ls[i])
    m = 31 if L else int(rng.integers(0, 31))
    kind = np.array([a[0] for a in physical(m, L)])
    s0 = np.column_stack((speed[i] * t * (1 + .02 * rng.normal()), .3 * rng.normal() * t ** 1.3)).astype(np.float32)
    z = rng.normal(size=6)
    Y = np.repeat(s0[None], len(kind), 0).copy()
    step = np.einsum('ak,ktc->atc', rng.normal(size=(len(kind), 6)) * .6, direction) + rng.normal(size=(len(kind), 30, 2)) * .003
    Y[1:] += step[1:].astype(np.float32)
    sw = np.flatnonzero(kind == 2)
    if L >= 2:                                           # several outgoing slots give the path of another replacement, some the path of S0
        k = rng.choice(sw, len(sw) // 3, replace=False)
        Y[k] = Y[rng.choice(sw, len(k))]
        dup += len(k)
        k = rng.choice(sw, 3, replace=False)
        Y[k] = Y[0]
        same_as_s0 += 3
    Y = np.asarray(Y, dtype=np.float32).astype(np.float64)
    e = np.einsum('k,ktc->tc', z, direction) * 1.2 + np.column_stack((.02 * speed[i] * t, .01 * t ** 2)) + rng.normal(size=(30, 2)) * .02
    y = Y[0] - e + math.pi * 1e-7
    X = rng.normal(size=36) * .1
    X[:6] = z + rng.normal(size=6) * .2
    X[19], X[18] = L / 100, (m + L) / 100
    six = np.repeat(Y[:1], 6, 0) + rng.normal(size=(6, 1, 2)).astype(np.float32) * .2 * t[None, :, None]
    six[2] = Y[0]
    rows.append(NS(key=sid[i], lex=int(lex[i]), L=L, v=float(speed[i]), kind=kind, X=X, Y=Y, M6=six, k0=2, y=y, base=None, flags=None, m=m))
if any(r.L for r in rows if r.v < .5):
    raise SystemExit('the lone window must have nothing to replace')
i = 5                                                    # a window whose S0 is without error: J0 = 0, never a donor, its pseudo-targets are S0
zero = next(i for i in range(n) if rows[i].v > 5 and rows[i].L == 2)
rows[zero].y = rows[zero].Y[0].copy()

lib = main.library()
lib.items = NS(cl197_bootstrap=lambda *a: None, usability_gate=lambda s: {'pass': True, 'n': n, 'point': -1., 'low': -2., 'high': -.5})
draws20000 = np.zeros((20000, n), dtype=np.int16)
calls = []
right = native.fit_seed
from fit29 import cl298_core
with decision42.watch() as scored, kept43.watch() as menus:
    z = native.fit_seed(lib, rows, None, draws20000, SEED)
print('port of F_decision has no fault', 'fault' not in scored, '| the name is put back', cl298_core.score_ext.__module__, cl298_core.score_ext.__name__)
z.fixed_menu = [(r.key, None, None, None) for r in rows]
out = NS(receipts={'F': 'ab' * 32}, index='cd' * 32, product=NS(gate=z.gate))
hg, g = kept43.gains(out, z, menus)
hp, p = kept43.picks(out, z, menus)
print(hg['counts'], hp['counts'], hp['item_12a'], 'largest shift %.3f' % hg['largest_shift_mm'])
bad = 0


def say(name, ok):
    global bad
    bad += not ok
    print('ok  ' if ok else 'FAIL', name)


def J(a, b):                                             # one path against one truth, the note's words, rounded once per sum
    return 1000 * math.fsum(math.hypot(u[0] - v[0], u[1] - v[1]) for u, v in zip(a.tolist(), b.tolist())) / 30


say('E is S0 minus truth, in every window', all(np.array_equal(menus['E'][i], r.Y[0] - r.y) for i, r in enumerate(rows)))
say('acts are the menus of the replaceable windows', sorted(menus['acts']) == [i for i, r in enumerate(rows) if r.L] and all(menus['acts'][i]['Y'] is rows[i].Y for i in menus['acts']))

# C-eval by the definition: median error of the replaceable windows of the other four folds in the same speed tenth (cuts from those windows)
fold = np.array([int(hashlib.sha256(('womd-fold-v1|' + r.key).encode()).hexdigest(), 16) % 5 for r in rows])
repl, v = np.array([r.L > 0 for r in rows]), np.array([r.v for r in rows])
E = np.stack([r.Y[0] - r.y for r in rows])
c = np.zeros_like(E)
for a in range(5):
    k = repl & (fold != a)
    cuts = np.quantile(v[k], np.arange(1, 10) / 10)
    b = np.searchsorted(cuts, v, side='right')
    for i in np.flatnonzero(fold == a):
        c[i] = np.median(E[k & (b == b[i])], axis=0)
say('C-eval of the own outer fold from the truth = calibration of the fit', np.abs(c - z.fit.calibration).max() < 1e-12)
other = [np.abs(z.fit.calibration[i] - np.median(E[(repl) & (np.searchsorted(np.quantile(v[repl], np.arange(1, 10) / 10), v, side='right') ==
                                                             np.searchsorted(np.quantile(v[repl], np.arange(1, 10) / 10), v[i], side='right'))], axis=0)).max() for i in range(n)]
print('     the table of all five folds would differ in', sum(x > 1e-9 for x in other), 'of', n, 'windows')

size = np.array([(r.kind == 2).sum() for r in rows])
say('replacements per window, 0 where none', np.array_equal(g['replacements'], size))
first = np.cumsum(size) - size
far = 0.
for i in range(n):
    r = rows[i]
    P_, C_ = r.Y[0], r.Y[0] - c[i]
    base = J(C_, r.y)
    for q, a in enumerate(np.flatnonzero(r.kind == 2)):
        far = max(far, abs(g['gain'][first[i] + q] - (base - J(C_ + (r.Y[a] - P_), r.y))))
print('     largest distance from J_y(C) - J_y(C + (V_a - P)): %.2e mm over %d gains' % (far, size.sum()))
say('every gain = the formula of the note', far < 1e-7 and len(g['gain']) == size.sum())
S, on = z.fit.s_choice, z.fit.acted['S|F0']
at = np.flatnonzero(on)
print('     S acted in', len(at), 'windows, did not in', int((repl & ~on).sum()), 'replaceable ones')
got = g['gain'][first[at] + S[at]]
say('at the place of S_choice bit for bit the increment of the fit', len(at) > 5 and np.array_equal(got, z.fit.increments['S|F0'][at]))
say('and W1 within 1e-8', np.abs(got - z.W1[at]).max() < 1e-8)

# item 12a
lexical = [r.lex for r in rows]
j0 = [J(r.Y[0], r.y) for r in rows]
mine = list(independent.donor_draws(sid, lexical, np.array(j0), v, SEED))
say('draws of item 12a = the independent ones', mine == z.placebo[1])
pools = [len(set(d)) for d in mine]
print('     windows without a draw', sum(not d for d in mine), '| distinct donors where the tier is small', [pools[i] for i in slow])
pick, ties, close, value = np.full((n, 20), -1), 0, 0, 0.
top0 = 0
for i in range(n):
    r = rows[i]
    sw = np.flatnonzero(r.kind == 2)
    for d, k in enumerate(mine[i]):
        if not len(sw):
            continue
        y1 = r.Y[0] - E[k] * (j0[i] / j0[k])
        base = J(r.Y[0], y1)
        gain = np.array([base - J(r.Y[a], y1) for a in sw])
        m = gain.max()
        near = np.flatnonzero(gain > m - 1e-9)
        ties += len(near) > 1
        if len({r.Y[sw[q]].tobytes() for q in near}) > 1:
            close += 1
        pick[i, d] = near[0] if m > 0 else -1
        top0 += abs(m) < 1e-9
print('     ties among the winners', ties, '| near-ties of different paths', close, '| largest gain 0 or next to it', top0)
diff = np.argwhere(p['pick'] != pick)
say('every pick = the first largest one by the definition, -1 where none is better', len(diff) == 0 or (print(diff[:10], [(p['pick'][tuple(x)], pick[tuple(x)]) for x in diff[:10]]), False)[1])
say('draws 20 or 0', np.array_equal(p['draws'], [len(d) for d in mine]))
say('zero-error window: only -1', (p['pick'][zero] == -1).all())
say('no draw, or nothing to replace: only -1', (p['pick'][[i for i in range(n) if not mine[i] or not rows[i].L]] == -1).all())
say('self-check: all windows with a donor', hp['item_12a'] == dict(windows=sum(bool(d) for d in mine), same_mean=sum(bool(d) for d in mine)))

# the use the note names: pick + the errors per action of the F journal
import check_records42 as K
f = []
for r in rows:
    q = r.Y
    J1 = 1000 * np.linalg.norm(q - r.y, axis=-1).mean(-1)
    f.append((dict(rows=len(q), order_rows=r.m), np.column_stack((J1, J1, J1))))
import json
import projection39
gate = hp['gate']
got = dict(F_product=(dict(gate=gate, eps=1e-8), dict(errors=np.array([x[1][0, 0] for x in f]), W1=z.W1)),
           F_statistics=(dict(gate=gate), dict(baseline=z.fit.baseline, S_choice=S.astype(float))))
back = lambda h: json.loads(json.dumps(h))
wrong = []
K.every_gain(back(hg), g, got, sid, f, wrong)
K.every_pick(back(hp), p, got, sid, f, wrong)
say('the acceptance finds nothing', wrong == [])
print(wrong)
roll = np.concatenate([np.roll(g['gain'][a:a + k], 1) for a, k in zip(first, size)])
w1, w2, w3 = [], [], []
K.every_gain(back(hg), dict(g, gain=roll), got, sid, f, w1)
say('menus moved by one place: named', len(w1) > 0)
silent = 0
none = dict(got, F_statistics=(got['F_statistics'][0], dict(got['F_statistics'][1], S_choice=np.full(n, -1.))))
K.every_gain(back(hg), dict(g, gain=roll), none, sid, f, w2)
print('     the same spoiled record in a seed in which S acted nowhere:', w2 or 'nothing named')
print('failed', bad)
sys.exit(bool(bad))
