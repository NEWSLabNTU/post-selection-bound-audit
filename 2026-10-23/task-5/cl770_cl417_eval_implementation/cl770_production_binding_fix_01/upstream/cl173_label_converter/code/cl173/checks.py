"""CL173 test 2: policy-free checks of one real system slice against its sources, along a code path independent of
the converter (csv.reader on column positions; candidate index from the ledger shard's i_index, not from the cache;
feature row looked up in a dict built from index_oi.npy, not from row offsets; Top-1 argmax recomputed here).

Prints and writes only counts, mismatch counts and maximal absolute differences - no label value, no policy
quantity.  Usage:
python -B -m cl173.checks --system 20261007 --slice S --slice-repeat S2 --actions A --windows W --store ST
       --ledger LG --cache C --features F --cl131 DIR_WITH_cl131 --out checks.json
"""
import argparse
import csv
import filecmp
import hashlib
import json
import os
import sys

import numpy as np

from .assemble import validate_slice
from .common import A_DEL, A_REP, A_S0, ARRAYS, K, ConvertError, sha256_file
from .convert import read_csv_dicts, read_jsonl

H_TOL_MM = 1e-9
EXPECT_ACTIONS, EXPECT_WINDOWS = 1688922, 2915


def fingerprint(traj, probs):
    """Same as cl169_store.fingerprint (cfdd44d3...): blake2b-64 of the float64 (traj[..., :2], probs) bytes."""
    h = hashlib.blake2b(digest_size=8)
    h.update(np.ascontiguousarray(np.asarray(traj, dtype=np.float64)).tobytes())
    h.update(np.ascontiguousarray(np.asarray(probs, dtype=np.float64)).tobytes())
    return int.from_bytes(h.digest(), 'little')


def read_store(path):
    """Own reader of the CL169 npz (not convert.load_store)."""
    z = np.load(path, allow_pickle=False)
    hdr = json.loads(bytes(z['header_json']).decode('utf-8'))
    wids = json.loads(bytes(z['window_ids_json']).decode('utf-8'))
    return hdr, wids, {k: np.asarray(z[k]) for k in ('offsets', 'top1_ade', 'min_ade', 'pw_ade', 'top1_mode', 'fp')}


