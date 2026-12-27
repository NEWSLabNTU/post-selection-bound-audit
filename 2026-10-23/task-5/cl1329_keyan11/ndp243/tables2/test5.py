# -*- coding: utf-8 -*-
"""Research 11, tests of tables5.py (plan ACCEPTANCE_PLAN_TABLES243_20261220.md). On 243, CPU, no model, no labels. usage: python -B test5.py <out folder, new>   last line TEST5_RESULT PASS | FAIL"""
import json, os, sqlite3, subprocess, sys
from pathlib import Path
import numpy as np
import tables5 as T

O = Path(sys.argv[1]).resolve(); O.mkdir(); U = 2.0 ** -24; failed = []


def ok(name, good, note=''):
    print('ok  ' if good else 'FAIL', name, note, flush=True)
    if not good: failed.append(name)


# 1 a hand-made ledger: every mode is a straight shift, so the distance between two modes is the difference of their shifts; frames 31-60 carry large other shifts that must not count
def row(scores, shifts_mm):
    s = np.full(6, 0.25); x = np.zeros((6, 60, 2)); x[:, 30:, 1] = np.arange(6)[:, None] * 1e3
    for m, v in scores.items(): s[m] = v
    for m, v in shifts_mm.items(): x[m, :, 0] = v / 1e3
    return int(np.argmax(s)), x.tobytes(), s.tobytes()


toy = {'S0': row({1: .5, 4: .5}, {1: 0, 4: 2}),                                     # exact tie, 2 mm
       'D:7': row({2: .75, 3: .75 - 2 * U}, {2: 0, 3: 50}),                          # from 2 units, boundary included, 50 mm
       'R:7:1': row({0: .75, 1: .75 - 3 * U, 5: .75 - 4 * U}, {0: 0, 1: .5, 5: 1.5}),  # from 4 units, three modes, 1.5 mm
       'R:7:2': row({0: .75, 1: .75 - 5 * U}, {0: 0, 1: 150}),                       # from 2e-6, 150 mm
       'O:7': row({3: .75, 5: .75 - 9e-5}, {3: 0, 5: .3}),                           # from 1e-4, 0.3 mm
       'R:7:3': row({3: .75, 5: .75 - 1.1e-4}, {3: 0, 5: 9})}                        # never
W = {'0': dict(S0=1), '2 units of 2^-24': dict(S0=1, D=1), '4 units of 2^-24': dict(S0=1, D=1, R=1), '2e-6': dict(S0=1, D=1, R=2), '1e-4': dict(S0=1, D=1, R=2, other=1)}
SP = {'0': [2], '2 units of 2^-24': [2, 50], '4 units of 2^-24': [1.5, 2, 50], '2e-6': [1.5, 2, 50, 150], '1e-4': [.3, 1.5, 2, 50, 150]}
db = sqlite3.connect(O / 'toy.sqlite'); db.execute('CREATE TABLE predictions (window_id TEXT, action TEXT, top_index INTEGER, xy60 BLOB, scores BLOB, PRIMARY KEY(window_id, action)) WITHOUT ROWID')
db.executemany('INSERT INTO predictions VALUES (?,?,?,?,?)', [('w', k, *v) for k, v in toy.items()]); db.commit(); db.close(); t = T.ro(O / 'toy.sqlite')


def toy_reading():
    keys, top, x, s = T.formal_window(t, 'w'); g = [T.kind(k) for k in keys]; got = {}
    for (name, _), (rows, span) in zip(T.STEPS, T.census(s, x[:, :, :30])):
        c = {}
        for i in rows: c[g[i]] = c.get(g[i], 0) + 1
        got[name] = (c, sorted(span.tolist()))
    return got, {k: sum(v == k for v in g) for k in T.KINDS}


got, rows = toy_reading(); good = all(got[n][0] == W[n] and np.allclose(got[n][1], SP[n], rtol=0, atol=1e-9) for n in W)
ok('hand-made ledger: rows per step, kind and span as worked out beforehand', good, json.dumps(got))
ok('rows read equal the number the database counts', T.total_agrees(t, rows) == (6, True), str(rows)); ok('must fail: one kind of row missing', not T.total_agrees(t, dict(rows, other=0))[1])
keep = T.STEPS; T.STEPS = tuple((n, v * .999) for n, v in keep); g2, _ = toy_reading(); T.STEPS = keep; ok('must differ: a step boundary that leaves its own limit out', g2['2 units of 2^-24'][0] != W['2 units of 2^-24'])
keys, top, x, s = T.formal_window(t, 'w'); i = keys.index('S0'); z = s[i:i + 1].copy(); z[0, 4] += 2 * U; x3 = x[i:i + 1, :, :30]
d, same, m = T.compare_rows(x3, s[i:i + 1], x3, z); ok('first choice is the first of equal largest scores: distance 2 mm', bool((top == T.first_choice(s)).all()) and not same[0] and abs(d[0] - 2) < 1e-9, str(d))
right = T.first_choice; T.first_choice = lambda v: v.shape[-1] - 1 - np.argmax(v[..., ::-1], axis=-1); d, same, _ = T.compare_rows(x3, s[i:i + 1], x3, z); bad = (top != T.first_choice(s)).any(); T.first_choice = right; ok('must fail: the last of equal largest scores', bool(bad) and bool(same[0]) and d[0] == 0, str(d))

