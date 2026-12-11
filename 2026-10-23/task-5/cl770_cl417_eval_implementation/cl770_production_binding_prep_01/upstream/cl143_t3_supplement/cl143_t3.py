"""CL143: T3 supplement (label-free).  New script; no existing function is changed.

Group A: S0 inputs of the cache_v2 windows with n_occ < 14 (must be 423), sorted by window_id.
Group B: all deletion states (cl131.semantics.build_actions) of the 100 throughput-list windows (must be 1,400),
         ordered by (list order, o ascending).
A fully invalid slot = obj_trajs_mask all zero over the 21 history frames.  The perturbation touches only those
slots' values in obj_trajs (all 39 channels) - the only per-slot array the AutoBot forward reads besides the mask
(model_adapter.LabelFreeAutoBot.forward takes obj_trajs, obj_trajs_mask, map_polylines, map_polylines_mask,
track_index; obj_trajs_pos / obj_trajs_last_pos are not inputs of the forward).  The mask and every other input
are left unchanged.
P1 constant 7.0; P2 copy of the first occupied NON-TARGET slot (slot 1 when occupied; inputs without an occupied
non-target slot are skipped and counted); P3 uniform [-50, 50) from PCG64(SeedSequence([20261113, 143, idx])).
Passes R0, R0', P1, P2, P3 use identical batch splits and in-batch positions.  Only model outputs are compared.
"""
import argparse
import csv
import json
import sys

import numpy as np

from cl131 import cache_build as CB
from cl131 import ledger as L
from cl131 import semantics as S
from cl131.common import A, A_DEL, InvariantFailed

B_OFFSET = 100000


def invalid_slots(mask):
    return [k for k in range(mask.shape[0]) if not np.any(mask[k])]


def p3_values(idx, shape):
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261113, 143, idx])))
    v = rng.uniform(-50.0, 50.0, size=shape).astype(np.float32)
    v[v >= np.float32(50.0)] = np.nextafter(np.float32(50.0), np.float32(0.0))   # keep [-50, 50) after the float32 cast
    return v


def perturb(obj_trajs, mask, kind, idx):
    """Returns (perturbed obj_trajs, skipped).  Only fully invalid slots change."""
    inv = invalid_slots(mask)
    out = obj_trajs.copy()
    if kind == 'P1':
        for k in inv:
            out[k] = np.float32(7.0)
    elif kind == 'P2':
        occ = [k for k in range(1, A) if np.any(mask[k])]
        if not occ:
            return out, True
        for k in inv:
            out[k] = obj_trajs[occ[0]]
    elif kind == 'P3':
        vals = p3_values(idx, (len(inv),) + obj_trajs.shape[1:])
        for n, k in enumerate(inv):
            out[k] = vals[n]
    else:
        raise ValueError(kind)
    if not np.all(np.isfinite(out)):
        raise InvariantFailed('non-finite value in a perturbed input')
    if out.tobytes() == obj_trajs.tobytes():
        raise InvariantFailed('%s left input %d unchanged' % (kind, idx))
    return out, False


def make_a_input(meta, arr, idx):
    """Group A: the S0 input of a window with n_occ < 14; its fully invalid slots must be exactly the tail 1+n_occ..14."""
    m = arr['s0_obj_trajs_mask']
    inv = invalid_slots(m)
    if len(inv) != 14 - meta['n_occ'] or inv != list(range(1 + meta['n_occ'], A)):
        raise InvariantFailed('%s: invalid slots %r, n_occ %d' % (meta['window_id'], inv, meta['n_occ']))
    return {'group': 'A', 'idx': idx, 'window_id': meta['window_id'], 'o_slot': -1, 'n_invalid': len(inv),
            'obj_trajs': arr['s0_obj_trajs'], 'obj_trajs_mask': m, 'map': arr['w_map_polylines'], 'map_mask': arr['w_map_polylines_mask']}


