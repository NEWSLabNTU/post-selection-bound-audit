"""Made-up data only: how far the main fit and the second fit of one seed are apart. Usage: diag02.py <data folder> <seed> <main|second: whose 18 context columns the second path gets>"""
import json, sys
from pathlib import Path
from types import SimpleNamespace as NS
HERE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HERE / 'rehearsal'), str(HERE / 'code')]
import numpy as np
import direct41
from fit29 import main, native, independent, items18_k31
data, seed, whose = sys.argv[1], int(sys.argv[2]), sys.argv[3]
parts = direct41.J(Path(data) / 'parts.json')
ms = direct41.load(parts)
lib = main.library()
L = parts['ledgers'][str(seed)]; lab = parts['labels']['seeds'][str(seed)]
y = np.load(lab['truth']['path'])['y'].astype(float)
marks = direct41.J(lab['annotations']['path'])
cuts = tuple(items18_k31.history_tertile_cuts(m.stage for m in ms))
fit = direct41.J(parts['tables'][str(seed)]['fit']['path'])
table = np.array(fit['cuts'], float), np.array(fit['values'], float)
win = lambda x: x['traj'][np.arange(len(x['probs'])), x['probs'].argmax(1)] if len(x['probs']) else np.zeros((0, 30, 2), np.float32)
rows, src = [], []
for i, (m, raw, o) in enumerate(zip(ms, direct41.shards(L['F']), direct41.shards(L['O']))):
    m.selected_ids = set(marks[m.sid]['selected']) if m.sid in marks else set()
    rows.append(native.reduce_window(lib, 'MTR', m, raw, y[i], direct41.cv(m, 'last_two_valid'), win(o), cuts, i))
    ctx, v = direct41.context(m)
    if whose == 'main':
        ctx = rows[-1].X[:18]
    src.append((m, raw, ctx, v, y[i]))
n = len(rows)
draws = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, size=(20000, n)).astype(np.int16)
z = native.fit_seed(lib, rows, table, draws, seed)
print('gate', z.gate['pass'])
keys, speeds, X, Y, menus, target = [], [], [], [], [], []
for r, (m, raw, ctx, v, t) in zip(rows, src):
    head, x, menu = independent.rebuild(m, raw, ctx, v)
    keys.append(m.sid); speeds.append(v); X.append(x); Y.append(head); menus.append(menu); target.append(t)
print('largest feature difference', max(np.abs(r.X - x).max() for r, x in zip(rows, X)))
ref = independent.fit_view(keys, speeds, X, Y, target, menus.__getitem__)
for arm, key in (('N6', 'N6|F0'), ('S', 'S|F0')):
    print(arm, 'acted equal', np.array_equal(z.fit.acted[key], ref['acted'][arm]))
    for a in range(5):
        h, v = z.fit.per_fold[key][a]['chosen'], ref['parameters'][arm, a]
        print('  fold', a, 'main', (h['alpha'], h['p' if arm == 'N6' else 'lam'], h['grid']), 'second', v[:3], 'tau', h['tau'], v[3], 'apart', abs(h['tau'] - v[3]))
print('choice equal', np.array_equal(z.fit.s_choice, ref['choice']))
u = z.fit.totals
for k, val in (('C', z.fit.baseline), ('W4', u['N6|F0'] - z.fit.baseline), ('W1', u['S|F0'] - z.fit.baseline), ('W2', u['S|F0'] - u['N6|F0'])):
    print(k, 'largest difference mm', np.abs(val - ref[k]).max())
