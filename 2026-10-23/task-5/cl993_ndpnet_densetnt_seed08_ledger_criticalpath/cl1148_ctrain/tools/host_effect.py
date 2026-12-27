"""CL1148 design question 1: how much the 118-against-133 difference of DenseTNT's forward moves a per-stratum median. Label-free.
Data: S0 rows of the 5,858 evaluation windows (no perturbation), 133 = formal ledgers, 118 = CL1081 run; both already on the PC. Stand-in for the error e: r = Top-1(t) - t * (first Top-1 step on 133), in the heading
frame (what the model adds to constant velocity; no future is read). Stand-in for v0: length of the first step / 0.1 s. Strata, quantile and median rules as in the C-train table.
Prints only differences between the two hosts and the width of the sampling error; no table of r. Usage: python -B host_effect.py"""
import gzip, json, math, sqlite3, struct, sys
from pathlib import Path

import numpy as np

CP = Path(__file__).resolve().parents[2]; S = CP / 'dense_s0pre118'; RUN = {20261006: 's0_06a', 20261007: 's0_07', 20261008: 's0_08'}
table = {r['window_id']: r['pose'] for r in map(json.loads, (CP / 'cl1147_118_abd/data/windows.jsonl').read_text(encoding='utf-8').splitlines())}


def rows133(seed):
    out = {}
    with gzip.open(S / f'rows/s0_rows_{seed}.gz', 'rb') as f:
        while lens := f.read(12):
            a, b, c = struct.unpack('<III', lens); body = f.read(a + b + c); head = json.loads(body[:a])
            out[head[3]] = (np.frombuffer(body[a:a + b], '<f8').reshape(6, 60, 2)[:, :30], np.frombuffer(body[a + b:], '<f8'))
    return out


def rows118(seed):
    db = sqlite3.connect((S / 'runs' / RUN[seed] / 'S0_0.sqlite').as_uri() + '?mode=ro&immutable=1', uri=True)
    return {w: (np.frombuffer(x, '<f8').reshape(6, 30, 2), np.frombuffer(s, '<f8')) for w, x, s in db.execute("SELECT window_id, xy30, scores FROM rows WHERE key='S0'")}


def top1(rows, ids):
    out = np.empty((len(ids), 30, 2))
    for i, w in enumerate(ids):
        xy, sc = rows[w]; x, y, h = table[w]; d = xy[int(sc.argmax())] - (x, y); c, s = math.cos(h), math.sin(h); out[i] = np.stack([d[:, 0] * c + d[:, 1] * s, -d[:, 0] * s + d[:, 1] * c], -1)
    return out


def residual(p, ref):
    v0 = np.hypot(ref[:, 0, 0], ref[:, 0, 1]) / 0.1; return v0, p - np.arange(1, 31)[None, :, None] * ref[:, :1]


def medians(v0, r):
    use = v0 >= 0.5; v, q = v0[use], r[use]; cuts = np.quantile(v, np.arange(1, 10) / 10, method='linear'); k = np.searchsorted(cuts, v, side='right'); return np.stack([np.median(q[k == j], 0) for j in range(10)]), use, k, q


def compare(a, b):
    """Largest change of a cell, and the same change divided by the cell's sampling error (distance of the order statistics half a root-n to each side of the median, halved)."""
    ma, *_ = medians(*residual(a, b)); mb, use, k, q = medians(*residual(b, b)); d = np.abs(ma - mb); se = np.empty_like(d)
    for j in range(10):
        s = np.sort(q[k == j], 0); n = len(s); h = max(1, int(round(math.sqrt(n) / 2))); se[j] = (s[n // 2 + h] - s[n // 2 - h]) / 2
    d, se = d[:, 1:], se[:, 1:]; return d, d / se, np.bincount(k, minlength=10)


for seed in RUN:
    A, B = rows118(seed), rows133(seed); ids = sorted(B); assert set(A) == set(B) and len(ids) == 5858
    a, b = top1(A, ids), top1(B, ids); diff = np.abs(a - b).max((1, 2)); flips = sum(int(A[w][1].argmax()) != int(B[w][1].argmax()) for w in ids); d, ratio, n = compare(a, b)
    print(f'SEED {seed} windows {len(ids)} first_choice_changes {flips} top1_over_1e-3_m {int((diff > 1e-3).sum())} top1_max_m {diff.max():.3f} top1_median_m {np.median(diff):.1e}')
    print(f'MEDIAN_CELLS {seed} cells {d.size} largest_change_m {d.max():.2e} cells_over_1e-3_m {int((d > 1e-3).sum())} median_change_m {np.median(d):.1e} largest_change_over_sampling_error {ratio.max():.3f} cells_with_ratio_over_0.1 {int((ratio > 0.1).sum())} per_stratum_min {n.min()} max {n.max()}')
    moved, r2, _ = compare(a + np.array([0, 0.01]) * (np.arange(1, 31)[None, :, None] / 30) ** 2, b); print(f'NEGATIVE {seed} a sideways drift reaching 1 cm at 3 s (quadratic in time) added on one host changes a cell by {moved.max():.1e} m:', 'seen' if moved.max() > 5e-3 else 'NOT SEEN')
