"""h_run_v1 step 2: per-window structure and action-map check (CPU, no forward).
Registration sections 3.1, 3.2, 7(f), 13.1. gains.npz: only npy headers (row counts) are read here.
features0.npz: only columns 0 and 1. complete.json: only N, K, actions, tokens. native.npz: pool, ego,
baseline_agents (labels are not touched)."""
import os, sys, io, json
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hcommon import *

GAIN_ARRAYS = ['D', 'J1', 'minADE', 'minFDE', 'MR', 'top1_FDE', 'MR1']
RANK_SOURCES = dict(
    WF=['selector_selection_conditioned_v1/direct_wayformer/Wayformer/wf_dataset.py:81-91 sort_agents_hist_by_distance (min over the 20 history frames of x^2+y^2, argsort ascending)',
        'selector_selection_conditioned_v1/dev_vendor/cross_backbone/extract_wayformer.py:44-51 collect_with_tokens (same key; sorted_pool/sorted_tokens share one order; asserted equal to the native sort)',
        'data_size_learning_curve_v1/data.py:90 pool,tokens=collect_with_tokens(...); assert concat(baseline[0], pool[:k]) == baseline'],
    SF=['confirmation_assets_v1/projects/skillformer/diagnostics/extract.py:47-54 (min over the 20 history frames of x^2+y^2, torch argsort; pool, dist2 and pool_tokens share one order)',
        'confirmation_assets_v1/projects/skillformer/Wayformer/wf_dataset.py:217-227 (native sort, same key)',
        'data_size_learning_curve_v1/source_history/data.py:86-88 pools/<scene>.npz + meta[agent_tokens]'])
MISSING_FRAME_SOURCES = dict(
    WF=['selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:247 output_agents = torch.ones((num_agents,T,9)) (a frame without the track stays an all-ones row)',
        'selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py:259-265 keep tracks with last timestamp >= 1.8 and first timestamp < 0.5',
        'selector_selection_conditioned_v1/dev_vendor/cross_backbone/extract_wayformer.py:29,38 (token-aware mirror, asserted equal)'],
    SF=['confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:261 output_agents = torch.ones((num_agents, T, 9))',
        'confirmation_assets_v1/projects/skillformer/Wayformer/utils.py:272-279 same first/last timestamp filter'],
    validity_rule='cross_backbone/legacy_core.py:68-70 valid_rows(): class one-hot (columns 5:8) is 0/1 and sums to 1; an all-ones row sums to 3 and is invalid')


def min_dist2(pool):
    d = (pool[:, :, 0:2] ** 2).sum(-1)
    d[(pool[:, :, 0] == 0) & (pool[:, :, 1] == 0)] = 1e8
    return d.min(1)


