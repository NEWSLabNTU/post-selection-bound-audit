"""F_gain and F_pick of the finished made-up run plain_06 against the shards, the made truth and a C-eval worked out from that truth (no fit is run).
Then: exact zeros and ties in the arithmetic of item 12a, and how watch() behaves with other calls."""
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np

B = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
sys.path.insert(0, str(B / 'first_read_two_kept/code'))
DATA, RUN = B / 'scratch_1224/w/run41/v2/varied_ppp', B / 'scratch_1224/w/run41/v2/plain_06/root'
load = lambda p: json.loads(Path(p).read_bytes())
import kept43
from fit29 import cl240_core as C
from fit29 import cl298_core, features, independent, native


def record(p):
    line, _, rest = p.read_bytes().partition(b'\n')
    h, v = json.loads(line), {}
    for k, s in h['arrays']:
        q = 8 * int(np.prod(s))
        v[k], rest = np.frombuffer(rest[:q], '<f8').reshape(s), rest[q:]
    assert not rest
    return h, v


def J(a, b):
    return 1000 * math.fsum(math.hypot(u[0] - w[0], u[1] - w[1]) for u, w in zip(a.tolist(), b.tolist())) / 30


bad = 0


def say(name, ok):
    global bad
    bad += not ok
    print('ok  ' if ok else 'FAIL', name)


parts = load(DATA / 'parts.json')
windows = load(parts['inputs']['input']['path'])['windows']
stage = [json.loads(x) for x in Path(parts['inputs']['stage']['path']).read_text('utf-8').splitlines()]
lexical = {s: k for k, s in enumerate(sorted((r['scenario_id'] for r in stage), key=lambda x: x.encode()))}
for seed in (20261006, 20261007, 20261008):
    folder = [Path(f) for f in load(RUN / ('admin/HANDED_%d.json' % seed))['folders']]
    at = {p.name: p for f in folder for p in f.iterdir()}
    (hg, g), (hp, p), (hs, s), (hq, q), (ha, a_) = (record(at[k]) for k in ('F_gain', 'F_pick', 'F_statistics', 'F_product', 'F_acted'))
    led = Path(parts['ledgers'][str(seed)]['F']['root'])
    shards = [np.load(led / json.loads(x)['file']) for x in (led / 'LEDGER.jsonl').read_text().splitlines()]
    lab = np.load(parts['labels']['seeds'][str(seed)]['truth']['path'])
    y, ids = lab['y'].astype(float), [str(x) for x in lab['ids']]
    assert ids == [w['meta']['window_id'] for w in windows] and len(shards) == len(ids)
    V, S0, v, L = [], [], [], []
    for w, z in zip(windows, shards):
        kind, top = z['a_type'], z['probs'].astype(float).argmax(1)
        Y = z['traj'][np.arange(len(top)), top].astype(float)
        V.append(Y[kind == 2]), S0.append(Y[0]), L.append(len(w['meta']['cand_ids']))
        n1 = sum(k is not None for k in w['meta']['slot_ids']) - 1
        assert [tuple(x) for x in zip(kind[1 + n1:], z['o_slot'][1 + n1:], z['i_index'][1 + n1:])] == [(2, i, j) for i in range(1, n1 + 1) for j in range(L[-1])]
        hist = np.load(Path(parts['inputs']['npz_root']) / w['file'])
        v.append(features.history_columns(hist, n1 + L[-1], L[-1])[0][4])
    S0, v, L, n = np.stack(S0), np.array(v), np.array(L), len(ids)
    E, repl, fold = S0 - y, L > 0, np.array([features.scenario_fold(k) for k in ids])
    c = np.zeros_like(E)
    for a in range(5):
        k = repl & (fold != a)
        cuts = np.quantile(v[k], np.arange(1, 10) / 10)
        b = np.searchsorted(cuts, v, side='right')
        t3 = np.searchsorted([.5, 5.], v, side='right')
        for i in np.flatnonzero(fold == a):
            m = k & (b == b[i])
            c[i] = np.median(E[m if m.any() else k & (t3 == t3[i])], axis=0)
    size = np.array([len(x) for x in V])
    first = np.cumsum(size) - size
    mine = np.concatenate([[J(S0[i] - c[i], y[i]) - J(S0[i] - c[i] + (x - S0[i]), y[i]) for x in V[i]] for i in range(n) if size[i]])
    say('%d F_gain: %d values, largest distance %.1e mm' % (seed, len(mine), np.abs(mine - g['gain']).max()), len(mine) == len(g['gain']) and np.abs(mine - g['gain']).max() < 1e-9)
    say('%d replacements, counts' % seed, np.array_equal(size, g['replacements']) and hg['counts'] == dict(replaceable=int(repl.sum()), replacements=int(size.sum())))
    j = s['S_choice'].astype(int)
    k = np.flatnonzero(j >= 0)
    say('%d S acted in %d of %d replaceable windows; there gain = W1' % (seed, len(k), repl.sum()), np.array_equal(k, np.flatnonzero(a_['S|F0'])) and np.abs(g['gain'][first[k] + j[k]] - q['W1'][k]).max() < 1e-9)
    j0 = np.array([J(S0[i], y[i]) for i in range(n)])
    d = list(independent.donor_draws(ids, [lexical[i] for i in ids], j0, v, seed))
    pick = np.full((n, 20), -1.)
    for i in range(n):
        for r, x in enumerate(d[i] if size[i] else ()):
            y1 = S0[i] - E[x] * (j0[i] / j0[x])
            base = J(S0[i], y1)
            gain = np.array([base - J(u, y1) for u in V[i]])
            pick[i, r] = np.flatnonzero(gain > gain.max() - 1e-9)[0] if gain.max() > 0 else -1
    say('%d F_pick: %d winners, %d draws with none better' % (seed, (pick >= 0).sum(), sum(len(d[i]) for i in range(n) if size[i]) - (pick >= 0).sum()), np.array_equal(pick, p['pick']))
    say('%d draws and self-check %s' % (seed, hp['item_12a']), p['draws'].tolist() == [len(x) for x in d] and hp['item_12a']['same_mean'] == hp['item_12a']['windows'] == sum(map(bool, d)))
    say('%d order of the windows is told by digest' % seed, hg['order_sha256'] == hp['order_sha256'] == hashlib.sha256(json.dumps(ids, separators=(',', ':'), ensure_ascii=False).encode()).hexdigest() or 'other form of the digest' == '')

