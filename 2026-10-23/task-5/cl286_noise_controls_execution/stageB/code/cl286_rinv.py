"""CL286 gate R investigation (spec section 4: max trajectory difference above 1e-4 m must be explained before freeze).

Read-only diagnostic.  For the window holding each seed's R maximum (and the probability maximum, when different) it
re-runs the formal adapter on the same S0 input tensors in different batch layouts and records how far each S0 output
row is from the formal ledger S0 row.  Nothing is written except one JSON record; no truth is read.

Experiments per window (B = formal batch size, n = k*L N1 rows, b_R = size of the R batch that held the max row):
  E1  formal first batch rebuilt with ledger semantics (S0 + candidate actions), row 0 vs formal S0       -> expect 0
  E2  the R batch (b_R copies of S0) run twice: run-to-run identity, row-to-row identity, diff at the max row
  E3  S0 replicated to batch sizes 1, 2, 4, 8, 16, 32, 64, b_formal0, b_R, B: diff of each vs formal S0
  E4  formal first-batch shape b_formal0 with every row set to S0 (same shape as E1, different neighbours)
  Full pass (reviewer addition 1): every replaceable window's zero-amplitude N1 draws again, per window
  T1D = max over draws of the mean over the 30 scored frames of |Top-1(draw) - Top-1(formal S0)| in mm, its day-equal
  mean (ego_scorer.aggregate, window -> recording -> vehicle_day), distribution, and where the largest xy differences
  sit (mode, mode rank, frame).  Per-window label-free values go to R_INV_WINDOWS_<seed>.jsonl.
  Inputs: P already showed zero-amplitude rows byte-equal to cache S0 and ledger T1 showed formal S0 tensors equal to
  the cache; E0 re-checks both byte-equalities for these windows.
"""
import argparse
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cl286_gpu as G                        # noqa: E402
import cl286_forward as F                    # noqa: E402
from cl131 import cache_build as CB          # noqa: E402
from cl131 import ledger as L                # noqa: E402
from cl131 import semantics as S             # noqa: E402
from cl131.common import AGENT_FIELDS, A_S0  # noqa: E402


def diff_rows(t, ref_xy):
    return np.abs(t[..., :2].astype(np.float64) - ref_xy).reshape(t.shape[0], -1).max(axis=1)


def run(ad, s0rows, mp, mm):
    b = s0rows['obj_trajs'].shape[0]
    return ad.forward(s0rows['obj_trajs'], s0rows['obj_trajs_mask'], np.broadcast_to(mp, (b,) + mp.shape),
                      np.broadcast_to(mm, (b,) + mm.shape), np.zeros(b, dtype=np.int64))


def replicate(s0, b):
    return {f: np.ascontiguousarray(np.broadcast_to(s0[f], (b,) + s0[f].shape)) for f in AGENT_FIELDS}


