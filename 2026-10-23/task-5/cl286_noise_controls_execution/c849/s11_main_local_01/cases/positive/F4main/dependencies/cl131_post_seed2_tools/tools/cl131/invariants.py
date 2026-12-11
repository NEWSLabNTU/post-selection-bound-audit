"""Tool 5: model-side invariant tests on cached windows (label-free).  Results are recorded whatever they are.

T3  invalid-slot perturbation: change only the values of fully invalid slots (mask all 0) and compare outputs.
T5  determinism: the same batch twice; trajectory xy <= 1e-5 m (per mode/time Euclidean), probabilities <= 1e-6,
    Top-1 identical (V1.2 3.3).
P   permutation of S0's occupied non-target slots (fixed permutations from a recorded seed).
B   batch composition / position flip: one window alone, first and last in a batch of other windows, and in a
    batch of different composition; compared with the alone result.
T1/T2/T4 are checked by cache_build (T1 vs H5) and ledger.check_window (T1 S0 path, T2, T4) on every window.
"""
import argparse
import json
import sys

import numpy as np

from . import cache_build as CB
from .common import load_json, read_bytes, A, AGENT_FIELDS, InvariantFailed
from .model_adapter import top1

TOL_TRAJ_M, TOL_PROB = 1e-5, 1e-6
PERM_SEED = 20261111


def compare(t1, p1, t2, p2):
    xy = np.hypot(t1[..., 0] - t2[..., 0], t1[..., 1] - t2[..., 1])
    d_traj = float(np.max(xy)) if xy.size else 0.0
    d_all = float(np.max(np.abs(t1 - t2))) if t1.size else 0.0
    d_prob = float(np.max(np.abs(p1 - p2))) if p1.size else 0.0
    same_top1 = bool(np.array_equal(top1(p1), top1(p2)))
    bitwise = bool(t1.tobytes() == t2.tobytes() and p1.tobytes() == p2.tobytes())
    return {'bitwise': bitwise, 'max_xy_m': d_traj, 'max_abs_all_params': d_all, 'max_prob': d_prob, 'top1_same': same_top1,
            'within_T5_tol': bool(d_traj <= TOL_TRAJ_M and d_prob <= TOL_PROB and same_top1)}


def _s0_batch(arrays, reps=1):
    ot, om = arrays['s0_obj_trajs'], arrays['s0_obj_trajs_mask']
    mp, mm = arrays['w_map_polylines'], arrays['w_map_polylines_mask']
    return (np.repeat(ot[None], reps, 0), np.repeat(om[None], reps, 0), np.repeat(mp[None], reps, 0),
            np.repeat(mm[None], reps, 0), np.zeros(reps, dtype=np.int64))


def t5_determinism(adapter, arrays, reps=4):
    b = _s0_batch(arrays, reps)
    t1, p1 = adapter.forward(*b)
    t2, p2 = adapter.forward(*b)
    res = compare(t1, p1, t2, p2)
    res['within_batch_rows_identical'] = bool(all(t1[0].tobytes() == t1[k].tobytes() for k in range(reps)))
    return res


def t3_invalid_slots(adapter, arrays, seed=PERM_SEED):
    om = arrays['s0_obj_trajs_mask']
    invalid = [k for k in range(1, A) if not om[k].any()]
    if not invalid:
        return {'applicable': False}
    rng = np.random.Generator(np.random.PCG64(seed))
    base = _s0_batch(arrays)
    ot = base[0].copy()
    for k in invalid:
        ot[0, k] = rng.normal(0, 50, size=ot[0, k].shape).astype(ot.dtype)
    t1, p1 = adapter.forward(*base)
    t2, p2 = adapter.forward(ot, *base[1:])
    return dict(compare(t1, p1, t2, p2), applicable=True, invalid_slots=invalid)


def permutation(adapter, arrays, n_perm=4, seed=PERM_SEED):
    om = arrays['s0_obj_trajs_mask']
    nv = int(sum(1 for k in range(A) if om[k].any()))
    occ = list(range(1, nv))
    if len(occ) < 2:
        return {'applicable': False}
    rng = np.random.Generator(np.random.PCG64(seed))
    perms = [occ[::-1]] + [list(rng.permutation(occ)) for _ in range(n_perm - 1)]
    base = _s0_batch(arrays)
    t0, p0 = adapter.forward(*base)
    out = []
    for perm in perms:
        order = [0] + [int(x) for x in perm] + list(range(nv, A))
        ot = base[0][:, order]
        omask = base[1][:, order]
        t, p = adapter.forward(ot, omask, *base[2:])
        out.append(dict(compare(t0, p0, t, p), perm=order))
    return {'applicable': True, 'seed': seed, 'results': out,
            'all_bitwise': all(r['bitwise'] for r in out), 'all_within_T5_tol': all(r['within_T5_tol'] for r in out)}