# exact zeros and ties: twenty targets, a menu of a thousand with copies of S0 and of each other, values off any grid
rng = np.random.default_rng(3)
wrong0 = wrongt = 0
for trial in range(60):
    m = int(rng.integers(3, 1055))
    Y = (rng.normal(size=(m, 30, 2)) * rng.choice([.1, 10, 300])).astype(np.float32).astype(float)
    copy0, pairs = rng.choice(np.arange(1, m), max(1, m // 9)), rng.integers(1, m, size=(max(1, m // 5), 2))
    Y[copy0] = Y[0]
    e = rng.normal(size=(20, 30, 2)) * math.pi
    D = C.gains(Y, 0, Y[0] - C.scaled_donor_fields(e, 1234.5678901))
    wrong0 += int((D[:, copy0] != 0).sum())
    for a, b in pairs:
        if (Y[a] == Y[b]).all():
            wrongt += int((D[:, a] != D[:, b]).sum())
    groups = {}
    for a in range(m):
        groups.setdefault(Y[a].tobytes(), []).append(a)
    wrongt += sum(int((D[:, x] != D[:, x[:1]]).sum()) for x in groups.values())
say('a replacement with the path of S0 has the gain 0 exactly, equal paths have equal gains to the last bit', (wrong0, wrongt) == (0, 0))
r5 = rng.normal(size=(5, 30, 2))
from fit29 import cl259_core
sw = np.arange(1000) > 30
Y = (rng.normal(size=(1000, 30, 2)) * 40).astype(np.float32).astype(float)
say('one residual or five in one call: the same bits', all(np.array_equal(cl259_core.window_realized(Y, 0, sw, r5)[a], cl259_core.window_realized(Y, 0, sw, r5[a][None])[0]) for a in range(5)))

# watch(): by name, twice, and a fit that breaks off
right = cl298_core.score_ext
cl298_core.score_ext = lambda *a, **k: 'fit'
try:
    with kept43.watch() as box:
        cl298_core.score_ext(1, 2, 3, E='e', acts='m')
    print('     arguments by name: the box holds', dict(box))
    with kept43.watch() as box:
        cl298_core.score_ext(1, 2, 3, 'e1', 'm1'), cl298_core.score_ext(1, 2, 3, 'e2', 'm2')
    print('     two calls: the box holds the last', dict(box))
finally:
    cl298_core.score_ext = right
print('failed', bad)
sys.exit(bool(bad))