def make_b_inputs(meta, arr, start):
    """Group B: the 14 deletion states of a full-S0 window, built with the existing cl131.semantics.build_actions;
    each must have exactly one fully invalid slot, the last one."""
    s0, cand = L.window_batches(meta, arr)
    acts = [a for a in L.actions_for(meta) if a[0] == A_DEL]
    built = S.build_actions(s0, cand, acts)
    out = []
    for j, (_, o, _) in enumerate(acts):
        m = built['obj_trajs_mask'][j]
        inv = invalid_slots(m)
        if inv != [A - 1]:
            raise InvariantFailed('%s D(%d): invalid slots %r, expected [14]' % (meta['window_id'], o, inv))
        out.append({'group': 'B', 'idx': B_OFFSET + start + j, 'window_id': meta['window_id'], 'o_slot': o, 'n_invalid': 1,
                    'obj_trajs': built['obj_trajs'][j], 'obj_trajs_mask': m, 'map': arr['w_map_polylines'], 'map_mask': arr['w_map_polylines_mask']})
    return out


def build_groups(cache_dir, list_csv):
    _, rows = CB.cache_index(cache_dir)
    metas = {}
    ga = []
    for wid in sorted(rows):
        meta, _ = CB.load_window(cache_dir, dict(rows[wid], npz_file=None))
        metas[wid] = meta
        if meta['status'] == 'cached' and meta['n_occ'] < 14:
            ga.append(wid)
    if len(ga) != 423:
        raise InvariantFailed('group A has %d windows, not 423' % len(ga))
    A_in, A_batches = [], []
    for wid in ga:
        meta, arr = CB.load_window(cache_dir, rows[wid])
        A_in.append(make_a_input(meta, arr, len(A_in)))
    for s in range(0, len(A_in), 128):
        A_batches.append(list(range(s, min(s + 128, len(A_in)))))
    lst = [r['window_id'] for r in csv.DictReader(open(list_csv, encoding='utf-8'))]
    B_in, B_batches = [], []
    for wid in lst:
        meta, arr = CB.load_window(cache_dir, rows[wid])
        start = len(B_in)
        B_in += make_b_inputs(meta, arr, start)
        B_batches.append(list(range(start, len(B_in))))
    if len(B_in) != 1400 or any(len(b) != 14 for b in B_batches):
        raise InvariantFailed('group B has %d inputs / batches %r' % (len(B_in), sorted({len(b) for b in B_batches})))
    return A_in, A_batches, B_in, B_batches


def forward_pass(adapter, inputs, batches, trajs):
    """trajs: list of obj_trajs arrays (one per input) to use in this pass.  Returns traj (n,6,60,5), probs (n,6)."""
    n = len(inputs)
    T = np.empty((n, 6, 60, 5), np.float32)
    P = np.empty((n, 6), np.float32)
    for b in batches:
        ot = np.stack([trajs[k] for k in b])
        om = np.stack([inputs[k]['obj_trajs_mask'] for k in b])
        mp = np.stack([inputs[k]['map'] for k in b])
        mm = np.stack([inputs[k]['map_mask'] for k in b])
        t, p = adapter.forward(ot, om, mp, mm, np.zeros(len(b), np.int64))
        T[b], P[b] = t, p
    return T, P


