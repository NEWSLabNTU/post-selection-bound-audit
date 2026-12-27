"""Constructed windows on this PC: the item's own functions against a second computation, the cases that must fail, and the time at the held-out sizes.
usage: python -B check_n6_pc.py TRIAL_CODE_DIR"""
import math
import sys
import time
from math import fsum
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
import day_bands as day  # noqa: E402
import postlabel_analysis_mtr as PA  # noqa: E402
import stat_inference as SI  # noqa: E402
import supplement_n6 as SN  # noqa: E402
import join_mtr as J  # noqa: E402
bad = []


def check(name, ok, detail=''):
    print('PASS' if ok else 'FAIL', name, detail)
    if not ok:
        bad.append(name)


rng = np.random.default_rng(7)
wide = lambda *shape: np.cumsum(rng.normal(size=shape + (30, 2)), axis=-2).astype(np.float32).astype(np.float64)


def window(k, acted, s_on):
    P = wide()
    V = np.concatenate([P[None], (P + 0.3 * wide(31 * (k > 0) + 31 * k)).astype(np.float32).astype(np.float64)]) if k else P[None]
    C = P - rng.normal(size=(30, 2)) * .2
    N = C - rng.normal(size=(30, 2)) * .1 if acted else C.copy()
    swaps = list(range(32, len(V))) if k else []
    best = int(rng.choice(swaps)) if swaps else -1
    y = P + 0.5 * wide()
    S = V[best] - (P - C) if (s_on and swaps) else C.copy()
    return dict(P=P, V=V, C=C, N=N, swaps=swaps, best=best, s=bool(s_on and swaps), y=y, S=S, acted=acted)


W = [window(int(rng.integers(0, 5)), bool(rng.integers(0, 2)), bool(rng.integers(0, 2))) for _ in range(240)]
second = lambda t, y: 1000.0 * fsum(math.hypot(a, b) for a, b in (t - y)) / 30
G = [SN.window_gains(w['V'], w['swaps'], w['P'], w['N'], w['y'], J.ade) for w in W]
cal = [np.array([J.ade(w['C'], w['y']) - J.ade(w['V'][i] - (w['P'] - w['C']), w['y']) for i in w['swaps']]) for w in W]
off = [i for i, w in enumerate(W) if not w['acted'] and w['swaps']]
on = [i for i, w in enumerate(W) if w['acted'] and w['swaps']]
same = lambda gains, i: gains[W[i]['swaps']].tobytes() == cal[i].tobytes()
check('N1 without an N6 step every gain is the calibrated-start gain, bit for bit', all(same(G[i], i) for i in off), '%d windows, %d gains' % (len(off), sum(len(cal[i]) for i in off)))
check('N1 with a step no window equals the calibrated-start group', not any(same(G[i], i) for i in on), '%d windows' % len(on))
worst = max(abs(G[i][j] - (second(W[i]['N'], W[i]['y']) - second(W[i]['N'] + (W[i]['V'][j] - W[i]['P']), W[i]['y']))) for i in range(len(W)) for j in W[i]['swaps'])
check('N2 second computation, N6 output plus (V - P)', worst < 1e-9, 'largest difference %.2g mm' % worst)
wrong = [SN.window_gains(w['V'], w['swaps'], w['C'], w['N'], w['y'], J.ade) for w in W]              # the displacement taken from the calibrated output
check('N3 must fail: displacement taken from the calibrated output', not any(same(wrong[i], i) for i in off), 'seen in %d of %d windows' % (sum(not same(wrong[i], i) for i in off), len(off)))
other = [SN.window_gains(w['V'], w['swaps'], w['P'], w['C'], w['y'], J.ade) for w in W]
check('N4 must fail: calibrated output used as the start where N6 acted', all(abs(np.nanmax(np.abs(other[i] - G[i]))) > 1e-6 for i in on), '%d windows' % len(on))
check('N5 rows that are not replacements stay NaN', all(np.isnan(np.delete(g, w['swaps'])).all() and np.isfinite(g[w['swaps']]).all() for g, w in zip(G, W)))
Z = [SN.window_summary(g, w['swaps'], w['best'] if w['s'] else -1) for g, w in zip(G, W)]
check('N6 best is the largest gain or zero, zero for an empty menu', all(z[0] == max([0.0] + [g[i] for i in w['swaps']]) for z, g, w in zip(Z, G, W)), '%d empty menus' % sum(not w['swaps'] for w in W))
check('N6 chosen never exceeds best and is zero without an S action', all(z[1] <= z[0] and (w['s'] or z[1] == 0.0) for z, w in zip(Z, W)))
both = [(z, w) for z, w in zip(Z, W) if w['s'] and not w['acted']]
check('N7 where only S acted, chosen = C-med error minus S error, bit for bit', all(z[1] == J.ade(w['C'], w['y']) - J.ade(w['S'], w['y']) for z, w in both), '%d windows' % len(both))
store = SN.Top1Store([len(w['V']) for w in W], 30)
for i, w in enumerate(W):
    store.put(i, w['V'])
