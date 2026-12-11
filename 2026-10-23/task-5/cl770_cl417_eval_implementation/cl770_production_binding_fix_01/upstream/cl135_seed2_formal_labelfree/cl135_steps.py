"""CL135 helper steps built only from CL131 tool functions (no change to action semantics, whitelist or blind gates).

  check  : T1 (S0 path) / T2 (write-back) / T4 (identity) on every action of the listed windows, no forward.
  speed  : 7b-T timing by component (read, build+checks, forward incl. H2D/D2H with CUDA sync, serialise+write)
           per batch size, per L stratum; nothing about model output values is looked at or summarised.
  cmp403 : MAP_TIE_ORDER_403 records - S0 forward of the same record from the new and the old dev H5
           (whitelisted input fields only), compared with the permutation tolerance.
"""
import argparse
import csv
import io
import json
import os
import sys
import time

import numpy as np

from cl131 import cache_build as CB
from cl131 import ledger as L
from cl131 import semantics as S
from cl131.common import AGENT_FIELDS, guard_path
from cl131.invariants import compare

PERM_TOL_M = 1e-3
INPUT_FIELDS = AGENT_FIELDS + ('map_polylines', 'map_polylines_mask', 'track_index_to_predict', 'center_objects_id', 'scenario_id')


def _windows(path):
    return [l.strip() for l in open(path, encoding='utf-8') if l.strip()]


def check(cache, windows):
    _, rows = CB.cache_index(cache)
    out = {'windows': 0, 'actions': 0, 'T2_writebacks': 0, 'T1_t1_fields_all_true': True}
    for w in windows:
        meta, arr = CB.load_window(cache, rows[w])
        out['T1_t1_fields_all_true'] &= bool(meta['status'] == 'cached' and all(meta['t1'].values()))
        s0, cand = L.window_batches(meta, arr)
        acts = L.actions_for(meta)
        for start in range(0, len(acts), 512):
            chunk = acts[start:start + 512]
            built = S.build_actions(s0, cand, chunk)
            L.check_window(meta, s0, cand, chunk, built)   # raises InvariantFailed on any T1/T2/T4 violation
        out['windows'] += 1
        out['actions'] += len(acts)
        out['T2_writebacks'] += sum(1 for a in acts if a[0] == 1)
    return out


def speed(adapter, cache, list_csv, batch_sizes, tmpdir):
    import torch
    _, rows = CB.cache_index(cache)
    sel = list(csv.DictReader(open(list_csv, encoding='utf-8')))
    os.makedirs(guard_path(tmpdir), exist_ok=True)
    res = []
    for bs in batch_sizes:
        torch.cuda.reset_peak_memory_stats()
        per = []
        try:
            for k, s in enumerate(sel):
                w = s['window_id']
                t0 = time.perf_counter()
                meta, arr = CB.load_window(cache, rows[w])
                t1 = time.perf_counter()
                s0, cand = L.window_batches(meta, arr)
                acts = L.actions_for(meta)
                mp, mm = arr['w_map_polylines'], arr['w_map_polylines_mask']
                tb = tf = 0.0
                trajs, probs = [], []
                for start in range(0, len(acts), bs):
                    a = time.perf_counter()
                    chunk = acts[start:start + bs]
                    built = S.build_actions(s0, cand, chunk)
                    L.check_window(meta, s0, cand, chunk, built)
                    b = time.perf_counter()
                    n = len(chunk)
                    t, p = adapter.forward(built['obj_trajs'], built['obj_trajs_mask'], np.broadcast_to(mp, (n,) + mp.shape),
                                           np.broadcast_to(mm, (n,) + mm.shape), np.zeros(n, np.int64))
                    torch.cuda.synchronize()
                    c = time.perf_counter()
                    tb += b - a
                    tf += c - b
                    trajs.append(t)
                    probs.append(p)
                d = time.perf_counter()
                buf = io.BytesIO()
                np.savez(buf, traj=np.concatenate(trajs), probs=np.concatenate(probs))
                fp = os.path.join(tmpdir, 'speed_%d.npz' % k)
                with open(fp, 'wb') as fh:
                    fh.write(buf.getvalue())
                    fh.flush()
                    os.fsync(fh.fileno())
                os.remove(fp)
                e = time.perf_counter()
                per.append({'window_id': w, 'stratum': int(s['stratum']), 'L': int(s['L']), 'forwards': len(acts),
                            'read_s': t1 - t0, 'build_check_s': tb, 'forward_s': tf, 'write_s': e - d, 'total_s': e - t0})
            res.append({'batch_size': bs, 'oom': False, 'peak_mem_allocated': int(torch.cuda.max_memory_allocated()),
                        'peak_mem_reserved': int(torch.cuda.max_memory_reserved()), 'windows': per})
        except torch.cuda.OutOfMemoryError as exc:
            res.append({'batch_size': bs, 'oom': True, 'error': str(exc)[:300], 'windows_done': len(per)})
            break
    return res


