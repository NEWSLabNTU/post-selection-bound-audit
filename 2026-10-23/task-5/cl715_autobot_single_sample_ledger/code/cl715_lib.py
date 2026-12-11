"""CL715 shared comparisons (label-free). Numpy only; imports nothing from the deployed tool, so it can be unit-tested anywhere.

Row comparison (A1-A3): one action's model output (traj (MODES, FUT, 5) float32, probs (MODES,) float32) against the formal
ledger's stored output for the same action. "bitwise" means the raw bytes of both arrays are equal. Differences are reported as
max |a - b| over all stored trajectory parameters, over the first 30 frames of x and y only (xy30), and over the probabilities.

Ledger comparison (B): per action, formal traj[:, :, :30, :2] (formal store 'full' keeps 60 frames x 5 parameters; only the first
30 frames of x, y are compared, so the 60/30 frame layouts cannot be misaligned) against the new ledger's xy30 traj; the four
quantities of dispatch section 3 row B. Units: trajectories in metres as stored; the Top-1 distance is reported in millimetres.
"""
import json
import os

import numpy as np

XY30 = (slice(None), slice(0, 30), slice(0, 2))


def row_compare(t_new, p_new, t_ref, p_ref):
    """t_*: (MODES, FUT, 5) float32; p_*: (MODES,) float32."""
    t_new, p_new, t_ref, p_ref = (np.asarray(x) for x in (t_new, p_new, t_ref, p_ref))
    if t_new.shape != t_ref.shape or p_new.shape != p_ref.shape or t_new.dtype != t_ref.dtype or p_new.dtype != p_ref.dtype:
        raise ValueError('shape/dtype mismatch: %s %s vs %s %s' % (t_new.shape, t_new.dtype, t_ref.shape, t_ref.dtype))
    bitwise = (np.ascontiguousarray(t_new).tobytes() == np.ascontiguousarray(t_ref).tobytes()
               and np.ascontiguousarray(p_new).tobytes() == np.ascontiguousarray(p_ref).tobytes())
    d_all = float(np.max(np.abs(t_new.astype(np.float64) - t_ref.astype(np.float64))))
    d_xy30 = float(np.max(np.abs(t_new[XY30].astype(np.float64) - t_ref[XY30].astype(np.float64))))
    d_p = float(np.max(np.abs(p_new.astype(np.float64) - p_ref.astype(np.float64))))
    return {'bitwise': bool(bitwise), 'max_traj_all': d_all, 'max_traj_xy30': d_xy30, 'max_probs': d_p}


def top1(probs):
    """Same convention as the deployed model_adapter.top1: argmax over modes, lowest index on exact ties."""
    return np.argmax(np.asarray(probs), axis=-1).astype(np.int16)


def summarize_rows(results):
    """results: list of row_compare dicts -> counts and maxima."""
    n = len(results)
    same = sum(1 for r in results if r['bitwise'])
    out = {'rows': n, 'bitwise_same': same, 'different': n - same}
    for k in ('max_traj_all', 'max_traj_xy30', 'max_probs'):
        out[k] = max((r[k] for r in results), default=0.0)
    return out


def compare_window_b(f_traj, f_probs, n_traj, n_probs):
    """B quantities for one window. f_traj: formal (n, MODES, 60, 5) or (n, MODES, 30, 2); n_traj: new (n, MODES, 30, 2).
    Returns (stats dict, per-action Top-1 distance in mm with NaN where Top-1 differs)."""
    fx = np.asarray(f_traj)[:, :, 0:30, 0:2].astype(np.float64)
    nx = np.asarray(n_traj)[:, :, 0:30, 0:2].astype(np.float64)
    if fx.shape != nx.shape:
        raise ValueError('trajectory shapes differ after slicing: %s vs %s' % (fx.shape, nx.shape))
    fp, np_ = np.asarray(f_probs).astype(np.float64), np.asarray(n_probs).astype(np.float64)
    t1f, t1n = top1(f_probs), top1(n_probs)
    same = t1f == t1n
    idx = np.arange(fx.shape[0])
    d = np.full(fx.shape[0], np.nan)
    if same.any():
        a = fx[idx[same], t1f[same]]          # (m, 30, 2)
        b = nx[idx[same], t1n[same]]
        d[same] = np.sqrt(((a - b) ** 2).sum(-1)).mean(-1) * 1000.0
    st = {'actions': int(fx.shape[0]),
          'max_abs_xy30_all_modes': float(np.max(np.abs(fx - nx))) if fx.size else 0.0,
          'max_abs_probs': float(np.max(np.abs(fp - np_))) if fp.size else 0.0,
          'top1_different': int((~same).sum()),
          'top1_same': int(same.sum()),
          'max_top1_mean_dist_mm': float(np.nanmax(d)) if same.any() else 0.0,
          'n_dist_gt_0p01mm': int(np.sum(d[same] > 0.01)),
          'n_dist_gt_0p1mm': int(np.sum(d[same] > 0.1))}
    return st, d


def merge_b(total, st):
    if not total:
        return dict(st)
    out = dict(total)
    for k in ('actions', 'top1_different', 'top1_same', 'n_dist_gt_0p01mm', 'n_dist_gt_0p1mm'):
        out[k] = total[k] + st[k]
    for k in ('max_abs_xy30_all_modes', 'max_abs_probs', 'max_top1_mean_dist_mm'):
        out[k] = max(total[k], st[k])
    return out


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def read_jsonl(path):
    with open(path, encoding='utf-8') as fh:
        return [json.loads(l) for l in fh if l.strip()]


def write_new(path, text):
    """Exclusive create: never overwrites."""
    with open(path, 'x', encoding='utf-8') as fh:
        fh.write(text)


def exists_any(paths):
    return [p for p in paths if os.path.exists(p)]
