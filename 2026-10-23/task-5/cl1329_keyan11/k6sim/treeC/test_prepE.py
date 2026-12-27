"""Research 11, CL1329. Synthetic only. Byte comparison, under the interpreter of the timing runs,
of the stacked row-distance forms of tree E against the per-row lines of reader_r2.score_prepared.
Usage: python -I -B test_prepE.py
"""
import sys
import numpy as np

print(sys.version.split()[0], np.__version__)
rng = np.random.default_rng(1329)
bad = cells = 0
for n in (1, 2, 33, 156, 961, 2884):
    rows = [rng.normal(scale=40., size=(6, 30, 2)) for _ in range(n)]
    tops = [int(v) for v in rng.integers(0, 6, size=n)]
    gt = rng.normal(scale=40., size=(30, 2))
    rows[0][tops[0]] = gt                      # zero distance
    if n > 2:
        rows[2] = rows[1].copy()
        rows[-1] = rows[-1] * 1e6
    a = [float(1000 * np.linalg.norm(xy[top] - gt, axis=1).mean()) for xy, top in zip(rows, tops)]
    b = [(1000 * np.linalg.norm(xy - gt, axis=2).mean(axis=1)).tolist() for xy in rows]
    XY = np.stack(rows)
    TOP = XY[np.arange(n), tops]
    a2 = (1000 * np.linalg.norm(TOP - gt, axis=2).mean(axis=1)).tolist()
    b2 = (1000 * np.linalg.norm(XY - gt, axis=3).mean(axis=2)).tolist()
    ok = (np.array(a).tobytes() == np.array(a2).tobytes() and np.array(b).tobytes() == np.array(b2).tobytes()
          and all(type(v) is float for v in a2) and all(type(v) is float for r in b2 for v in r)
          and len(a2) == n and len(b2) == n and all(len(r) == 6 for r in b2))
    bad += not ok
    cells += 7 * n
print('values compared', cells, 'failed sizes', bad)
print('RESULT', 'PASS' if bad == 0 else 'FAIL')
sys.exit(1 if bad else 0)