def cmp403(adapter, rows, new, old):
    """rows: MAP_TIE_ORDER_403 rows; new/old: sources with .read(group, fields) limited to the whitelist."""
    out = []
    if True:
        for r in rows:
            a = new.read(r['new_group_name'], INPUT_FIELDS)
            b = old.read(r['old_group_name'], INPUT_FIELDS)
            ident = (str(a['scenario_id']), str(a['center_objects_id']))
            if ident != (str(b['scenario_id']), str(b['center_objects_id'])) or ident != (r['scenario_id'], r['center_objects_id']):
                raise RuntimeError('identity mismatch for %s' % (ident,))
            outs = []
            for rec in (a, b):
                t, p = adapter.forward(np.asarray(rec['obj_trajs'])[None], np.asarray(rec['obj_trajs_mask'])[None],
                                       np.asarray(rec['map_polylines'])[None], np.asarray(rec['map_polylines_mask'])[None],
                                       np.array([int(rec['track_index_to_predict'])], np.int64))
                outs.append((t, p))
            c = compare(outs[0][0], outs[0][1], outs[1][0], outs[1][1])
            same_inputs = {f: S.arrays_equal(a[f], b[f]) for f in ('obj_trajs', 'obj_trajs_mask', 'map_polylines', 'map_polylines_mask')}
            out.append({'scenario_id': ident[0], 'center_objects_id': ident[1], 'is_ego': r['is_ego'], 'in_783_scenes': r['in_783_scenes'],
                        'max_xy_m': c['max_xy_m'], 'max_prob': c['max_prob'], 'top1_same': c['top1_same'], 'bitwise': c['bitwise'],
                        'within_perm_tol': bool(c['max_xy_m'] <= PERM_TOL_M and c['top1_same']), 'inputs_equal': same_inputs})
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('step', choices=('check', 'speed', 'cmp403'))
    ap.add_argument('--cache')
    ap.add_argument('--windows')
    ap.add_argument('--list-csv')
    ap.add_argument('--batch-sizes', default='64,128,256,512')
    ap.add_argument('--tmpdir')
    ap.add_argument('--csv403')
    ap.add_argument('--new-h5')
    ap.add_argument('--old-h5')
    ap.add_argument('--out', required=True)
    ap.add_argument('--unitraj-root')
    ap.add_argument('--bound-json')
    ap.add_argument('--checkpoint')
    ap.add_argument('--checkpoint-sha256')
    ap.add_argument('--device', default='cuda:0')
    a = ap.parse_args(argv)
    if a.step == 'check':
        rep = check(a.cache, _windows(a.windows))
    else:
        from cl131.model_adapter import load_checkpoint_model
        adapter = load_checkpoint_model(a.unitraj_root, json.load(open(a.bound_json, encoding='utf-8')), a.checkpoint,
                                        a.checkpoint_sha256, a.device, 'highest')
        if a.step == 'speed':
            rep = {'model': adapter.identity, 'results': speed(adapter, a.cache, a.list_csv, [int(x) for x in a.batch_sizes.split(',')], a.tmpdir)}
        else:
            rows = list(csv.DictReader(open(a.csv403, encoding='utf-8')))
            new, old = CB.H5InputSource(a.new_h5), CB.H5InputSource(a.old_h5)
            try:
                rep = {'model': adapter.identity, 'records': cmp403(adapter, rows, new, old)}
            finally:
                new.close()
                old.close()
    json.dump(rep, open(a.out, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('wrote', a.out)


if __name__ == '__main__':
    sys.exit(main())
