"""kept43 and the two checks on made-up windows with the properties of real ones: float32 forecasts, float64 truth, menus up to 992, duplicates,
windows without replacement, tiers with 1, 2 and fewer than twenty windows, a truth equal to a forecast, errors of 0.01 m to 300 m, shifts parallel to errors."""
import sys, time, json
from types import SimpleNamespace as NS
import numpy as np
W = r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code'
sys.path.insert(0, W)
import kept43, check_records42 as K, staged_r11 as S, projection39, fields31
from fit29 import native, cl240_core, cl259_core, cl298_core, cl244_core as Q, cl245_core as Z, main
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
n = int(sys.argv[1])
lib = main.library()
rows, f, ids, shift = [], [], [], []
for i in range(n):
    sid = 'made%05d' % i
    L = int(rng.choice([0, 0, 1, 1, 2, 3, 4, 6, 8, 12, 32], p=[.1, .05, .15, .1, .15, .15, .1, .08, .06, .04, .02]))
    m = 31 if L else int(rng.integers(0, 32))
    scale = float(10 ** rng.uniform(-2, 2.5))
    t = np.arange(1, 31)[:, None] / 30.
    base = (t * rng.normal(size=2) * 60 * rng.random()).astype(np.float32)
    k = 1 + m + m * L
    Y = (base + (rng.normal(size=(k, 1, 2)) * t * scale * .3)).astype(np.float32)
    Y[0] = base
    if k > 40 and i % 3 == 0:
        Y[33:40] = Y[32]                                      # replacements that give one path
        Y[1 + m] = Y[0]                                       # the same path as S0
    y = (Y[0].astype(float) + t * rng.normal(size=2) * scale + rng.normal(size=(30, 2)) * .01) * (1 + 1e-13 * i)
    if i % 97 == 5:
        y = Y[0].astype(float)                                # no error at all
    Y = Y.astype(np.float64)
    c = t * rng.normal(size=2) * rng.choice([0, .1, 1, 5.])
    if i % 5 == 0:
        c = -(Y[min(k - 1, 1 + m)] - y) * .7                  # parallel to the error of one action: the bound is reached
    kind = np.r_[0, np.ones(m, int), np.full(m * L, 2)]
    v = float(rng.choice([.1, 2., 9.], p=[.004, .3, .696])) if i else 9.
    six = np.stack([Y[0] + j * .1 for j in range(6)])
    rows.append(NS(key=sid, lex=i, L=L, v=v, kind=kind, Y=Y, M6=six, k0=0, y=y))
    shift.append(c)
    J = 1000 * np.linalg.norm(Y - y, axis=-1).mean(-1)
    f.append((dict(rows=k, order_rows=m), np.column_stack([J] * 3 + [J[0] - J] * 3)))
    ids.append(sid)
shift = np.stack(shift)
origin = np.stack([r.Y[0] for r in rows])
E = origin - np.stack([r.y for r in rows])
acts = {i: dict(Y=r.Y, kind=r.kind, M6=r.M6, k0=r.k0) for i, r in enumerate(rows) if r.L}
errors = np.array([x[0, 0] for _, x in f])
t0 = time.time()
cells, draws = native.placebo(lib, rows, 20261006)
print('placebo %.0f s; tiers %s; windows without a donor %d, with one to nineteen other windows of the tier %d' % (
    time.time() - t0, np.bincount([cl240_core.speed_tier(r.v) for r in rows]).tolist(), sum(not d for d in draws),
    sum(1 for r in rows if 1 < sum(cl240_core.speed_tier(q.v) == cl240_core.speed_tier(r.v) for q in rows) < 21)))
base = Q.corr_gain(E, shift)
j, inc, act = np.full(n, -1), np.zeros(n), np.zeros(n, bool)
for i in acts:
    if rng.random() < .6:
        sw = acts[i]['kind'] == 2
        R = E[i] - shift[i]
        u = cl259_core.window_realized(acts[i]['Y'], 0, sw, np.stack([R + a for a in (0, .1, .2, .3, 0)]))[4]     # five residuals at once, as the fit does
        j[i] = int(rng.integers(0, sw.sum())); inc[i] = u[j[i]]; act[i] = True
S1 = Z.total_with_action(base, act, inc)
gate = dict(n=n, point=-1., low=-2., high=-.5, **{'pass': True})
fit = NS(calibration=shift)
z = NS(fit=fit, placebo=(cells, draws), fixed_menu=[(k, None, None, None) for k in ids])
out = NS(receipts=dict(F='a1' * 32), index='b1' * 32, product=NS(gate=gate))
box = dict(E=E, acts=acts)
t0 = time.time(); hg, vg = kept43.gains(out, z, box); t1 = time.time(); hp, vp = kept43.picks(out, z, box); t2 = time.time()
print('gains %.1f s, picks %.1f s, replacements %d, largest menu %d, largest shift %.1f mm, errors %.3g to %.3g mm' % (t1 - t0, t2 - t1, len(vg['gain']), vg['replacements'].max(), hg['largest_shift_mm'], errors.min(), errors.max()))
hg, hp = (json.loads(S.wire(h)) for h in (hg, hp))
for eps in (1e-7, 1e-8):
    got = dict(F_product=(dict(gate=gate, eps=eps), dict(errors=errors, W1=S1 - base)), F_statistics=(dict(gate=gate), dict(baseline=base, S_choice=j.astype(float))),
               F_projection=(dict(document=dict(status='complete', donor_sequence=dict(draws=sum(map(len, draws))))), {}))
    bad = []
    K.every_gain(hg, {k: np.asarray(v, float) for k, v in vg.items()}, got, ids, f, bad)
    K.every_pick(hp, {k: np.asarray(v, float) for k, v in vp.items()}, got, ids, f, bad)
    print('eps', eps, 'lines about right records:', bad)
size = vg['replacements'].astype(int); first = np.cumsum(size) - size
at = np.flatnonzero(j >= 0)
print('largest distance of the gain at S_choice from W1: %.2e mm in %d windows' % (abs(vg['gain'][first[at] + j[at]] - (S1 - base)[at]).max(), len(at)))
left = np.repeat(errors - base, size) - vg['gain']
own = np.concatenate([x[1 + r['order_rows']:, 0] for r, x in f])
mine = np.repeat(1000 * np.linalg.norm(shift, axis=-1).mean(1), size)
print('least error behind C-eval %.2e mm; largest excess over the shift of the OWN window %.2e mm, over the largest shift %.2e mm' % (left.min(), (abs(left - own) - mine).max(), (abs(left - own) - hg['largest_shift_mm']).max()))
print('same mean', hp['item_12a'], '| draws where nothing is better', int(((vp['pick'] < 0) & (vp['draws'][:, None] > 0)).sum()))
