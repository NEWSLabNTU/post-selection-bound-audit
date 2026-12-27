"""Made-up data only: which of the 36 columns are constant (exactly or up to rounding) in some training subset of the two fits."""
import itertools, sys
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HERE / 'rehearsal'), str(HERE / 'code')]
import numpy as np
import direct41
from fit29 import independent, main, native, items18_k31
data, seed = sys.argv[1], int(sys.argv[2])
parts = direct41.J(Path(data) / 'parts.json')
ms, lib = direct41.load(parts), main.library()
L, y = parts['ledgers'][str(seed)], np.load(parts['labels']['seeds'][str(seed)]['truth']['path'])['y']
win = lambda x: x['traj'][np.arange(len(x['probs'])), x['probs'].argmax(1)] if len(x['probs']) else np.zeros((0, 30, 2), np.float32)
A, B, keys = [], [], []
for i, (m, raw, o) in enumerate(zip(ms, direct41.shards(L['F']), direct41.shards(L['O']))):
    m.selected_ids = set()
    r = native.reduce_window(lib, 'MTR', m, raw, y[i], None, win(o), (8., 15.), i)
    A.append(r.X); B.append(independent.rebuild(m, raw, *direct41.context(m))[1]); keys.append(m.sid)
A, B = np.array(A), np.array(B)
f, rep = np.array([independent.fold(k) for k in keys]), A[:, 19] > 0
seen = {}
for r in (0, 1, 2, 3):
    for K in itertools.combinations(range(5), r):
        t = rep & ~np.isin(f, K)
        if t.sum() < 2:
            continue
        for j in range(36):
            s, u = A[t][:, j].std(0), B[t][:, j].std(0)
            sa, sb = A[t].std(0)[j], B[t].std(0)[j]
            if 0 < min(sa, sb) < 1e-9 or (sa == 0) != (sb == 0):
                print('left out', K, 'rows', t.sum(), 'column', j, 'sd', sa, sb, 'values', sorted(set(A[t][:, j]))[:3])
            if sa > 0:
                ratio = np.abs((A[rep][:, j] - A[t][:, j].mean()) / sa).max()
                if ratio > 1e3:
                    print('left out', K, 'rows', t.sum(), 'column', j, 'largest standardised value', ratio)
