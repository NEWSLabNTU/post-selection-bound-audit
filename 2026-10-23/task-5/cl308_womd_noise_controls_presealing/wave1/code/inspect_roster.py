"""CL308 read-only inspection inside the sandbox: formats and roster counts (no model, no truth).

Prints: one cache meta/NPZ layout, the formal ledger header and one shard's field layout, and from all 5,858 meta
files the counts sum k, sum kL, sum(1+k+kL), A = sum ceil(kL/B), C = sum ceil((1+k+kL)/B), L >= 32 windows.
Writes work/gates/INSPECT_ROSTER.json.  Thread limits are checked before numpy is imported.
"""
import json
import math
import os
import sys

for v in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS'):
    assert os.environ.get(v) == '1', v
import numpy as np  # noqa: E402

CACHE = '/mnt/evo/thsxw/womd_eval/formal_v1/cache'
LED = '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_%d'
B = 128


def layout(arrs):
    return {k: [str(v.dtype), list(v.shape)] for k, v in arrs.items()}


def main():
    rows = [json.loads(l) for l in open(CACHE + '/WINDOWS.jsonl', encoding='utf-8')]
    out = {'windows_rows': len(rows), 'row_keys': sorted(rows[0])}
    meta0 = json.load(open(os.path.join(CACHE, rows[0]['meta_file']), encoding='utf-8'))
    out['meta_keys'] = sorted(meta0)
    out['meta_example_types'] = {k: type(v).__name__ for k, v in meta0.items()}
    with np.load(os.path.join(CACHE, rows[0]['npz_file']), allow_pickle=False) as z:
        out['npz_layout'] = layout({k: z[k] for k in z.files})
    for seed in (20261006, 20261007):
        hdr = json.load(open(LED % seed + '/HEADER.json', encoding='utf-8'))
        idx = json.load(open(LED % seed + '/INDEX.json', encoding='utf-8'))
        out['header_%d' % seed] = hdr
        out['index_len_%d' % seed] = len(idx)
        out['index_rec_keys_%d' % seed] = sorted(idx[0])
        with np.load(os.path.join(LED % seed, idx[0]['file']), allow_pickle=False) as z:
            out['shard_layout_%d' % seed] = layout({k: z[k] for k in z.files})
    with open(LED % 20261006 + '/ACTION_IDENTITIES.jsonl', encoding='utf-8') as f:
        out['action_identity_keys'] = sorted(json.loads(f.readline()))
    s = dict(sum_k=0, sum_kL=0, sum_L=0, actions=0, A=0, C=0, repl=0, L_ge_32=0, L_gt_32=0, k_hist={}, max_L=0,
             n1_rows_aligned=0, n1b_rows_aligned=0, empty=0)
    for r in rows:
        m = json.load(open(os.path.join(CACHE, r['meta_file']), encoding='utf-8'))
        k = sum(1 for x in m['slot_ids'] if x is not None) - 1
        L = len(m['cand_ids'])
        assert m['n_occ'] == k and m['L_w'] == L and (L == 0 or k == 14)
        s['sum_k'] += k
        s['sum_L'] += L
        s['sum_kL'] += k * L
        s['actions'] += 1 + k + k * L
        s['A'] += math.ceil(k * L / B)
        s['C'] += math.ceil((1 + k + k * L) / B)
        s['repl'] += int(L >= 1)
        s['empty'] += int(k * L == 0)
        s['L_ge_32'] += int(L >= 32)
        s['L_gt_32'] += int(L > 32)
        s['max_L'] = max(s['max_L'], L)
        s['k_hist'][k] = s['k_hist'].get(k, 0) + 1
        if L >= 32:
            s['n1_rows_aligned'] += k * 32
            s['n1b_rows_aligned'] += 448
    out['roster'] = s
    out['numpy'] = np.__version__
    out['python'] = sys.version.split()[0]
    with open('/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/INSPECT_ROSTER.json', 'x') as f:
        json.dump(out, f, indent=1, sort_keys=True, default=str)
    print(json.dumps(out, indent=1, sort_keys=True, default=str))


if __name__ == '__main__':
    main()
