"""PC timing of the two per-action steps of the scoring entry on constructed numbers, to size the real run.  No ledger, no label."""
import sys
import time
from pathlib import Path
import numpy as np
B = Path(__file__).resolve().parent / 'bundle_s07_unbound/candidate_01'
sys.path.insert(0, str(B))
from wfledger import radii, scoring  # noqa: E402
rng = np.random.default_rng(3)
N = 600
gt = np.cumsum(rng.normal(size=(30, 2)), 0)
t = (np.cumsum(rng.normal(size=(N, 64, 30, 2)), 2) + gt).astype(np.float32)
p = rng.random((N, 64)); p = (p / p.sum(1, keepdims=True)).astype(np.float32)
kept = np.argsort(-p, 1)[:, :6]
top = p.argmax(1)
a = time.perf_counter()
rows = [scoring.loss_row(t[i], p[i], gt, int(top[i]), kept[i])[0] for i in range(N)]
b = time.perf_counter()
for i in range(120):
    radii.action_radii(t[i], p[i], gt, rows[i], kept[i], int(top[0]))
c = time.perf_counter()
L, R = (b - a) / N, (c - b) / 120
T = 2563170
print('loss_row %.3f ms per action, radii %.3f ms per action' % (L * 1e3, R * 1e3))
print('one ledger of %d actions: losses, one process %.2f h; radii, 16 processes %.2f h; two ledgers %.1f h' % (T, L * T / 3600, R * T / 3600 / 16, 2 * (L * T / 3600 + R * T / 3600 / 16)))
