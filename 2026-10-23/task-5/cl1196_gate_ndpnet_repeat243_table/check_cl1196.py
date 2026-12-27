"""CL1196: own reading of the NDPNet S0 rows of 118 and 243 (PC copies, two passes each, three seeds). No labels, no server.
PAIR recounts the delivered table; GAP reads how close the two highest scores are and what a changed first choice would mean."""
import itertools, json, sqlite3
from pathlib import Path
import numpy as np
C = Path(r'D:\Codex\2026-10-23\task-5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath'); D = C / 'cl1167_ndp_repeat243/data'; bad = 0
def load(h, s, p):
    db = sqlite3.connect(f'file:{(D / f"s0_{h}" / f"a_{s}_p{p}" / "S0_0.sqlite").as_posix()}?mode=ro', uri=True)
    r = {w: (t, np.frombuffer(x, '<f8').reshape(6, 30, 2), np.frombuffer(c, '<f8'), x, c) for w, k, t, x, c in db.execute('SELECT window_id, key, top_index, xy30, scores FROM rows') if k == 'S0'}; db.close(); return r
told = json.loads((C / 'cl1167_ndp_repeat243/outputs/hosts_118_243.json').read_text())['readings']; G, DIST, MOVE = [], [], []
for s in (20261006, 20261007, 20261008):
    R = {(h, p): load(h, s, p) for h in ('118', '243') for p in (1, 2)}; W = sorted(R['118', 1]); assert all(sorted(r) == W for r in R.values()) and len(W) == 5858
    for a, b in itertools.combinations(sorted(R), 2):
        A, B = R[a], R[b]; d = np.array([np.abs(A[w][1] - B[w][1]).max() for w in W]); c = np.array([np.abs(A[w][2] - B[w][2]).max() for w in W])
        v = dict(rows=len(W), bitwise_equal=sum(A[w][3] == B[w][3] and A[w][4] == B[w][4] for w in W), top_differs_windows=sum(A[w][0] != B[w][0] for w in W), over_1e5_windows=int((d > 1e-5).sum()), over_1e3_windows=int((d > 1e-3).sum()), max_abs_xy_m=float(d.max()), max_abs_score=float(c.max())); same = ''
        if a[0] != b[0]: t = told[str(s)][f'118_p{a[1]}_vs_243_p{b[1]}']; ok = all(t[k] == v[k] for k in v); bad += not ok; same = 'equals the delivered row' if ok else 'DIFFERS FROM THE DELIVERED ROW'
        print('PAIR', s, f'{a[0]}p{a[1]}', f'{b[0]}p{b[1]}', *(f'{k} {v[k]:.4g}' for k in v), 'over_1e4_windows', int((d > 1e-4).sum()), same)
    base = R['118', 1]; o = {w: np.argsort(-base[w][2], kind='stable')[:2] for w in W}; g = {k: np.array([r[w][2][o[w][0]] - r[w][2][o[w][1]] for w in W]) for k, r in R.items()}; g0 = g['118', 1]
    dist = np.array([np.linalg.norm(base[w][1][o[w][0]] - base[w][1][o[w][1]], axis=1).mean() for w in W]); i = np.argsort(g0)[:2]
    print('GAP', s, 'smallest two', [f'{g0[j]:.2e}' for j in i], 'windows', [W[j] for j in i], 'largest change of that gap between passes', [f'{max(abs(g[k][j] - g0[j]) for k in g):.1e}' for j in i], 'windows with gap under 1e-4', int((g0 < 1e-4).sum()), 'under 3e-5', int((g0 < 3e-5).sum()))
    G.append(g0); DIST.append(dist); near = g0 < 1e-2; MOVE.append(np.concatenate([np.abs(g[a] - g[b])[near] for a, b in itertools.combinations(sorted(g), 2)]))
G, DIST, MOVE = map(np.concatenate, (G, DIST, MOVE)); n = G < 1e-4
print('NEAR_TIES windows of three seeds with gap under 1e-4:', int(n.sum()), 'of', len(G), '| mean distance of the two candidate tracks: median', f'{np.median(DIST[n]):.3f}', 'p90', f'{np.quantile(DIST[n], .9):.3f}', 'max', f'{DIST[n].max():.3f}', 'm')
den = (G < 1e-3).mean() / 1e-3; e = den * MOVE.mean() / 2
print('FLIP_ESTIMATE density of the gap near zero', round(den, 1), 'mean change of the gap between two passes', f'{MOVE.mean():.2e}', 'share of rows whose first choice would change', f'{e:.2e}', '-> in 3150786 rows about', round(3150786 * e), '| in 56287 rows', round(56287 * e, 2), '(S0 rows stand for action rows; an estimate)')
print('RESULT', 'PASS' if not bad else 'FAIL', 'rows that differ from the delivered table', bad)
