"""CL429 independent recomputation of the C-train tables (brief, constraint 6).  Pure numpy; imports nothing from
cl243_core, cl244_core, cl254_core or cl429_tables.  Layers are counted by comparison (not searchsorted) and medians
are taken from a sort (not numpy.median); the cut points use numpy.quantile (linear), which the frozen text names.

usage: python cl429_recompute.py --input RECORDS.npz --tables DIR [--seeds 20261006,20261007,20261008]
Prints only booleans / counts / fixed codes; writes nothing.  rc 0 = all bitwise equal, 5 = a difference.
"""
import argparse
import json
import os
import sys

import numpy as np


def emit(ev, **kv):
    print(json.dumps(dict(ev=ev, **kv), sort_keys=True), flush=True)


def sorted_median(x):
    """Median along axis 0 from an explicit sort: middle element, or (lower + upper) / 2 for an even count."""
    s = np.sort(np.asarray(x, dtype=np.float64), axis=0, kind='mergesort')
    n = s.shape[0]
    if n % 2:
        return s[n // 2].copy()
    return (s[n // 2 - 1] + s[n // 2]) / 2.0


def recompute(E, v0):
    v0 = np.asarray(v0, dtype=np.float64)
    keep = v0 >= 0.5
    vf, Ef = v0[keep], np.asarray(E, dtype=np.float64)[keep]
    probs = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9], dtype=np.float64) / 10.0
    cuts = np.quantile(vf, probs)
    layer = (vf[:, None] >= cuts[None, :]).sum(axis=1)          # number of cut points <= v0
    counts = [int((layer == k).sum()) for k in range(10)]
    values = np.full((10, 30, 2), np.nan)
    for k in range(10):
        if counts[k]:
            values[k] = sorted_median(Ef[layer == k])
    return cuts, values, counts


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True)
    ap.add_argument('--tables', required=True)
    ap.add_argument('--seeds', default='20261006,20261007,20261008')
    a = ap.parse_args(argv)
    try:
        seeds = [int(s) for s in a.seeds.split(',')]
        with np.load(a.input, allow_pickle=False) as z:
            v0 = np.array(z['v0'])
            Es = {s: np.array(z['e_%d' % s]) for s in seeds}
        all_ok = True
        for s in seeds:
            cuts, values, counts = recompute(Es[s], v0)
            with np.load(os.path.join(a.tables, 'C_TRAIN_%d.npz' % s), allow_pickle=False) as t:
                files = sorted(t.files)
                mc, mv = np.array(t['cuts']), np.array(t['values'])
            same_cuts = mc.dtype == np.float64 and mc.shape == cuts.shape and mc.tobytes() == cuts.tobytes()
            same_vals = mv.dtype == np.float64 and mv.shape == values.shape and mv.tobytes() == values.tobytes()
            ok = bool(files == ['cuts', 'values'] and same_cuts and same_vals)
            all_ok &= ok
            emit('recompute', seed=s, layer_counts=counts, npz_members=files, cuts_bitwise_equal=bool(same_cuts),
                 values_bitwise_equal=bool(same_vals), finite=bool(np.isfinite(values).all()), equal=ok)
        emit('recompute_done', all_bitwise_equal=bool(all_ok))
        return 0 if all_ok else 5
    except BaseException:  # noqa: BLE001
        emit('stop', code='E599')
        return 4


if __name__ == '__main__':
    sys.exit(main())
