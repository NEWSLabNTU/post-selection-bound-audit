"""neighbor_split_audit_v1 shared core (item 1.2). Works on cached INPUT agent rows only.
Positions are used in memory for filtering / sorting / counting; never written out.

Native rules copied verbatim (logic unchanged) from the evaluation pipeline:
  history filter : Wayformer/utils.py::sampled_tracked_objects_to_agents
                   mask = (last_timestamps >= 1.8) & (first_timestamps < 0.5)      [column 8]
  ordering       : wf_dataset.py::sort_agents_hist_by_distance / diagnostics/extract.py::CaptureProcessor
                   dist2=(x^2+y^2); dist2[(x==0)&(y==0)]=1e8; min over 20 frames; torch argsort (default, unstable)
"""
import numpy as np
import torch


def valid_frames(rows):
    t = rows[:, :, 5:8]
    return np.all((t == 0) | (t == 1), axis=2) & (t.sum(2) == 1)


def native_filter(rows):
    return (rows[:, -1, 8] >= 1.8) & (rows[:, 0, 8] < 0.5)


def native_min_dist(rows):
    t = torch.from_numpy(np.ascontiguousarray(rows))
    dist2 = (t[:, :, 0:2] ** 2).sum(dim=-1)
    pad_mask = (t[:, :, 0] == 0) & (t[:, :, 1] == 0)
    dist2[pad_mask] = 1e8
    min_dist, _ = dist2.min(dim=1)
    return min_dist


def analyse(agents, K, keep_rows):
    """agents: cached array (n,20,9), row 0 = ego. keep_rows: rows the training loader feeds (None = all)."""
    a = np.asarray(agents)
    assert a.ndim == 3 and a.shape[1:] == (20, 9) and a.shape[0] >= 1
    cached = a[1:]                                    # cached neighbour rows
    R = a if keep_rows is None else a[:keep_rows]     # exact model input rows, order preserved
    r_nb = R[1:]
    n_c, n_r = len(cached), len(r_nb)
    vf = valid_frames(cached) if n_c else np.zeros((0, 20), bool)
    nvalid = vf.sum(1)
    # surrogate identity = column 4 (first-seen track index written by extract_agent_feature); NOT a nuPlan token
    ids = []
    for row, v in zip(cached, vf):
        vals = np.unique(row[v, 4]) if v.any() else np.array([])
        ids.append(int(vals[0]) if len(vals) == 1 and float(vals[0]).is_integer() else None)
    out = dict(cached_rows=int(len(a)), cached_neighbor_rows=n_c, model_rows=int(len(R)), model_neighbor_rows=n_r,
               clipped_rows=int(len(a) - len(R)),
               padding_rows_in_R=int((nvalid[:n_r] == 0).sum()), partially_invalid_rows_in_R=int(((nvalid[:n_r] > 0) & (nvalid[:n_r] < 20)).sum()),
               rows_without_nuplan_token_in_R=n_r,     # the caches store no per-agent nuPlan track_token at all
               rows_without_surrogate_id_in_R=int(sum(i is None for i in ids[:n_r])))
    # duplicates (surrogate id) among cached rows; only INPUT fields (the 20x9 row) are compared
    seen = {}; dup_same = dup_diff = 0; keep = []
    for j, i in enumerate(ids):
        if i is None: keep.append(j); continue
        if i in seen:
            if np.array_equal(cached[seen[i]], cached[j]): dup_same += 1
            else: dup_diff += 1; keep.append(j)
        else: seen[i] = j; keep.append(j)
    out.update(duplicate_id_rows_identical_input=dup_same, duplicate_id_rows_different_input=dup_diff,
               duplicate_id_rows_in_R=int(sum(1 for j, i in enumerate(ids[:n_r]) if i is not None and seen.get(i) != j)))
    # evaluation rule recomputed inside the cached rows
    filt = native_filter(cached) if n_c else np.zeros(0, bool)
    cand = np.flatnonzero(filt)
    if len(cand):
        md = native_min_dist(cached[cand]); order = md.argsort().numpy(); mdn = md.numpy()
        native_idx = cand[order]; smd = mdn[order]
    else:
        native_idx = np.zeros(0, int); smd = np.zeros(0, np.float32)
    top_idx = native_idx[:K]
    out.update(eval_rule_candidates_in_cache=int(len(cand)), cached_rows_failing_native_filter=int((~filt).sum()),
               eval_candidates_le_K=bool(len(cand) <= K),
               ties_among_cached_candidates=int((np.diff(smd) == 0).sum()) if len(smd) > 1 else 0,
               tie_at_K_boundary=bool(len(smd) > K and smd[K - 1] == smd[K]))
    if n_c:
        mall = native_min_dist(cached).numpy()
        out['cached_order_nondecreasing_min_dist'] = bool(np.all(np.diff(mall) >= 0))
    else:
        out['cached_order_nondecreasing_min_dist'] = True
    # identity regimes
    real = [j for j in range(n_r) if nvalid[j] > 0]            # real agents in R (non padding)
    # (A) strict: identity must be a nuPlan token stored in the cache -> absent for every neighbour row
    strict_ok = (n_r == 0 and n_c == 0)
    # (B) surrogate: column-4 index, unique or exact duplicates only
    sur_ok = all(ids[j] is not None for j in range(n_c)) and dup_diff == 0 and all(nvalid[j] > 0 for j in range(n_c))
    def compare():
        T = []
        for j in real:
            if ids[j] not in T: T.append(ids[j])
        S = []
        for j in top_idx:
            if ids[j] not in S: S.append(ids[j])
        d = len(set(T) - set(S)); same = set(T) == set(S)
        return dict(d_set=d, sets_equal=same, order_differs=(T != S) if same else None, T_size=len(set(T)), S_size=len(set(S)))
    empty = dict(d_set=0, sets_equal=True, order_differs=False, T_size=0, S_size=0)
    out['strict'] = dict(determinable=strict_ok, **(empty if strict_ok else dict(d_set=None, sets_equal=None, order_differs=None, T_size=None, S_size=None)))
    out['surrogate'] = dict(determinable=bool(sur_ok), **(compare() if sur_ok else dict(d_set=None, sets_equal=None, order_differs=None, T_size=None, S_size=None)))
    return out