def run(a):
    sys.path.insert(0, a.cl131)
    from cl131 import ledger as LG
    out = {'system': a.system}
    h, hsha, sl = validate_slice(a.slice, a.features, kind='real', system=a.system)
    out['slice_validate'] = 'pass'
    out['slice_header_sha256'] = hsha
    out['slice_arrays_sha256'] = {n: h['arrays'][n]['sha256'] for n in ARRAYS}
    # double conversion
    same = []
    for name in sorted(os.listdir(a.slice)):
        same.append((name, filecmp.cmp(os.path.join(a.slice, name), os.path.join(a.slice_repeat, name), shallow=False)))
    out['repeat_files_compared'] = len(same)
    out['repeat_files_identical'] = sum(1 for _, s in same if s)
    out['repeat_dir_listing_equal'] = sorted(os.listdir(a.slice)) == sorted(os.listdir(a.slice_repeat))
    # features
    ev = read_csv_dicts(os.path.join(a.features, 'eval_windows.csv'))
    wi = read_csv_dicts(os.path.join(a.features, 'windows_index.csv'))
    idx = np.load(os.path.join(a.features, 'index_oi.npy'))
    rowmap = {(int(w_), int(o_), int(i_)): r for r, (w_, o_, i_) in enumerate(idx[:, :3].tolist())}
    ev_ids = [r['window_id'] for r in ev]
    # ledger
    lrows = LG._ledger_rows(a.ledger)
    lids = sorted(lrows)
    out['ledger_windows'] = len(lids)
    out['ledger_actions'] = int(sum(int(lrows[w]['n_actions']) for w in lids))
    out['ledger_order_equals_eval_order'] = lids == ev_ids
    # cache (features' candidate order) for replaceable windows
    crow = {r['window_id']: r for r in read_jsonl(os.path.join(a.cache, 'WINDOWS.jsonl'))}
    # windows.csv
    with open(a.windows, newline='', encoding='utf-8') as f:
        rd = csv.reader(f)
        wh = next(rd)
        wc = {c: j for j, c in enumerate(wh)}
        wrow = {r[wc['window_id']]: r for r in rd}
    out['windows_rows'] = len(wrow)
    shdr, swids, st = read_store(a.store)
    out['store_format'] = shdr.get('format')
    out['store_ledger_header_matches_ledger'] = shdr.get('ledger_header_sha256') == sha256_file(os.path.join(a.ledger, 'HEADER.json'))
    out['store_header_counts_match'] = (shdr.get('n_actions') == int(st['offsets'][-1]) and shdr.get('n_windows') == len(swids))
    out['store_windows'] = len(swids)
    out['store_actions'] = int(st['offsets'][-1])
    out['store_order_equals_eval_order'] = swids == ev_ids
    D, G, J, S = sl['D'], sl['Gdel'], sl['JS0'], sl['switch']
    hitD = np.zeros(D.shape[1], dtype=np.int64)
    hitG = np.zeros(G.shape[1], dtype=np.int64)
    c = dict.fromkeys(['actions_rows', 'id_mismatch', 'count_mismatch_ledger', 'cand_ids_cache_vs_ledger_mismatch',
                       'slot_ids_cache_vs_ledger_mismatch', 'store_top1_mismatch', 'store_min_mismatch',
                       'store_mode_mismatch', 'store_count_mismatch', 'store_fp_vs_ledger_mismatch', 'Hdel_nonrepl_fail', 'D_top1_mismatch', 'D_pw_mismatch',
                       'D_min6_mismatch', 'G_top1_mismatch', 'G_pw_mismatch', 'G_min6_mismatch', 'JS0_top1_mismatch',
                       'JS0_pw_mismatch', 'JS0_min6_mismatch', 'switch_mismatch', 'best_swap_mismatch',
                       'Dmm_vs_J_subtraction_mismatch', 'H_fail', 'Hdel_fail', 'H_nonrepl_nonzero',
                       'unknown_feature_row', 'window_order_mismatch', 'nonrepl_windows', 'nonrepl_deletions'], 0)
    hmax = gmax = 0.0
    with open(a.actions, newline='', encoding='utf-8') as f:
        rd = csv.reader(f)
        ah = next(rd)
        ac = {col: j for j, col in enumerate(ah)}
        blocks = []
        cur = None
        e = -1

        def finish(wid, rows, e):
            nonlocal hmax, gmax
            if e >= len(ev_ids) or wid != ev_ids[e]:
                c['window_order_mismatch'] += 1
                return
            arrays, side = LG.load_shard(a.ledger, lrows[wid])
            at, os_, ii = arrays['a_type'], arrays['o_slot'], arrays['i_index']
            if len(rows) != len(at) or len(rows) != int(lrows[wid]['n_actions']):
                c['count_mismatch_ledger'] += 1
                return
            for j, r in enumerate(rows):
                o, i = int(os_[j]), int(ii[j])
                want = (str(int(at[j])), str(o), str(side['slot_ids'][o]) if o >= 0 else '',
                        str(side['cand_ids'][i]) if i >= 0 else '')
                got = (r[ac['a_type']], r[ac['o_slot']], r[ac['o_id']], r[ac['i_id']])
                c['id_mismatch'] += int(want != got)
            s0_, s1_ = int(st['offsets'][e]), int(st['offsets'][e + 1])
            if s1_ - s0_ != len(rows):
                c['store_count_mismatch'] += 1
                return
            t1 = np.array([float(r[ac['J_top1_mm']]) for r in rows])
            mn = np.array([float(r[ac['minADE_mm']]) for r in rows])
            md = np.array([int(r[ac['top1_mode']]) for r in rows])
            traj, probs = np.asarray(arrays['traj'])[..., :2], np.asarray(arrays['probs'])
            fps = np.array([fingerprint(traj[j], probs[j]) for j in range(len(rows))], dtype=np.uint64)
            c['store_fp_vs_ledger_mismatch'] += int(np.sum(fps != st['fp'][s0_:s1_]))
            c['store_top1_mismatch'] += int(np.sum(t1 != st['top1_ade'][s0_:s1_]))
            c['store_min_mismatch'] += int(np.sum(mn != st['min_ade'][s0_:s1_]))
            c['store_mode_mismatch'] += int(np.sum(md != st['top1_mode'][s0_:s1_]))
            pw = st['pw_ade'][s0_:s1_]
            s0 = int(np.flatnonzero(at == A_S0)[0])
            w = wrow[wid]
            J0, M0, P0 = float(w[wc['J_S0_mm']]), float(w[wc['minADE_S0_mm']]), float(pw[s0])
            c['JS0_top1_mismatch'] += int(J[0, e] != J0 or J0 != t1[s0])
            c['JS0_pw_mismatch'] += int(J[1, e] != P0)
            c['JS0_min6_mismatch'] += int(J[2, e] != M0 or M0 != mn[s0])
            dmm = np.array([float(r[ac['D_mm']]) for r in rows])
            c['Dmm_vs_J_subtraction_mismatch'] += int(np.sum(dmm != (J0 - t1)))
            widx = int(ev[e]['widx'])
            rep = np.flatnonzero(at == A_REP)
            # switch: first maximal Top-1 gain among replacements in ledger order
            if len(rep) and dmm[rep].max() > 0.0:
                b = int(rep[int(np.argmax(dmm[rep]))])
                sw = 1 if rows[b][ac['mode_switch']] == 'True' else 0
                c['best_swap_mismatch'] += int(b != int(w[wc['best_swap']]))
            else:
                sw = -1
            c['switch_mismatch'] += int(int(S[e]) != sw)
            if widx < 0:
                c['nonrepl_windows'] += 1
                c['nonrepl_deletions'] += int(np.sum(at == A_DEL))
                c['H_nonrepl_nonzero'] += int(float(w[wc['H_w_mm']]) != 0.0)
                dl = [float(rows[j][ac['D_mm']]) for j in np.flatnonzero(at == A_DEL)]
                c['Hdel_nonrepl_fail'] += int(abs((max(dl) if dl else 0.0) - float(w[wc['max_G_del_mm']])) > H_TOL_MM)
                return
            meta = json.load(open(os.path.join(a.cache, crow[wid]['meta_file']), encoding='utf-8'))
            c['cand_ids_cache_vs_ledger_mismatch'] += int([str(x) for x in meta['cand_ids']] != [str(x) for x in side['cand_ids']])
            c['slot_ids_cache_vs_ledger_mismatch'] += int([str(x) for x in meta['slot_ids'][:K + 1]] !=
                                                          [str(x) for x in side['slot_ids'][:K + 1]])
            rows_w = []
            for j in rep:
                rr = rowmap.get((widx, int(os_[j]), int(ii[j])))
                if rr is None:
                    c['unknown_feature_row'] += 1
                    continue
                hitD[rr] += 1
                rows_w.append(rr)
                c['D_top1_mismatch'] += int(D[0, rr] != dmm[j])
                c['D_pw_mismatch'] += int(D[1, rr] != P0 - pw[j])
                c['D_min6_mismatch'] += int(D[2, rr] != M0 - mn[j])
            for j in np.flatnonzero(at == A_DEL):
                g = widx * K + int(os_[j]) - 1
                hitG[g] += 1
                c['G_top1_mismatch'] += int(G[0, g] != float(rows[j][ac['G_del_mm']]))
                c['G_pw_mismatch'] += int(G[1, g] != P0 - pw[j])
                c['G_min6_mismatch'] += int(G[2, g] != M0 - mn[j])
            Hs = max(0.0, float(D[0, rows_w].max())) if rows_w else 0.0
            dh = abs(Hs - float(w[wc['H_w_mm']]))
            hmax = max(hmax, dh)
            c['H_fail'] += int(dh > H_TOL_MM)
            gs = float(G[0, widx * K:(widx + 1) * K].max())
            dg = abs(gs - float(w[wc['max_G_del_mm']]))
            gmax = max(gmax, dg)
            c['Hdel_fail'] += int(dg > H_TOL_MM)

        rows = []
        for r in rd:
            c['actions_rows'] += 1
            wid = r[ac['window_id']]
            if wid != cur:
                if cur is not None:
                    finish(cur, rows, e)
                cur, rows, e = wid, [], e + 1
            rows.append(r)
        if cur is not None:
            finish(cur, rows, e)
        out['action_window_blocks'] = e + 1
    out.update(c)
    out['D_rows_hit_exactly_once'] = int(np.sum(hitD == 1))
    out['D_rows'] = int(D.shape[1])
    out['Gdel_rows_hit_exactly_once'] = int(np.sum(hitG == 1))
    out['Gdel_rows'] = int(G.shape[1])
    out['H_max_abs_diff_mm'] = hmax
    out['Hdel_max_abs_diff_mm'] = gmax
    out['H_tolerance_mm'] = H_TOL_MM
    out['sources_sha256'] = {k: sha256_file(p) for k, p in (('actions_csv', a.actions), ('windows_csv', a.windows),
                                                             ('store', a.store))}
    out['sources_match_slice_header'] = all(out['sources_sha256'][k] == h['sources'][k]['sha256'] for k in out['sources_sha256'])
    counts_ok = (out['actions_rows'] == EXPECT_ACTIONS == out['ledger_actions'] == out['store_actions']
                 and out['windows_rows'] == EXPECT_WINDOWS == out['ledger_windows'] == out['store_windows']
                 == out['action_window_blocks'])
    out['counts_as_expected'] = bool(counts_ok)
    zero = [k for k in c if (k.endswith('_mismatch') or k.endswith('_fail') or k in ('H_nonrepl_nonzero', 'unknown_feature_row'))
            and c[k] != 0]
    out['nonzero_counters'] = zero
    flags = ('slice_validate', 'repeat_dir_listing_equal', 'ledger_order_equals_eval_order', 'store_order_equals_eval_order',
             'store_ledger_header_matches_ledger', 'store_header_counts_match', 'sources_match_slice_header')
    out['all_pass'] = bool(counts_ok and not zero and all(out[f] in (True, 'pass') for f in flags)
                           and out['repeat_files_identical'] == out['repeat_files_compared']
                           and out['D_rows_hit_exactly_once'] == out['D_rows']
                           and out['Gdel_rows_hit_exactly_once'] == out['Gdel_rows'])
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL173 test 2 (policy-free checks of a real slice)')
    ap.add_argument('--system', type=int, required=True)
    for k in ('slice', 'slice-repeat', 'actions', 'windows', 'store', 'ledger', 'cache', 'features', 'cl131', 'out'):
        ap.add_argument('--' + k, required=True)
    a = ap.parse_args(argv)
    res = run(a)
    with open(a.out, 'w', encoding='utf-8') as f:
        json.dump(res, f, indent=1, sort_keys=True)
    print(json.dumps(res, sort_keys=True))
    return 0 if res['all_pass'] else 5


if __name__ == '__main__':
    sys.exit(main())
