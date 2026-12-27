"""Made-up data only: columns that are constant up to rounding inside a training subset. Usage: diag03.py <data folder>"""
import itertools, sys
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HERE / 'rehearsal'), str(HERE / 'code')]
import numpy as np
import direct41
from fit29 import features_v1, independent, main
parts = direct41.J(Path(sys.argv[1]) / 'parts.json')
ms = [m for m in direct41.load(parts) if m.outs]
a = np.array([main.features.history_columns(m.history, 31 + len(m.outs), len(m.outs))[1] for m in ms])
b = np.array([direct41.context(m)[0] for m in ms])
f = np.array([independent.fold(m.sid) for m in ms])
print('windows with candidates per fold', np.bincount(f, minlength=5))
for r in (1, 2, 3):
    for K in itertools.combinations(range(5), r):
        t = ~np.isin(f, K)
        if not t.any():
            continue
        s, u = a[t].std(0), b[t].std(0)
        for j in np.flatnonzero((s < 1e-12) != (u < 1e-12)) if False else np.flatnonzero(((s < 1e-12) | (u < 1e-12)) & ((s != 0) | (u != 0))):
            print('left out', K, 'rows', t.sum(), features_v1.CTX_NAMES[j], 'sd main', s[j], 'sd second', u[j])