def ratio(yes, unknown, n):
    return dict(N=n, determinable=n - unknown, undeterminable=unknown, yes=yes, ratio_of_N=(yes / n if n else None),
                interval=[yes / n, (yes + unknown) / n] if n else None)


def summarize(rows, regime):
    """rows: per-sample dicts with 'recording'. Returns per-sample and recording-equal summaries for one identity regime."""
    def block(rr):
        n = len(rr); det = [r for r in rr if r[regime]['determinable']]; unk = n - len(det)
        d = [r[regime]['d_set'] for r in det]
        eq = [r for r in det if r[regime]['sets_equal']]
        le = [r for r in rr if r['eval_candidates_le_K']]; le_det = [r for r in le if r[regime]['determinable']]
        return dict(N=n, determinable=len(det), undeterminable=unk,
                    d_set_distribution={str(v): d.count(v) for v in sorted(set(d))}, d_set_mean_over_determinable=(float(np.mean(d)) if d else None),
                    d_set_gt0=ratio(sum(v > 0 for v in d), unk, n),
                    order_differs=dict(ratio(sum(bool(r[regime]['order_differs']) for r in eq), unk, n), samples_with_equal_sets=len(eq)),
                    eval_candidates_le_K=dict(N=len(le), determinable=len(le_det), undeterminable=len(le) - len(le_det),
                                              sets_equal=sum(bool(r[regime]['sets_equal']) for r in le_det), sets_differ=sum(not r[regime]['sets_equal'] for r in le_det)))
    per_sample = block(rows)
    recs = sorted({r['recording'] for r in rows}); acc = {k: [] for k in ['dpos_lo', 'dpos_hi', 'ord_lo', 'ord_hi', 'dmean']}
    for g in recs:
        b = block([r for r in rows if r['recording'] == g])
        acc['dpos_lo'].append(b['d_set_gt0']['interval'][0]); acc['dpos_hi'].append(b['d_set_gt0']['interval'][1])
        acc['ord_lo'].append(b['order_differs']['interval'][0]); acc['ord_hi'].append(b['order_differs']['interval'][1])
        if b['d_set_mean_over_determinable'] is not None: acc['dmean'].append(b['d_set_mean_over_determinable'])
    rec = dict(recordings=len(recs), d_set_gt0_interval=[float(np.mean(acc['dpos_lo'])), float(np.mean(acc['dpos_hi']))],
               order_differs_interval=[float(np.mean(acc['ord_lo'])), float(np.mean(acc['ord_hi']))],
               d_set_mean=(float(np.mean(acc['dmean'])) if acc['dmean'] else None), recordings_with_determinable_samples=len(acc['dmean']))
    return dict(per_sample=per_sample, recording_equal=rec)


STRUCT_KEYS = ['cached_rows', 'cached_neighbor_rows', 'model_neighbor_rows', 'clipped_rows', 'padding_rows_in_R', 'partially_invalid_rows_in_R',
               'rows_without_nuplan_token_in_R', 'rows_without_surrogate_id_in_R', 'duplicate_id_rows_in_R', 'duplicate_id_rows_identical_input',
               'duplicate_id_rows_different_input', 'eval_rule_candidates_in_cache', 'cached_rows_failing_native_filter', 'ties_among_cached_candidates']


def structure(rows):
    out = {k: int(sum(r[k] for r in rows)) for k in STRUCT_KEYS}
    out.update(samples=len(rows), samples_with_clipped_rows=sum(r['clipped_rows'] > 0 for r in rows), samples_with_padding_rows=sum(r['padding_rows_in_R'] > 0 for r in rows),
               samples_with_duplicate_id=sum(r['duplicate_id_rows_identical_input'] + r['duplicate_id_rows_different_input'] > 0 for r in rows),
               samples_cached_order_nondecreasing=sum(r['cached_order_nondecreasing_min_dist'] for r in rows), samples_with_ties=sum(r['ties_among_cached_candidates'] > 0 for r in rows),
               samples_tie_at_K_boundary=sum(r['tie_at_K_boundary'] for r in rows), samples_eval_candidates_le_K=sum(r['eval_candidates_le_K'] for r in rows),
               samples_with_rows_failing_native_filter=sum(r['cached_rows_failing_native_filter'] > 0 for r in rows),
               cached_neighbor_rows_histogram={str(v): sum(r['cached_neighbor_rows'] == v for r in rows) for v in sorted({r['cached_neighbor_rows'] for r in rows})})
    return out