def run_group(adapter, inputs, batches):
    base = [x['obj_trajs'] for x in inputs]
    pert, skipped = {}, {}
    for kind in ('P1', 'P2', 'P3'):
        pert[kind], skipped[kind] = [], []
        for x in inputs:
            v, sk = perturb(x['obj_trajs'], x['obj_trajs_mask'], kind, x['idx'])
            pert[kind].append(x['obj_trajs'] if sk else v)    # skipped P2 inputs keep the original as a placeholder
            skipped[kind].append(sk)
    out = {'R0': forward_pass(adapter, inputs, batches, base), "R0'": forward_pass(adapter, inputs, batches, base)}
    for kind in ('P1', 'P2', 'P3'):
        out[kind] = forward_pass(adapter, inputs, batches, pert[kind])
    T0, P0 = out['R0']
    T1, P1 = out["R0'"]
    control = bool(T0.tobytes() == T1.tobytes() and P0.tobytes() == P1.tobytes()
                   and np.array_equal(np.argmax(P0, -1), np.argmax(P1, -1)))
    rows = []
    for k, x in enumerate(inputs):
        r = {'group': x['group'], 'idx': x['idx'], 'window_id': x['window_id'], 'o_slot': x['o_slot'], 'n_invalid': x['n_invalid']}
        for kind in ('P1', 'P2', 'P3'):
            T, P = out[kind]
            if skipped[kind][k]:
                r.update({kind + '_skipped': 1})
                continue
            d = np.abs(T[k][..., :2].astype(np.float64) - T0[k][..., :2].astype(np.float64))
            r.update({kind + '_skipped': 0, kind + '_traj_bitwise': int(T[k].tobytes() == T0[k].tobytes()),
                      kind + '_prob_bitwise': int(P[k].tobytes() == P0[k].tobytes()),
                      kind + '_top1_same': int(np.argmax(P[k]) == np.argmax(P0[k])),
                      kind + '_max_abs_xy': float(d.max()), kind + '_max_abs_prob': float(np.abs(P[k].astype(np.float64) - P0[k].astype(np.float64)).max()),
                      kind + '_nonfinite': int(not (np.all(np.isfinite(T[k])) and np.all(np.isfinite(P[k]))))})
        rows.append(r)
    return control, rows, {k: int(sum(v)) for k, v in skipped.items()}


def summarize(rows, group):
    out = {}
    for kind in ('P1', 'P2', 'P3'):
        rs = [r for r in rows if r['group'] == group and not r.get(kind + '_skipped')]
        inv = [r for r in rs if r[kind + '_traj_bitwise'] and r[kind + '_prob_bitwise'] and r[kind + '_top1_same']]
        out[kind] = {'inputs': len(rs), 'bitwise_unchanged': len(inv), 'changed': len(rs) - len(inv),
                     'top1_changes': sum(1 for r in rs if not r[kind + '_top1_same']),
                     'max_abs_xy': max((r[kind + '_max_abs_xy'] for r in rs), default=None),
                     'max_abs_prob': max((r[kind + '_max_abs_prob'] for r in rs), default=None),
                     'nonfinite': sum(r[kind + '_nonfinite'] for r in rs),
                     'skipped': sum(1 for r in rows if r['group'] == group and r.get(kind + '_skipped'))}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--cache', required=True)
    ap.add_argument('--list-csv', required=True)
    ap.add_argument('--out-prefix', required=True)
    ap.add_argument('--unitraj-root', required=True)
    ap.add_argument('--bound-json', required=True)
    ap.add_argument('--checkpoint', required=True)
    ap.add_argument('--checkpoint-sha256', required=True)
    ap.add_argument('--device', default='cuda:0')
    a = ap.parse_args(argv)
    from cl131.model_adapter import load_checkpoint_model
    A_in, A_b, B_in, B_b = build_groups(a.cache, a.list_csv)
    adapter = load_checkpoint_model(a.unitraj_root, json.load(open(a.bound_json, encoding='utf-8')), a.checkpoint,
                                    a.checkpoint_sha256, a.device, 'highest')
    rep = {'model': adapter.identity, 'groups': {}}
    rows = []
    for name, inputs, batches in (('A', A_in, A_b), ('B', B_in, B_b)):
        control, r, skipped = run_group(adapter, inputs, batches)
        rep['groups'][name] = {'inputs': len(inputs), 'batches': len(batches), 'control_R0_vs_R0prime_bitwise': control, 'skipped': skipped}
        if not control:
            rep['groups'][name]['verdict'] = 'unattributable: R0 and R0prime differ'
            json.dump(rep, open(a.out_prefix + '_summary.json', 'w', encoding='utf-8'), indent=1, sort_keys=True)
            print(json.dumps(rep['groups']))
            return 2
        rows += r
        rep['groups'][name]['summary'] = summarize(r, name)
    keys = sorted(set().union(*[r.keys() for r in rows]), key=lambda k: (k not in ('group', 'idx', 'window_id', 'o_slot', 'n_invalid'), k))
    with open(a.out_prefix + '_per_input.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=keys, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    json.dump(rep, open(a.out_prefix + '_summary.json', 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print(json.dumps(rep['groups']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