# 2 whole shards that hold rows with another first choice, against the distances of the earlier reading
e = json.loads((T.F4 / 'tables/tables.json').read_text())['other_first_choice']
def agree(r, p, seed, shard): w = {(q['window'], q['key']): q['mean_distance_first30_m']['formal_choice_in_formal_to_zero_choice_in_zero'] * 1e3 for q in e[f'{p}_{seed}'] if q['shard'] == shard}; g = {(a, b): c for q, a, b, c in r['known'] if q == p}; return len(w) > 0 and set(g) == set(w) and all(abs(g[k] - w[k]) < 1e-9 * max(1, w[k]) for k in w), len(w)
n2 = sorted({q['shard'] for q in e['N2_20261006']})[0]
from multiprocessing import Pool
with Pool(3) as p: r8, r6, r7 = p.map(T.shard, [(20261008, 's18'), (20261006, n2), (20261007, 's18')], chunksize=1)
for name, r, p, seed, n in (('N1 08 shard 18', r8, 'N1', 20261008, 's18'), (f'N2 06 shard {n2}', r6, 'N2', 20261006, n2)):
    a = agree(r, p, seed, n); ok(f'{name}: distances of the rows with another first choice are those of the earlier reading, bound kept', a[0] and r['bound_broken'] == 0 and r['s0_copy_differs'] == 0, f"rows {a[1]} same-choice rows {r['same_choice_rows']}")
ok('07 without permission: S0 rows alone', (20261007 in T.FORMAL) or (r7['rows'] == dict(S0=r7['windows'], D=0, R=0, other=0) and r7['bound_broken'] == 0), str(r7['rows']))
w = '76f1bc45d2c38b32'; f = T.formal_window(T.ro(T.FORMAL[20261008] / 'predictions.sqlite'), w); q = f[0].index('S0'); zk, zt, zx, zs = T.zero_window(T.zero_run('N1', 20261008, 's18'), w); fx, fs = np.repeat(f[2][q:q + 1, :, :30], len(zk), 0), np.repeat(f[3][q:q + 1], len(zk), 0)
def by(a, b): return T.dist(T.pick(zx, a), T.pick(fx, b))
za, fa = T.first_choice(zs), T.first_choice(fs); m = np.abs(zx - fx).reshape(len(zk), -1).max(1) * 1e3; same = za == fa; want = {q['key']: q['mean_distance_first30_m']['formal_choice_in_formal_to_zero_choice_in_zero'] * 1e3 for q in e['N1_20261008']}
ok('12 rows with another first choice in the anomalous window, bound kept on the others', int((~same).sum()) == 12 and bool((by(za, fa)[same] <= T.ROOT2 * m[same] * (1 + 1e-12)).all()))
d = by(za, za); ok('must fail: the mode of the same number in place of the first choice', any(abs(d[i] - want[zk[i]]) > 1e-6 for i in np.flatnonzero(~same)), str(d[~same][:3])); d = by(za, (fa + 1) % 6); ok('must fail: a trajectory of another mode breaks the bound', bool((d[same] > T.ROOT2 * m[same]).any()))

# 3 tables three and four
v = np.zeros((9, 6, 60, 2)); v[3, 2, 5, 1] = .001; v[4, 1, 40, 0] = .002; a, b, d = T.pairs_of(v); h = d[:, :, :30].max((1, 2)); ok('36 pairs; a change in result 3, mode 2, frame 6 counts in its 8 pairs, frame 41 counts over sixty frames alone', len(h) == 36 and int((h == 1).sum()) == 8 and int((h > 0).sum()) == 8 and d[:, 2, 5].max() == 1 and int((d.max((1, 2)) == 2).sum()) == 8)
# 4 writes
try: open('/mnt/disk1/thsxw/k11_must_not_exist', 'w'); ok('must fail: a write outside the own folder', False)
except PermissionError as x: ok('must fail: a write outside the own folder', not os.path.exists('/mnt/disk1/thsxw/k11_must_not_exist'), str(x))
print('TEST5_RESULT', 'FAIL' if failed else 'PASS', json.dumps(failed)); sys.exit(1 if failed else 0)
