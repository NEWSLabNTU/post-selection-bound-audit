"""Tool 4: scoring step - join truth to a ledger.  Refuses dev unless explicitly unlocked; never confirmation/sealed.

J = Top-1 ADE over +0.1..+3.0 s (first 30 output frames), ego, mm; also minADE.  Top-1 = argmax of the stored
probabilities, lowest mode on ties.  ADE / multimodal metrics are cl100 ego_scorer's own functions (SHA-bound).
Per action: D_w(a) = J(S0) - J(a).  Zero-extension columns: G_del(o) = D(D(o)); G_swap(o,i) = D(R(o,i));
G_fill(o,i) = J(D(o)) - J(R(o,i)).  H_w = max(0, max_i,o G_swap) over A_all, 0 when L_w = 0.
T6 (definition identity) self-check: G_swap - G_del - G_fill per swap.  V1.2 5.2: R_geom = J(y0[m0]) - J(ya[m0]),
R_switch = J(ya[m0]) - J(ya[m1]), D = R_geom + R_switch.
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import math
import os
import sys

import numpy as np

from . import cache_build as CB
from . import ledger as L
from .common import (load_json, read_bytes, A_S0, A_DEL, A_REP, SCORE_FRAMES, BlindRefused, InvariantFailed, H5_TRUTH_FIELDS, check_split,
                     guard_path, sha256_file)

EGO_SCORER_SHA256 = '2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5'
REFERENCE_PREDICTORS_SHA256 = 'c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb'
T6_TOL_MM = 1e-6


def load_ego_scorer(directory):
    for name, want in (('reference_predictors.py', REFERENCE_PREDICTORS_SHA256), ('ego_scorer.py', EGO_SCORER_SHA256)):
        got = sha256_file(os.path.join(directory, name))
        if got != want:
            raise InvariantFailed('%s SHA %s != %s' % (name, got, want))
    if directory not in sys.path:
        sys.path.insert(0, directory)
    spec = importlib.util.spec_from_file_location('cl131_ego_scorer', os.path.join(directory, 'ego_scorer.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class DictTruth:
    """{window_id: (gt (>=30, >=2), mask (>=30,))} - synthetic or training-split truth."""

    def __init__(self, split, table, unlock=None):
        self.gate = check_split(split, 'scoring', unlock)
        self.table = table

    def get(self, wid):
        return self.table[wid]


class H5Truth:
    """center_gt_trajs / center_gt_trajs_mask of the ego group, constructed only after the split gate passes."""

    def __init__(self, split, h5_path, cache_dir, purpose='scoring', unlock=None):
        self.gate = check_split(split, purpose, unlock)
        import h5py
        self.f = h5py.File(guard_path(h5_path), 'r')
        _, rows = CB.cache_index(cache_dir)
        self.group = {}
        for wid, row in rows.items():
            meta, _ = CB.load_window(cache_dir, dict(row, npz_file=None))
            if meta.get('h5_group'):
                self.group[wid] = meta['h5_group']

    def get(self, wid):
        g = self.f[self.group[wid]]
        return np.asarray(g['center_gt_trajs'][()]), np.asarray(g['center_gt_trajs_mask'][()])


def _J(ES, traj_xy, probs, gt, mask):
    m = ES.multimodal_metrics(traj_xy, probs, gt, mask)
    return m


def score_window(ES, arrays, side, gt, mask):
    m30 = np.asarray(mask)[:SCORE_FRAMES]
    if not np.all(m30.astype(bool)):
        return None, {'window_id': side['window_id'], 'scorable': False, 'reason': 'not all 30 scoring frames valid'}
    traj = arrays['traj'][..., :2]
    probs = arrays['probs']
    n = len(probs)
    J = np.empty(n)
    minade = np.empty(n)
    per_mode = np.empty((n, probs.shape[1]))
    for j in range(n):
        r = _J(ES, traj[j], probs[j], gt, m30)
        J[j], minade[j] = r['top1_ade'], r['min_ade']
        per_mode[j] = r['per_mode_ade']
    k = arrays['a_type']
    s0 = int(np.flatnonzero(k == A_S0)[0])
    m0 = int(arrays['top1'][s0])
    if int(np.argmax(probs[s0])) != m0:
        raise InvariantFailed('stored Top-1 differs from argmax')
    J0 = J[s0]
    D = J0 - J
    J_at_m0 = per_mode[:, m0]
    o, i = arrays['o_slot'], arrays['i_index']
    del_J = {int(o[j]): J[j] for j in range(n) if k[j] == A_DEL}
    rows = []
    t6_max = 0.0
    dec_max = 0.0
    for j in range(n):
        row = {'window_id': side['window_id'], 'a_type': int(k[j]), 'o_slot': int(o[j]),
               'o_id': side['slot_ids'][int(o[j])] if o[j] >= 0 else '', 'i_id': side['cand_ids'][int(i[j])] if i[j] >= 0 else '',
               'J_top1_mm': J[j], 'minADE_mm': minade[j], 'top1_mode': int(arrays['top1'][j]), 'J_at_m0_mm': J_at_m0[j],
               'D_mm': D[j], 'R_geom_mm': J0 - J_at_m0[j], 'R_switch_mm': J_at_m0[j] - J[j],
               'mode_switch': int(arrays['top1'][j]) != m0, 'G_del_mm': '', 'G_fill_mm': '', 'T6_residual_mm': ''}
        dec_max = max(dec_max, abs(D[j] - (row['R_geom_mm'] + row['R_switch_mm'])))
        if k[j] == A_DEL:
            row['G_del_mm'] = D[j]
        elif k[j] == A_REP:
            g_del = J0 - del_J[int(o[j])]
            g_fill = del_J[int(o[j])] - J[j]
            row['G_del_mm'], row['G_fill_mm'] = g_del, g_fill
            row['T6_residual_mm'] = D[j] - (g_del + g_fill)
            t6_max = max(t6_max, abs(row['T6_residual_mm']))
        rows.append(row)
    swaps = D[k == A_REP]
    H = max(0.0, float(swaps.max())) if len(swaps) else 0.0
    if t6_max > T6_TOL_MM or dec_max > T6_TOL_MM:
        raise InvariantFailed('%s: T6/decomposition residual %.3g/%.3g mm' % (side['window_id'], t6_max, dec_max))
    wrow = {'window_id': side['window_id'], 'scorable': True, 'J_S0_mm': J0, 'minADE_S0_mm': minade[s0], 'm0': m0,
            'L_w': len(side['cand_ids']), 'n_occ': int((k == A_DEL).sum()), 'H_w_mm': H,
            'zero_extension': len(swaps) == 0, 'best_swap': int(np.flatnonzero(k == A_REP)[np.argmax(swaps)]) if len(swaps) else -1,
            'max_G_del_mm': float(D[k == A_DEL].max()) if (k == A_DEL).any() else 0.0,
            'T6_max_abs_mm': t6_max, 'switch_share_of_swaps': float(np.mean(arrays['top1'][k == A_REP] != m0)) if len(swaps) else 0.0}
    return rows, wrow


def score_ledger(ledger_dir, cache_dir, truth, scorer_dir, out_dir):
    """`truth` must already have passed check_split (its constructor does that)."""
    if not getattr(truth, 'gate', None):
        raise BlindRefused('truth source without a passed split gate')
    header = load_json(os.path.join(ledger_dir, 'HEADER.json'))
    if header['split'] != truth.gate['split']:
        raise BlindRefused('ledger split %s != truth gate split %s' % (header['split'], truth.gate['split']))
    if header['split'] == 'dev' and not truth.gate.get('unlocked'):
        raise BlindRefused('dev ledger with a truth source that was not unlocked')
    ES = load_ego_scorer(scorer_dir)
    _, crows = CB.cache_index(cache_dir)
    meta_by = {}
    rows_all, wrows = [], []
    for wid, lrow in sorted(L._ledger_rows(ledger_dir).items()):
        arrays, side = L.load_shard(ledger_dir, lrow)
        meta, _ = CB.load_window(cache_dir, dict(crows[wid], npz_file=None))
        gt, mask = truth.get(wid)
        rows, wrow = score_window(ES, arrays, side, gt, mask)
        wrow.update(vehicle_day=meta['vehicle_day'], recording_id=meta['recording_id'],
                    ego_speed_t0_mps=meta.get('ego_speed_t0_mps'), N_w=meta['N_w'])
        wrows.append(wrow)
        if rows:
            for r in rows:
                r.update(vehicle_day=meta['vehicle_day'], recording_id=meta['recording_id'])
            rows_all.extend(rows)
    os.makedirs(guard_path(out_dir), exist_ok=True)
    for name, rows in (('actions.csv', rows_all), ('windows.csv', wrows)):
        if rows:
            keys = sorted(set().union(*[r.keys() for r in rows]))
            with open(os.path.join(out_dir, name), 'w', newline='', encoding='utf-8') as f:
                w = csv.DictWriter(f, fieldnames=keys)
                w.writeheader()
                w.writerows(rows)
    scored = [r for r in wrows if r['scorable']]
    agg = {}
    if scored:
        for field in ('J_S0_mm', 'H_w_mm', 'minADE_S0_mm'):
            # ego_scorer.aggregate: window -> recording -> vehicle-day, equal day weight; the day key is the registered vehicle_day
            a = ES.aggregate([{**r, 'identity': r['window_id'], 'vehicle_id': r['vehicle_day'], 'date': r['vehicle_day']}
                              for r in scored], field)
            agg[field] = {'total': a['total'], 'n_days': a['n_days'], 'n_recordings': a['n_recordings'], 'n_windows': a['n_windows']}
        agg['share_L0'] = float(np.mean([r['zero_extension'] for r in scored]))
    summary = {'split': header['split'], 'windows': len(wrows), 'scorable': len(scored), 'aggregate': agg,
               'T6_max_abs_mm': max([r['T6_max_abs_mm'] for r in scored], default=0.0)}
    json.dump(summary, open(os.path.join(out_dir, 'SUMMARY.json'), 'w', encoding='utf-8'), indent=1, sort_keys=True)
    return summary


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL131 tool 4: scoring (dev refused by default)')
    ap.add_argument('--ledger', required=True)
    ap.add_argument('--cache', required=True)
    ap.add_argument('--h5', required=True)
    ap.add_argument('--scorer-dir', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--dev-unlock-json', help='only for dev: {"purpose":"scoring","phrase":...,"registration_sha256":...,"registration_path":...}')
    a = ap.parse_args(argv)
    header = load_json(os.path.join(a.ledger, 'HEADER.json'))
    unlock = load_json(a.dev_unlock_json) if a.dev_unlock_json else None
    truth = H5Truth(header['split'], a.h5, a.cache, 'scoring', unlock)   # raises BlindRefused before opening the H5
    print(json.dumps(score_ledger(a.ledger, a.cache, truth, a.scorer_dir, a.out)))


if __name__ == '__main__':
    sys.exit(main())