def one_window(ad, seed, wid, q_max, B, crows):
    meta, arrays = CB.load_window(G.CACHE, crows[wid])
    k, Lw = F.window_counts(meta)
    n = k * Lw
    s0, cand = L.window_batches(meta, arrays)
    mp, mm = F.window_map(arrays)
    formal, _ = L.load_shard(G.LEDGER[seed], L._ledger_rows(G.LEDGER[seed])[wid])
    ref = formal['traj'][0]
    ref_xy = ref[..., :2].astype(np.float64)
    ref_p = formal['probs'][0].astype(np.float64)
    acts = L.actions_for(meta)
    b0 = min(B, len(acts))
    rec = {'window_id': wid, 'k': k, 'L': Lw, 'n_rows': n, 'n_actions': len(acts), 'b_formal0': b0,
           'max_abs_ref_xy_m': float(np.abs(ref_xy).max()),
           'float32_ulp_at_max_abs_ref_xy_m': float(np.spacing(np.float32(np.abs(ref_xy).max())))}

    # E0 inputs
    built = S.build_actions(s0, cand, acts[0:b0])
    rows_r = F.build_noise_rows(s0, [(q, F.noise_moves('N1', q, k, Lw, None)) for q in range(min(B, n))])
    rec['E0_formal_row0_inputs_equal_cache_s0'] = all(S.arrays_equal(built[f][0], s0[f]) for f in AGENT_FIELDS)
    rec['E0_r_rows_inputs_equal_cache_s0'] = all(S.arrays_equal(rows_r[f][j], s0[f]) for f in AGENT_FIELDS
                                                 for j in range(rows_r['obj_trajs'].shape[0]))

    # E1 formal first batch
    t, p = ad.forward(built['obj_trajs'], built['obj_trajs_mask'], np.broadcast_to(mp, (b0,) + mp.shape),
                      np.broadcast_to(mm, (b0,) + mm.shape), np.zeros(b0, dtype=np.int64))
    rec['E1_formal_batch_row0'] = {'max_abs_xy_m': float(diff_rows(t[:1], ref_xy)[0]),
                                   'max_abs_probs': float(np.abs(p[0].astype(np.float64) - ref_p).max()),
                                   'bitwise_equal_traj': bool(np.array_equal(t[0], ref)),
                                   'bitwise_equal_probs': bool(np.array_equal(p[0], formal['probs'][0]))}

    # E2 the R batch, twice
    if q_max is not None:
        start = (q_max // B) * B
        bR = min(B, n - start)
        rr = replicate(s0, bR)
        t1, p1 = run(ad, rr, mp, mm)
        t2, p2 = run(ad, rr, mp, mm)
        d1 = diff_rows(t1, ref_xy)
        rec['E2_r_batch'] = {'start': start, 'b_R': bR, 'q_max_in_batch': q_max - start,
                             'run_to_run_bitwise_equal': bool(np.array_equal(t1, t2) and np.array_equal(p1, p2)),
                             'rows_within_batch_bitwise_equal': bool(all(np.array_equal(t1[j], t1[0]) for j in range(bR))),
                             'distinct_row_outputs_in_batch': int(len({t1[j].tobytes() for j in range(bR)})),
                             'diff_at_q_max_m': float(d1[q_max - start]), 'max_diff_in_batch_m': float(d1.max()),
                             'min_diff_in_batch_m': float(d1.min()),
                             'max_abs_probs': float(np.abs(p1.astype(np.float64) - ref_p).max()),
                             'top1_equal_formal': bool(np.all(np.argmax(p1, axis=-1) == formal['top1'][0]))}
    else:
        bR = None

    # E3 batch-size sweep, S0 replicated
    sizes = sorted(set([1, 2, 4, 8, 16, 32, 64, b0, B] + ([bR] if bR else [])))
    sweep = []
    for b in sizes:
        t, p = run(ad, replicate(s0, b), mp, mm)
        d = diff_rows(t, ref_xy)
        sweep.append({'b': b, 'max_abs_xy_m_row0': float(d[0]), 'max_abs_xy_m_all_rows': float(d.max()),
                      'rows_identical': bool(all(np.array_equal(t[j], t[0]) for j in range(b))),
                      'bitwise_equal_formal_row0': bool(np.array_equal(t[0], ref)),
                      'max_abs_probs': float(np.abs(p.astype(np.float64) - ref_p).max()),
                      'top1_equal_formal': bool(np.all(np.argmax(p, axis=-1) == formal['top1'][0]))})
    rec['E3_size_sweep_s0_replicated'] = sweep

    # E4 formal first-batch shape, all rows S0
    t, p = run(ad, replicate(s0, b0), mp, mm)
    rec['E4_formal_shape_all_s0'] = {'b': b0, 'max_abs_xy_m_row0': float(diff_rows(t[:1], ref_xy)[0]),
                                     'bitwise_equal_formal_row0': bool(np.array_equal(t[0], ref))}
    return rec


SCORER = G.P + '/cl151_scoring/cl100_f3_scorer'      # same scorer directory as cl286_gates (ego_scorer.aggregate only)
T1D_EDGES_MM = (0.0, 1e-4, 1e-3, 1e-2, 1e-1, 1.0)
XY_EDGES_M = (0.0, 1e-6, 1e-5, 1e-4, 1e-3)
QS = (0.5, 0.9, 0.99, 0.999)


def bin_of(x, edges):
    if x == 0.0:
        return '==0'
    for lo, hi in zip(edges[:-1], edges[1:]):
        if lo < x <= hi:
            return '(%g,%g]' % (lo, hi)
    return '>%g' % edges[-1]


def dist_summary(v, edges):
    v = np.asarray(v, dtype=np.float64)
    hist = {}
    for x in v:
        b = bin_of(float(x), edges)
        hist[b] = hist.get(b, 0) + 1
    return {'n': int(len(v)), 'mean': float(v.mean()), 'max': float(v.max()), 'min': float(v.min()),
            'quantiles_linear': {str(q): float(np.quantile(v, q)) for q in QS}, 'hist': hist}


def full_pass(ad, seed, B, crows, widx, ES, out_jsonl):
    """Zero-amplitude N1 forwards of every replaceable window (the gate R pass, repeated in memory).

    Per window: T1D = max over draws of mean over the 30 scored frames of |Top-1(draw) - Top-1(formal S0)| (mm);
    max |xy diff| over draws/modes/60 frames and where it sits; per-frame and per-mode-rank maxima; distinct outputs."""
    lrows = L._ledger_rows(G.LEDGER[seed])
    wids = sorted(widx, key=lambda s: s.encode('utf-8'))
    rows, t0 = [], time.time()
    frame_max_sum = np.zeros(60)
    frame_max_max = np.zeros(60)
    rank_max_sum = np.zeros(6)
    rank_max_max = np.zeros(6)
    t1frame_sum = np.zeros(30)
    loc_mode, loc_rank, loc_frame10 = {}, {}, {}
    loc_scored = {'frames_0_29': 0, 'frames_30_59': 0}
    top1_changed = 0
    fo = open(out_jsonl + '.tmp', 'w', encoding='utf-8')
    for n, wid in enumerate(wids, 1):
        meta, arrays = CB.load_window(G.CACHE, crows[wid])
        k, Lw = F.window_counts(meta)
        if k * Lw == 0:
            continue
        formal, _ = L.load_shard(G.LEDGER[seed], lrows[wid])
        ref = formal['traj'][0]
        ref_p = formal['probs'][0]
        ref_xy = ref[..., :2].astype(np.float64)
        m0 = int(formal['top1'][0])
        ref_t1 = ref_xy[m0, :30, :]
        rank_of_mode = np.empty(6, dtype=np.int64)
        rank_of_mode[np.argsort(-ref_p.astype(np.float64), kind='stable')] = np.arange(6)
        st = {'t1d': -1.0, 't1d_q': None, 'xy': -1.0, 'xy_loc': None, 'fmax': np.zeros(60), 'mmax': np.zeros(6),
              't1f': np.zeros(30), 'hashes': set(), 'bitwise_equal_rows': 0, 'top1_changed': 0, 'batches': 0}

        def obs(start, t, p, st=st):
            b = t.shape[0]
            st['batches'] += 1
            dd = np.abs(t[..., :2].astype(np.float64) - ref_xy).max(axis=-1)          # (b, 6, 60)
            st['fmax'] = np.maximum(st['fmax'], dd.max(axis=(0, 1)))
            st['mmax'] = np.maximum(st['mmax'], dd.max(axis=(0, 2)))
            j, m, f = np.unravel_index(int(np.argmax(dd)), dd.shape)
            if dd[j, m, f] > st['xy']:
                st['xy'], st['xy_loc'] = float(dd[j, m, f]), (int(start + j), int(m), int(f))
            tp = np.argmax(p, axis=-1)
            st['top1_changed'] += int(np.count_nonzero(tp != m0))
            tt = t[np.arange(b), tp, :30, :2].astype(np.float64)
            pf = np.linalg.norm(tt - ref_t1, axis=-1) * 1000.0                            # (b, 30) mm
            st['t1f'] = np.maximum(st['t1f'], pf.max(axis=0))
            v = pf.mean(axis=1)
            jj = int(np.argmax(v))
            if v[jj] > st['t1d']:
                st['t1d'], st['t1d_q'] = float(v[jj]), int(start + jj)
            for r in range(b):
                st['hashes'].add(t[r].tobytes() + p[r].tobytes())
                if np.array_equal(t[r], ref) and np.array_equal(p[r], ref_p):
                    st['bitwise_equal_rows'] += 1

        F.forward_noise_window(ad, meta, arrays, widx[wid], 'N1', None, 0.0, B, observe_out=obs)
        q, m, f = st['xy_loc']
        rec = {'window_id': wid, 'vehicle_day': meta['vehicle_day'], 'recording_id': meta['recording_id'],
               'k': k, 'L': Lw, 'n_rows': k * Lw, 'batches': st['batches'], 'T1D_mm': st['t1d'], 'T1D_q': st['t1d_q'],
               'max_xy_m': st['xy'], 'max_xy_q': q, 'max_xy_mode': m, 'max_xy_mode_rank': int(rank_of_mode[m]),
               'max_xy_frame': f, 'formal_top1_mode': m0, 'top1_changed_rows': st['top1_changed'],
               'distinct_outputs': len(st['hashes']), 'bitwise_equal_formal_rows': st['bitwise_equal_rows'],
               'max_abs_ref_xy_m': float(np.abs(ref_xy).max())}
        rows.append(rec)
        fo.write(json.dumps(rec, sort_keys=True) + '\n')
        frame_max_sum += st['fmax']
        frame_max_max = np.maximum(frame_max_max, st['fmax'])
        mr = np.zeros(6)
        mr[rank_of_mode] = st['mmax']                      # index by rank of the mode under the formal S0 probs
        rank_max_sum += mr
        rank_max_max = np.maximum(rank_max_max, mr)
        t1frame_sum += st['t1f']
        top1_changed += st['top1_changed']
        loc_mode[str(m)] = loc_mode.get(str(m), 0) + 1
        loc_rank[str(rec['max_xy_mode_rank'])] = loc_rank.get(str(rec['max_xy_mode_rank']), 0) + 1
        loc_frame10['%02d-%02d' % (f // 10 * 10, f // 10 * 10 + 9)] = loc_frame10.get('%02d-%02d' % (f // 10 * 10, f // 10 * 10 + 9), 0) + 1
        loc_scored['frames_0_29' if f < 30 else 'frames_30_59'] += 1
        if n % 200 == 0:
            G.log('Rinv full %s %d/%d windows, max T1D %.3e mm, %.0f s' % (seed, n, len(wids),
                                                                         max(r['T1D_mm'] for r in rows), time.time() - t0))
    fo.close()
    os.replace(out_jsonl + '.tmp', out_jsonl)
    nw = len(rows)
    t1 = np.array([r['T1D_mm'] for r in rows])
    agg = ES.aggregate([{**r, 'identity': r['window_id'], 'vehicle_id': r['vehicle_day'], 'date': r['vehicle_day']}
                        for r in rows], 'T1D_mm')
    imax = int(np.argmax(t1))
    nb = np.array([r['batches'] for r in rows])
    nd = np.array([r['distinct_outputs'] for r in rows])
    return {
        'windows': nw, 'rows': int(sum(r['n_rows'] for r in rows)), 'seconds': round(time.time() - t0, 1),
        'scope': 'all replaceable windows (L_w >= 1); no truth mask, so the 30-frame validity gate of scoring is not applied',
        'T1D_mm': {'day_equal_mean': agg['total'], 'n_days': agg['n_days'], 'n_recordings': agg['n_recordings'],
                   'n_windows': agg['n_windows'], 'window_mean': float(t1.mean()), 'max': float(t1[imax]),
                   'argmax_window': rows[imax]['window_id'], 'argmax_q': rows[imax]['T1D_q'],
                   'windows_gt_0.01_mm': int(np.count_nonzero(t1 > 0.01)),
                   'windows_gt_0.1_mm': int(np.count_nonzero(t1 > 0.1)),
                   'windows_eq_0': int(np.count_nonzero(t1 == 0.0)), 'distribution': dist_summary(t1, T1D_EDGES_MM),
                   'per_frame_mean_over_windows_of_window_max_mm': (t1frame_sum / nw).tolist()},
        'max_xy_m': {'distribution': dist_summary([r['max_xy_m'] for r in rows], XY_EDGES_M),
                     'argmax_mode_index_hist': loc_mode, 'argmax_mode_rank_hist_formal_probs': loc_rank,
                     'argmax_frame_hist_10': loc_frame10, 'argmax_scored_vs_unscored': loc_scored,
                     'per_frame_mean_over_windows_m': (frame_max_sum / nw).tolist(),
                     'per_frame_max_over_windows_m': frame_max_max.tolist(),
                     'per_mode_rank_mean_over_windows_m': (rank_max_sum / nw).tolist(),
                     'per_mode_rank_max_over_windows_m': rank_max_max.tolist()},
        'top1_changed_rows': top1_changed,
        'distinct_outputs': {'windows_all_rows_identical': int(np.count_nonzero(nd == 1)),
                             'windows_distinct_le_batches': int(np.count_nonzero(nd <= nb)),
                             'max_distinct': int(nd.max()), 'windows_any_row_bitwise_equal_formal':
                                 int(sum(1 for r in rows if r['bitwise_equal_formal_rows'] > 0)),
                             'rows_bitwise_equal_formal': int(sum(r['bitwise_equal_formal_rows'] for r in rows))},
        'per_window_file': out_jsonl, 'per_window_file_sha256': G.sha256_file(out_jsonl)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--gates', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    _, crows, widx = F.window_order(G.CACHE)
    from cl131 import scoring as SC
    ES = SC.load_ego_scorer(SCORER)
    res = {'what': 'CL286 gate R investigation', 'started': G.now(), 'truth_read': False, 'written': [a.out],
           'bindings': G.code_bindings(), 'scorer_dir': SCORER,
           'rinv_sha256': G.sha256_file(os.path.abspath(__file__)), 'seeds': {}}
    for seed in G.SEEDS:
        gr = json.load(open(os.path.join(a.gates, 'GATE_R_%s.json' % seed)))
        ad, hdr, env = G.load_adapter(seed)
        B = int(hdr['batch_size'])
        targets = [(gr['argmax_traj']['window_id'], gr['argmax_traj']['q'], 'argmax_traj')]
        if gr['argmax_probs']['window_id'] != targets[0][0]:
            targets.append((gr['argmax_probs']['window_id'], gr['argmax_probs']['q'], 'argmax_probs'))
        t0 = time.time()
        recs = []
        for wid, q, why in targets:
            r = one_window(ad, seed, wid, q, B, crows)
            r['why'] = why
            recs.append(r)
            G.log('Rinv %s %s %s done' % (seed, why, wid))
        full = full_pass(ad, seed, B, crows, widx, ES, os.path.join(a.gates, 'R_INV_WINDOWS_%s.jsonl' % seed))
        G.log('Rinv full %s: %s' % (seed, json.dumps(full['T1D_mm'])[:400]))
        res['seeds'][seed] = {'full_pass': full,'gate_r_max_traj_m': gr['max_abs_traj_xy_60f_m'], 'gate_r_max_probs': gr['max_abs_probs'],
                              'gate_r_top1_diff': gr['top1_diff'], 'batch_size': B, 'env': env,
                              'adapter_identity': ad.identity, 'windows': recs, 'seconds': round(time.time() - t0, 1),
                              'gpu_mem': G.gpu_mem()}
        del ad
        import torch
        torch.cuda.empty_cache()
    res['finished'] = G.now()
    G.wjson(a.out, res)
    return 0


if __name__ == '__main__':
    sys.exit(main())