def main():
    (OUT / 'structure').mkdir(exist_ok=False)
    ctx = Ctx(); gb = ctx.plan['gain_batch']; s1 = json.loads((OUT / 'step1_summary.json').read_text())
    c2 = json.loads((PC2 / 'counts.json').read_text())
    srep_txt = (OUT / 'vendor_copies/swap_repro.py').read_text(encoding='utf-8')
    check("subset=lambda o,i,n:tuple(sorted(set(range(k))-{o}|{k+i}))" in srep_txt and "o,i=divmod(index,n-k);r=subset(o,i,n)" in srep_txt, 'swap_repro.py mapping text')
    srep_line = [i + 1 for i, l in enumerate(srep_txt.splitlines()) if "o,i=divmod(index,n-k);r=subset(o,i,n)" in l]
    for name in MODELS:
        k = ctx.K[name]; W = ctx.swap_windows(name); rows = []; dec = np.zeros(10, np.int64)
        A = dict(o=[], i=[], inr=[], dec=[], off=[0], toks=[], toff=[0], lo=[], lof=[0])
        mx = dict(feat0=0., feat1=0.); bad_valid_windows = 0; bad_valid_agents = 0; pool_bad_agents = 0; pool_agents = 0; bymap = {}
        for w in W:
            sid = w['scene_id']; folder = SRC / 'data' / name / sid; n = w['N']
            info = ctx.js(folder / 'complete.json', sid); tokens = [str(t) for t in info['tokens']]
            check(info['N'] == n and info['K'] == k and len(tokens) == n and len(set(tokens)) == n, 'tokens not unique / N ' + sid)
            a = ctx.npz(folder / 'native.npz', sid, ['pool', 'ego', 'baseline_agents']); pool = a['pool']
            check(pool.shape == (n, 20, 9) and pool.dtype == np.float32 and a['ego'].shape == (20, 9), 'pool shape ' + sid)
            check(a['baseline_agents'].tobytes() == np.concatenate([a['ego'][None], pool[:k]]).tobytes(), 'native Top-K is not pool[:K] ' + sid)
            md = min_dist2(pool); check(bool(np.all(np.diff(md) >= 0)), 'pool is not in native distance order ' + sid)
            if name == 'SF':
                meta = ctx.js(folder / 'pools' / (sid + '.json'), sid); pz = ctx.npz(folder / 'pools' / (sid + '.npz'), sid, ['pool', 'dist2'])
                check([str(t) for t in meta['agent_tokens']] == tokens and meta['N'] == n and meta['K'] == k, 'SF pool tokens differ from complete.json ' + sid)
                check(pz['pool'].tobytes() == pool.tobytes(), 'SF pools npz pool differs from native.npz ' + sid)
                check(np.array_equal(pz['dist2'], md) and bool(np.all(np.diff(pz['dist2']) >= 0)), 'SF stored dist2 ' + sid)
            # --- rows of gains.npz (headers only) ---
            sh = npz_shapes(ctx.rd(folder / 'gains.npz', sid)); check(sorted(sh) == sorted(GAIN_ARRAYS), 'gains arrays ' + sid)
            n_w = sh['D'][0][0]; check(all(sh[g] == ((n_w,), 'float64') for g in GAIN_ARRAYS), 'gains shapes ' + sid)
            check(n_w == info['actions'] == w['actions'], 'gains rows != actions ' + sid)
            # --- action map recovered from the enumeration loop ---
            o, i = enumerate_actions(k, n, gb); check(len(o) == n_w, 'action count != gains rows ' + sid)
            check(len({(int(x), int(y)) for x, y in zip(o, i)}) == n_w, 'duplicate (o,i) ' + sid)
            legal_out = sorted(set(int(x) for x in o)); k_w = len(legal_out); cand = sorted(set(int(x) for x in i)); c_w = len(cand)
            check(n_w >= k_w, 'n_w < k_w ' + sid)
            check(all(0 <= x < k for x in legal_out), 'out agent outside native Top-K ' + sid)
            inr = k + i; check(int(inr.min()) >= k and int(inr.max()) < n, 'in agent not outside the truncation ' + sid)
            check(cand == list(range(n - k)), 'candidate indices are not 0..c_w-1 ' + sid)
            complete = (k_w == k) and (n_w == k * c_w) and all(sorted(int(y) for y in i[o == x]) == cand for x in legal_out)
            check(complete, 'not a complete pairing ' + sid)          # registration 3.1: stop and report
            out_tok = [tokens[int(x)] for x in o]; in_tok = [tokens[int(x)] for x in inr]
            check(set(out_tok) == set(tokens[:k]) and set(in_tok) == set(tokens[k:]) and not (set(out_tok) & set(in_tok)), 'token domains ' + sid)
            # candidate index j follows the rank order among candidates outside the truncation
            check(all(int(i[r]) == int(inr[r]) - k for r in range(n_w)) and bool(np.all(np.diff(md[k:]) >= 0)), 'candidate order ' + sid)
            # --- cross-check: features0 columns 0, 1 ---
            X = ctx.npz(folder / 'features0.npz', sid, ['X'])['X']; check(X.shape == (n_w, 184), 'features0 shape ' + sid)
            f0 = float(np.max(np.abs(X[:, 0].astype(np.float64) - (o + 1) / k))); f1 = float(np.max(np.abs(X[:, 1].astype(np.float64) - (inr + 1) / n)))
            check(f0 <= 1e-6 and f1 <= 1e-6, 'features0 columns 0/1 disagree with the action map %s (%g, %g)' % (sid, f0, f1)); mx['feat0'] = max(mx['feat0'], f0); mx['feat1'] = max(mx['feat1'], f1)
            del X
            # --- 20-frame validity (S0 agents; whole pool for information) ---
            v = np.stack([valid_frames(pool[r]) for r in range(n)]); mono = np.all(np.diff(pool[:, :, 8], axis=1) > 0, axis=1)
            ok = v.all(1) & mono; s0_bad = int((~ok[:k]).sum()); bad_valid_agents += s0_bad; bad_valid_windows += (s0_bad > 0); pool_bad_agents += int((~ok).sum()); pool_agents += n
            M_w = min(M_CAP, n_w); d = (10 * np.arange(c_w)) // c_w + 1; dec += np.bincount(d - 1, minlength=10)
            rows.append(dict(scene_id=sid, group=w['group'], N=n, K=k, k_w=k_w, c_w=c_w, n_w=int(n_w), M_w=int(M_w), complete_pairing=True,
                             S0_agents_with_invalid_frames=s0_bad, S0_valid_frames_min=int(v[:k].sum(1).min())))
            A['o'].append(o.astype(np.int16)); A['i'].append(i.astype(np.int16)); A['inr'].append(inr.astype(np.int16)); A['dec'].append(d[i].astype(np.int8)); A['off'].append(A['off'][-1] + n_w)
            A['toks'] += tokens; A['toff'].append(A['toff'][-1] + n); A['lo'] += legal_out; A['lof'].append(A['lof'][-1] + k_w); bymap[sid] = (n, o, inr)
        # --- totals against the registration and the second pre-count ---
        Msum = sum(r['M_w'] for r in rows); nsum = sum(r['n_w'] for r in rows); groups = sorted({r['group'] for r in rows})
        check(len(rows) == EXPECT[name]['windows'] == c2[name]['swap_windows'], 'window count ' + name)
        check(len(groups) == EXPECT[name]['recordings'], 'recording count ' + name)
        check(Msum == EXPECT[name]['M_sum'] == c2[name]['M_sum'], 'sum of M_w %s: %d' % (name, Msum))
        check(nsum == EXPECT[name]['total_swaps'] == c2[name]['total_swaps'], 'swap total ' + name)
        check(sum(r['M_w'] < 64 for r in rows) == c2[name]['windows_M_lt_64'] and min(r['n_w'] for r in rows) == c2[name]['min_swaps_in_window'], 'M<64 windows ' + name)
        check(dec.tolist() == c2[name]['decile_swaps_per_out_rank'], 'in-candidate decile counts differ from h_precount_v2 ' + name)
        formal = sum(1 + 5 * r['M_w'] + r['k_w'] for r in rows); check(formal == EXPECT[name]['formal'], 'formal forward count %s: %d' % (name, formal))
        verify = 2 * len(rows) + 100 + 50 + 10; check(verify == EXPECT[name]['verify'], 'verification forward count ' + name)
        # --- cross-check: the 25 swaps replayed by h_precount_v2/swap_repro.py ---
        sr = json.loads((PC2 / ('swap_repro_%s.json' % name)).read_text()); check(len(sr['rows']) == 25, 'swap_repro rows')
        for r in sr['rows']:
            n, o, inr = bymap[r['scene_id']]; check(r['N'] == n and r['out_rank'] == int(o[r['index']]) + 1 and r['in_rank'] == int(inr[r['index']]) + 1, 'swap_repro mapping differs ' + str(r['scene_id']))
        amap = new_output(OUT / 'structure' / ('action_map_%s.npz' % name))
        np.savez(amap, model=np.array(name), K=np.array(k, np.int64), scene_ids=np.array([r['scene_id'] for r in rows]), groups=np.array([r['group'] for r in rows]),
                 N=np.array([r['N'] for r in rows], np.int64), n_w=np.array([r['n_w'] for r in rows], np.int64), k_w=np.array([r['k_w'] for r in rows], np.int64),
                 c_w=np.array([r['c_w'] for r in rows], np.int64), M_w=np.array([r['M_w'] for r in rows], np.int64), offsets=np.array(A['off'], np.int64),
                 out_rank0=np.concatenate(A['o']), cand0=np.concatenate(A['i']), in_rank0=np.concatenate(A['inr']), in_decile=np.concatenate(A['dec']),
                 legal_out_offsets=np.array(A['lof'], np.int64), legal_out_rank0=np.array(A['lo'], np.int16), token_offsets=np.array(A['toff'], np.int64), tokens=np.array(A['toks']))
        res = dict(model=name, K=k, generated_utc=utc(), windows=len(rows), recordings=len(groups), total_swaps=int(nsum), M_sum=int(Msum), windows_M_lt_64=int(sum(r['M_w'] < 64 for r in rows)),
                   max_n_w=int(max(r['n_w'] for r in rows)), min_n_w=int(min(r['n_w'] for r in rows)), M_w_values={str(v_): int(sum(r['M_w'] == v_ for r in rows)) for v_ in sorted({r['M_w'] for r in rows})},
                   formal_forwards=int(formal), verification_forwards=int(verify),
                   complete_pairing_all_windows=True, k_w_equals_K_all_windows=True, n_w_equals_K_times_c_w_all_windows=True, n_w_ge_k_w_all_windows=True, duplicate_actions=0,
                   equals_h_precount_v2_counts=True,
                   action_map=dict(file=str(amap), sha256=sha_file(amap),
                                   source='enumeration loop that fills j1[] and saves gains.npz: row r -> (o, i) = divmod(r, N-K); out agent = native rank o (0-based, in Top-K), in agent = native rank K+i (i-th candidate outside the truncation)',
                                   source_lines=dict(WF={'data_size_learning_curve_v1/data.py': {k_: s1['label_code']['evidence_lines_current'][k_] for k_ in ['swap_batches', 'swap_index_loop', 'swap_divmod', 'swap_store_J1', 'gains_saved', 'tokens_stored']}},
                                                     SF={'data_size_learning_curve_v1/source_history/data.py': {k_: s1['label_code']['evidence_lines_original'][k_] for k_ in ['swap_batches', 'swap_index_loop', 'swap_divmod', 'swap_store_J1', 'gains_saved', 'tokens_stored']}})[name],
                                   stored_action_index='none: gains.npz stores no (o,i) or token; feature_index/*.json has only N, K, actions (count)',
                                   assembly_rule_used_as_evidence=False,
                                   token_field='complete.json: tokens (length N, native rank order; row j of native.npz pool)' + ('; SF also pools/<scene>.json: agent_tokens (equal in all windows)' if name == 'SF' else ''),
                                   rank_definition_sources=RANK_SOURCES[name],
                                   per_window_checks=dict(actions_equal_gain_rows=True, unique_actions=True, out_in_native_TopK=True, in_outside_truncation=True, tokens_unique_and_ordered=True,
                                                          native_TopK_equals_pool_prefix=True, pool_in_native_distance_order=True, candidate_index_follows_rank_order=True),
                                   cross_checks=dict(features0_col0_max_abs_diff=mx['feat0'], features0_col1_max_abs_diff=mx['feat1'], features0_tolerance=1e-6, features0_windows=len(rows),
                                                     swap_repro_script_mapping='vendor_copies/swap_repro.py:%s o,i=divmod(index,n-k) - same rule' % srep_line, swap_repro_25_rows_equal=True,
                                                     part_A='not applicable: the Part A input stores scores by row index only, no agent identity; index domain = gains.npz rows (lengths equal, step 1)')),
                   history_validity=dict(S0_windows_with_invalid_frames=int(bad_valid_windows), S0_agents_with_invalid_frames=int(bad_valid_agents), S0_agents=len(rows) * k,
                                         pool_agents_with_invalid_frames=int(pool_bad_agents), pool_agents=int(pool_agents), missing_frame_representation=MISSING_FRAME_SOURCES[name],
                                         validity_rule=MISSING_FRAME_SOURCES['validity_rule'], also_checked='timestamps (column 8) strictly increasing over the 20 frames'),
                   in_candidate_decile_swaps_per_out_rank=dec.tolist(), per_window=rows)
        write_json(new_output(OUT / 'structure' / ('structure_%s.json' % name)), res)
        print(json.dumps({k_: v_ for k_, v_ in res.items() if k_ != 'per_window'}, ensure_ascii=False, indent=1))
    rd = [dict(path=p, sha256=h, size=sz) for p, (h, sz) in sorted(ctx.read.items())]
    write_json(new_output(OUT / 'structure' / 'files_read_step2.json'), dict(count=len(rd), entries=rd))
    print('STEP2 OK')


if __name__ == '__main__':
    main()
