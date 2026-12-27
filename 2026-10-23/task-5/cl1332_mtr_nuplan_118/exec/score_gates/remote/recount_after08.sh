nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
CUDA_VISIBLE_DEVICES= nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B - "$P" <<'PY'
import collections, json, statistics, sys
P = sys.argv[1]
full = json.load(open(P + '/full_compare_s08/FULL_formal_vs_certificate_s08.json'))
c = json.load(open(P + '/cause_full_s08/DIAG64_FULL.json'))
plan = json.load(open(P + '/cause_full_s08/PLAN.json'))
A = c['actions']
print('KEYS', sorted(A[0]))
print('FULLKEYS', sorted(k for k in full))


def count(A):
    L = [r for r in A if r['listed_over']]
    N = [r for r in A if not r['listed_over']]
    return {'tested': len(A), 'unique': len({(r['window'], r['row']) for r in A}), 'listed': len(L), 'companions': len(N),
            'stored_equal': sum(r['A_is_stored'] and r['B_is_stored'] for r in A), 'listed_over_1mm': sum(r['gap32_mm'] > 1 for r in L),
            'companion_over_1mm': sum(r['gap32_mm'] > 1 for r in N), 'companion_over_0.1mm': sum(r['gap32_mm'] > .1 for r in N),
            'listed_changed32': sum(r['changed32'] > 0 for r in L), 'companion_changed32': sum(r['changed32'] > 0 for r in N), 'changed64': sum(r['changed64'] > 0 for r in A),
            'max32': max(r['gap32_mm'] for r in A), 'max64': max(r['gap64_mm'] for r in A), 'prob64': max(r['prob_gap64'] for r in A), 'same_top1_64': sum(r['same_top1_64'] for r in A),
            'windows_listed': len({r['window'] for r in L})}


z = count(A)
print('COUNT', json.dumps(z, sort_keys=True))
want = {'tested': 6730, 'unique': 6730, 'listed': full['all64_above_1mm'], 'stored_equal': 6730, 'listed_over_1mm': full['all64_above_1mm'], 'companion_over_1mm': 0, 'changed64': 0, 'same_top1_64': 6730, 'max32': full['all64_max_mm']}
bad = [k for k in want if z[k] != want[k]]
print('RECOUNT', 'PASS' if not bad and z['max64'] <= 1e-3 else 'FAIL', bad)
for field, value in (('changed64', 1), ('gap64_mm', .5), ('A_is_stored', False), ('listed_over', False)):       # each altered row must be seen
    B = [dict(r) for r in A]
    i = next(i for i, r in enumerate(B) if r['listed_over'])
    B[i][field] = value
    y = count(B)
    print('ALTERED', field, 'SEEN' if [k for k in want if y[k] != want[k]] or y['max64'] > 1e-3 else 'NOT SEEN')
L = [r for r in A if r['listed_over']]
b = collections.Counter('1-2' if r['gap32_mm'] <= 2 else '2-10' if r['gap32_mm'] <= 10 else '10-100' if r['gap32_mm'] <= 100 else '>100' for r in L)
print('BINS_MM', dict(b))
w = collections.Counter(r['window'][:8] for r in L)
print('TOP_WINDOWS', w.most_common(3))
m = max(A, key=lambda r: r['gap32_mm'])
print('LARGEST', json.dumps({k: v for k, v in m.items() if not isinstance(v, (list, dict))}, sort_keys=True))
print('RECOUNT_END')
PY
