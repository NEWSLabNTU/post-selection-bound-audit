"""Step 1 (A): ordering & truncation boundary for all target windows (method of column_list_v2/08_samples.py).
Run in the confirmation env (Python 3.9.25, Torch 2.7.1+cu118, NumPy 2.0.2); torch only for CPU argsort."""
import sys
sys.path.insert(0, '/root/autodl-tmp/matching_precount_v1/code')
from common import *
import torch
torch.set_num_threads(1)
from collections import Counter

def main():
    env = dict(python=sys.version, numpy=np.__version__, torch=torch.__version__, threads=torch.get_num_threads(), nice=os.nice(0),
               cuda_visible=os.environ.get('CUDA_VISIBLE_DEVICES'))
    log('ENV', json.dumps(env))
    check(sys.version.startswith('3.9.25') and np.__version__ == '2.0.2' and torch.__version__ == '2.7.1+cu118', 'environment differs from confirmation env')
    S = dict(env=env, models={})
    for m in MODELS:
        plan, W = load_all(m, want_matrix=False)
        rows = []; bad = []; key_np_mismatch = 0; maxdiff_all = 0.0
        for w in W:
            pool = w['pool']; N, K = w['N'], w['K']
            if N == 0:
                continue
            v = frame_valid(pool); first = v.argmax(1)
            check(v[np.arange(N), first].all(), 'agent without valid frame ' + w['sid'])
            idf = pool[np.arange(N), first, 4]; ids = idf.astype(np.int64)
            check(np.array_equal(ids.astype(np.float32), idf) and len(set(ids.tolist())) == N, 'column-4 ids not unique integers ' + w['sid'])
            s2p = np.argsort(ids, kind='stable'); pre = pool[s2p]
            ten = torch.from_numpy(pre.copy())
            dist = (ten[:, :, :2] ** 2).sum(dim=-1)
            dist[(ten[:, :, 0] == 0) & (ten[:, :, 1] == 0)] = 1e8
            key = dist.min(dim=1).values
            order = key.argsort()                       # torch default (stable=False), CPU
            o = order.numpy(); reproduced = s2p[o]
            sorted_key = key[order].numpy()
            knp = native_key(pool)
            key_pool_order = np.empty(N, np.float32); key_pool_order[s2p] = key.numpy()
            key_equal = bool(np.array_equal(knp, key_pool_order))      # order-independent per-agent comparison
            key_np_mismatch += int(not key_equal)
            if N <= K:
                continue
            pool_ok = bool(np.array_equal(reproduced, np.arange(N)))
            tok_ok = [w['tokens'][int(i)] for i in reproduced] == w['tokens']
            s0_ok = bool(np.array_equal(w['base'][1:], pool[:K]) and np.array_equal(w['base'][0], w['ego']) and w['base'].shape[0] == K + 1
                         and np.array_equal(reproduced[:K], np.arange(K)))
            r = dict(window_id=w['sid'], recording=w['rec'], N=N, K=K, pool_order_reproduced=int(pool_ok), tokens_reproduced=int(tok_ok),
                     S0_reproduced=int(s0_ok), numpy_key_equals_torch_key=int(key_equal))
            if m == 'SF':
                oi_ok = bool(np.array_equal(o, w['orig'])); md = float(np.max(np.abs(sorted_key.astype(np.float64) - w['dist2'].astype(np.float64))))
                maxdiff_all = max(maxdiff_all, md)
                r.update(original_indices_reproduced=int(oi_ok), max_abs_diff_vs_cached_dist2_m2=repr(md), dist2_source=w['dist2_src'])
            else:
                oi_ok = True
                r.update(original_indices_reproduced='n/a (WF)', max_abs_diff_vs_cached_dist2_m2='unavailable: WF native cache has no original key', dist2_source='none')
            kK, kK1 = sorted_key[K - 1], sorted_key[K]
            cnt = Counter(sorted_key.tolist())
            tie_groups = [k_ for k_, c_ in cnt.items() if c_ > 1]
            other = [k_ for k_ in tie_groups if not (kK == kK1 and k_ == float(kK))]
            r.update(key_K_m2=repr(float(kK)), key_K1_m2=repr(float(kK1)), boundary_tie=int(kK == kK1),
                     diff_m2=repr(float(np.float64(kK1) - np.float64(kK))), other_tie_groups_in_pool=len(other))
            rows.append(r)
            if not (pool_ok and tok_ok and s0_ok and oi_ok and key_equal):
                bad.append(r)
        fields = list(rows[0].keys())
        write_csv(TAB / f'order_check_{m}.csv', rows, fields)
        S['models'][m] = dict(target_windows=len(rows), not_reproduced=len(bad), not_reproduced_rows=bad,
                              boundary_ties=sum(r['boundary_tie'] for r in rows), windows_with_other_ties=sum(r['other_tie_groups_in_pool'] > 0 for r in rows),
                              other_tie_groups_total=sum(r['other_tie_groups_in_pool'] for r in rows),
                              numpy_key_mismatch_all_994=key_np_mismatch,
                              max_abs_diff_vs_cached_dist2_m2=(maxdiff_all if m == 'SF' else 'unavailable'))
        log(m, json.dumps({k: v for k, v in S['models'][m].items() if k != 'not_reproduced_rows'}))
    S['status'] = 'passed' if all(S['models'][m]['not_reproduced'] == 0 and S['models'][m]['numpy_key_mismatch_all_994'] == 0 for m in MODELS) else 'FAILED'
    write_json(WORK / 'stepA.json', S); dump_read('stepA')
    print('STEP_A', S['status'])

if __name__ == '__main__':
    try:
        main()
    except Stop as e:
        write_json(WORK / 'stepA_STOPPED.json', dict(stopped=str(e))); print('STOPPED', e); sys.exit(2)