def batch_flip(adapter, target, others):
    """target/others: arrays dicts.  Compare target alone vs first / last / reversed-mixed batches."""
    def stack(items):
        bs = [_s0_batch(a) for a in items]
        return tuple(np.concatenate([b[k] for b in bs], 0) for k in range(5))

    def pad_maps(items):
        r = max(a['w_map_polylines'].shape[0] for a in items)
        out = []
        for a in items:
            if a['w_map_polylines'].shape[0] != r:
                raise InvariantFailed('map row counts differ inside one batch')
            out.append(a)
        return out

    alone_t, alone_p = adapter.forward(*_s0_batch(target))
    res = {}
    layouts = {'first': [target] + others, 'last': others + [target],
               'middle_reversed': others[::-1][:len(others) // 2] + [target] + others[::-1][len(others) // 2:]}
    for name, items in layouts.items():
        items = pad_maps(items)
        t, p = adapter.forward(*stack(items))
        pos = [k for k, a in enumerate(items) if a is target][0]
        res[name] = dict(compare(alone_t, alone_p, t[pos:pos + 1], p[pos:pos + 1]), position=pos, batch=len(items))
    res['all_bitwise'] = all(v['bitwise'] for v in res.values() if isinstance(v, dict))
    res['all_within_T5_tol'] = all(v['within_T5_tol'] for v in res.values() if isinstance(v, dict))
    return res


def run_all(adapter, cache_dir, windows, others_per_flip=7):
    _, rows = CB.cache_index(cache_dir)
    loaded = []
    for wid in windows:
        meta, arrays = CB.load_window(cache_dir, rows[wid])
        if meta['status'] == 'cached':
            loaded.append((wid, arrays))
    report = {'windows': [w for w, _ in loaded], 'T5': {}, 'T3': {}, 'permutation': {}, 'batch_flip': {}}
    for k, (wid, arrays) in enumerate(loaded):
        report['T5'][wid] = t5_determinism(adapter, arrays)
        report['T3'][wid] = t3_invalid_slots(adapter, arrays)
        report['permutation'][wid] = permutation(adapter, arrays)
        others = [a for j, (_, a) in enumerate(loaded) if j != k][:others_per_flip]
        if others:
            report['batch_flip'][wid] = batch_flip(adapter, arrays, others)
    report['summary'] = {
        'T5_pass': all(v['within_T5_tol'] for v in report['T5'].values()),
        'T3_bitwise': [w for w, v in report['T3'].items() if v.get('applicable') and v['bitwise']],
        'T3_changed': [w for w, v in report['T3'].items() if v.get('applicable') and not v['bitwise']],
        'perm_bitwise': all(v['all_bitwise'] for v in report['permutation'].values() if v.get('applicable')),
        'perm_within_tol': all(v['all_within_T5_tol'] for v in report['permutation'].values() if v.get('applicable')),
        'batch_flip_bitwise': all(v['all_bitwise'] for v in report['batch_flip'].values()),
        'batch_flip_within_tol': all(v['all_within_T5_tol'] for v in report['batch_flip'].values())}
    return report


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL131 tool 5: T3/T5/permutation/batch-flip on cached windows')
    ap.add_argument('--cache', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--unitraj-root', required=True)
    ap.add_argument('--bound-json', required=True)
    ap.add_argument('--checkpoint', required=True)
    ap.add_argument('--checkpoint-sha256', required=True)
    ap.add_argument('--device', required=True)
    ap.add_argument('--matmul-precision', required=True, choices=('highest', 'high', 'medium'))
    ap.add_argument('--windows', required=True)
    a = ap.parse_args(argv)
    from .model_adapter import load_checkpoint_model
    adapter = load_checkpoint_model(a.unitraj_root, load_json(a.bound_json), a.checkpoint,
                                    a.checkpoint_sha256, a.device, a.matmul_precision)
    windows = [l.strip() for l in open(a.windows, encoding='utf-8') if l.strip()]
    rep = run_all(adapter, a.cache, windows)
    rep['model'] = adapter.identity
    json.dump(rep, open(a.out, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print(json.dumps(rep['summary']))


if __name__ == '__main__':
    sys.exit(main())