check('N8 the kept Top-1 come back bit for bit', all(store.get(i).tobytes() == w['V'].tobytes() for i, w in enumerate(W)))
try:
    store.put(0, W[0]['C'][None])
    check('N8 must fail: a trajectory that is not single precision', False)
except ValueError:
    check('N8 must fail: a trajectory that is not single precision', True)

# weights and bands: my table against the registered analysis on the same contrast
rows, values, labels, fake = {}, {}, {}, {}
base = [dict(key='w%03d' % i, city=('boston', 'las_vegas', 'pittsburgh', 'singapore')[i % 24 % 4], vehicle_day='d%02d' % (i % 24), vehicle='v%d' % (i % 24 % 7), date='2021-01-%02d' % (1 + i % 24 // 2), recording='r%02d_%d' % (i % 24, i // 24 % 2),
             s_acted=False, arms={}, s_menu=[], p_del=None, g_direct=None) for i in range(240)]
for s in day.SYSTEMS:
    c, n = rng.normal(500, 50, 240), rng.normal(495, 50, 240)
    rows[s] = [dict(b, arms={k: k for k in ('S0', 'C-med', 'N6', 'S', 'M1', 'M2', 'W-N6-system', 'W-N6-recording', 'W-S-system', 'W-S-recording')}) for b in base]
    labels[s] = {b['key']: dict({k: float(c[i]) for k in ('S0', 'C-med', 'S', 'M1', 'M2', 'W-N6-system', 'W-N6-recording', 'W-S-system', 'W-S-recording')}, N6=float(n[i])) for i, b in enumerate(base)}
    values[s] = [labels[s][b['key']]['C-med'] - labels[s][b['key']]['N6'] for b in base]
PA.DELTA = 5.0
t = time.time()
full = PA.analyze({s: {'windows': rows[s], 'unavailable': set()} for s in day.SYSTEMS}, labels, SI, {k: (0., 5.) for k in PA.THETA})['tables']['N6-C-med']
t1 = time.time()
mine = SN.table(rows, values, SI)
print('FACT one table with both bands %.1f s; the registered analysis of 16 tables %.1f s' % (time.time() - t1, t1 - t))
check('N9 weights and both bands equal the registered analysis on N6 minus C-med', all(mine[str(k)] == {x: full[k][x] for x in ('point', 'day', 'cluster')} for k in full), str(sorted(map(str, full))))
check('N9 the bands compared are real ones', all(full[k]['day']['usable'] and full[k]['cluster']['usable'] and full[k]['day']['low'] < full[k]['point'] < full[k]['day']['high'] for k in full), str({str(k): (round(full[k]['point'], 3), full[k]['day'].get('low'), full[k]['cluster'].get('low'), full[k]['day']['reasons']) for k in full}))
broken = {s: list(v) for s, v in values.items()}
broken[20261007][3] = float('nan')
try:
    SN.table(rows, broken, SI)
    check('N9 must fail: a window without a value', False)
except day.IntegrityError:
    check('N9 must fail: a window without a value', True)

# time and space at the held-out sizes: 4,817 windows, 4,975,485 actions per seed, of them 4,824,981 at most replacements
ACTIONS, WINDOWS = 4975485, 4817
w = window(38, True, True)
SN.window_gains(w['V'], w['swaps'], w['P'], w['N'], w['y'], J.ade)
t, n = time.perf_counter(), 0
while time.perf_counter() - t < 12:
    SN.window_gains(w['V'], w['swaps'], w['P'], w['N'], w['y'], J.ade)
    n += len(w['swaps'])
per = (time.perf_counter() - t) / n
print('FACT %.2f microseconds per replacement, one process; %.1f min per ledger set of three seeds; both packings %.1f min' % (per * 1e6, per * 3 * ACTIONS / 60, per * 6 * ACTIONS / 60))
print('FACT gains %.0f MB per ledger, %.0f MB for six; Top-1 kept in memory %.2f GB per ledger, %.1f GB for six' % (ACTIONS * 8 / 1e6, ACTIONS * 48 / 1e6, ACTIONS * 240 / 1e9, ACTIONS * 1440 / 1e9))
print('RESULT', 'PASS' if not bad else 'FAIL %s' % bad)
