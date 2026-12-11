"""Tool 2: L_w count report (label-free).

From a cache (preferred), or straight from the scene files (--counts-only: history-only N_w, no H5 needed).
Per window and per vehicle-day: N_w, L_w, the share with L_w = 0, the action count sum K*L_w, the forward count
by the v0.70 section 11 formula sum(1 + K + K*L_w), and the count the engine really runs, sum(1 + n_occ + K*L_w)
(they differ only in windows whose S0 has fewer than K non-target objects).  Candidates invalid at the anchor frame
are counted separately (v0.70 section 2).
"""
import argparse
import csv
import json
import os
import sys

import numpy as np

from . import cache_build as CB
from . import native_rows as NR
from .common import K, PAST, append_jsonl, atomic_write_bytes, canonical_json, guard_path, read_jsonl


def rows_from_cache(cache_dir):
    _, idx = CB.cache_index(cache_dir)
    out = []
    for wid, row in sorted(idx.items()):
        meta, _ = CB.load_window(cache_dir, dict(row, npz_file=None))
        out.append({'window_id': wid, 'vehicle_day': meta['vehicle_day'], 'recording_id': meta['recording_id'],
                    'status': meta['status'], 'N_w': meta['N_w'], 'L_w': meta['L_w'],
                    'n_occ': meta.get('n_occ', ''), 'pool_cur_invalid': meta['pool_cur_invalid'],
                    'cand_cur_invalid': meta.get('cand_cur_invalid', ''),
                    'ego_speed_t0_mps': meta.get('ego_speed_t0_mps', '')})
    return out


def rows_from_scenes(window_list, manifest_path, scene_root=None, progress_path=None):
    manifest = CB.read_manifest(manifest_path)
    out = []
    done = {}
    if progress_path:   # one JSON row appended per finished window: readable mid-run, and a rerun resumes from it
        kept = read_jsonl(progress_path)
        done = {r['window_id']: r for r in kept}
        if os.path.exists(progress_path):   # drop a torn tail so new rows never append onto a fragment
            atomic_write_bytes(progress_path, b''.join((canonical_json(r) + '\n').encode('utf-8') for r in kept))
    for w in CB.read_window_list(window_list):
        if w['window_id'] in done:
            out.append(done[w['window_id']])
            continue
        e = manifest[(w['recording_id'], w['anchor_us'])]
        path = e['path'] if scene_root is None else os.path.join(scene_root, os.path.basename(e['path']))
        scene, _ = NR.unpickle_scene(NR.load_scene_bytes(path, e['sha256']))
        sdc = str(scene['metadata']['sdc_id'])
        hist = NR.history_only(scene, PAST)
        del scene
        n, ci = NR.count_pool(hist, sdc, PAST)
        out.append({'window_id': w['window_id'], 'vehicle_day': w['vehicle_day'], 'recording_id': w['recording_id'],
                    'status': 'counts_only', 'N_w': n, 'L_w': max(n - K, 0), 'n_occ': '', 'pool_cur_invalid': ci,
                    'cand_cur_invalid': '', 'ego_speed_t0_mps': ''})
        if progress_path:
            append_jsonl(progress_path, out[-1])
    return out


def summarize(rows):
    L = np.array([r['L_w'] for r in rows], dtype=np.int64)
    N = np.array([r['N_w'] for r in rows], dtype=np.int64)
    occ = [r['n_occ'] if r['n_occ'] != '' else min(r['N_w'], K) for r in rows]
    formula = int(np.sum(1 + K + K * L))
    engine = int(sum(1 + o + K * l for o, l in zip(occ, L)))
    q = [0, 0.1, 0.25, 0.5, 0.75, 0.9, 0.99, 1.0]
    days = {}
    for r in rows:
        days.setdefault(r['vehicle_day'], []).append(r)
    per_day = []
    for d, rs in sorted(days.items()):
        l = np.array([r['L_w'] for r in rs])
        per_day.append({'vehicle_day': d, 'windows': len(rs), 'recordings': len({r['recording_id'] for r in rs}),
                        'share_L0': float(np.mean(l == 0)), 'mean_L': float(l.mean()), 'max_L': int(l.max()),
                        'sum_actions_KL': int(K * l.sum()), 'sum_forwards_formula': int(np.sum(1 + K + K * l))})
    recs = {}
    for r in rows:
        recs.setdefault(r['recording_id'], 0)
        recs[r['recording_id']] += 1 + K + K * r['L_w']
    status = {}
    for r in rows:
        status[r['status']] = status.get(r['status'], 0) + 1
    return {'windows': len(rows), 'vehicle_days': len(days), 'recordings': len(recs), 'status_counts': status,
            'N_w_quantiles': dict(zip(map(str, q), np.quantile(N, q).tolist())) if len(N) else {},
            'L_w_quantiles': dict(zip(map(str, q), np.quantile(L, q).tolist())) if len(L) else {},
            'share_L0': float(np.mean(L == 0)) if len(L) else None,
            'sum_actions_KL': int(K * L.sum()), 'sum_forwards_formula_1_K_KL': formula, 'sum_forwards_engine_1_nocc_KL': engine,
            'pool_cur_invalid_total': int(sum(r['pool_cur_invalid'] for r in rows)),
            'mean_forwards_per_recording': float(np.mean(list(recs.values()))) if recs else None,
            'mean_forwards_per_vehicle_day': float(np.mean([d['sum_forwards_formula'] for d in per_day])) if per_day else None,
            'per_day': per_day}


def write(rows, out_dir):
    os.makedirs(guard_path(out_dir), exist_ok=True)
    with open(os.path.join(out_dir, 'LW_WINDOWS.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    s = summarize(rows)
    with open(os.path.join(out_dir, 'LW_BY_DAY.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(s['per_day'][0].keys()))
        w.writeheader()
        w.writerows(s['per_day'])
    json.dump({k: v for k, v in s.items() if k != 'per_day'}, open(os.path.join(out_dir, 'LW_SUMMARY.json'), 'w', encoding='utf-8'),
              indent=1, sort_keys=True)
    return s


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL131 tool 2: L_w counts')
    ap.add_argument('--out', required=True)
    ap.add_argument('--cache')
    ap.add_argument('--counts-only', action='store_true')
    ap.add_argument('--window-list')
    ap.add_argument('--scene-manifest')
    ap.add_argument('--scene-root')
    ap.add_argument('--progress', help='counts-only: append one JSON row per window here (resumable)')
    a = ap.parse_args(argv)
    rows = rows_from_cache(a.cache) if a.cache else rows_from_scenes(a.window_list, a.scene_manifest, a.scene_root, a.progress)
    s = write(rows, a.out)
    print(json.dumps({k: v for k, v in s.items() if k != 'per_day'}))


if __name__ == '__main__':
    sys.exit(main())
