PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cd /tmp && nice -n 19 ionice -c2 -n7 $PY -I -B - <<'EOF'
import json, csv, numpy as np
B = '/home/thsxw/cl131/formal_s20261006/ledger'
F = '/home/thsxw/cl131/policy_pipeline_v1_0/features'
ev = {r['window_id']: r for r in csv.DictReader(open(F + '/eval_windows.csv', encoding='utf-8'))}
wi = {r['window_id']: r for r in csv.DictReader(open(F + '/windows_index.csv', encoding='utf-8'))}
idx = np.load(F + '/index_oi.npy', mmap_mode='r')
rows = [json.loads(l) for l in open(B + '/LEDGER.jsonl', encoding='utf-8')]
stats = dict(checked=0, cand_sorted=0, slot_sorted=0, oi_match=0, nonrepl=0, nonrepl_with_swaps=0, s0_first=0, del_inc=0)
for r in rows[:: max(1, len(rows) // 60)]:
    z = np.load(B + '/' + r['file'], allow_pickle=False)
    side = json.loads(bytes(z['side_json']).decode())
    k = z['a_type'].astype(int); o = z['o_slot'].astype(int); i = z['i_index'].astype(int)
    e = ev[r['window_id']]
    stats['checked'] += 1
    c = side['cand_ids']
    stats['cand_sorted'] += c == sorted(c, key=lambda s: s.encode('utf-8'))
    stats['s0_first'] += int(k[0] == 0 and (k == 0).sum() == 1)
    d = o[k == 1]
    stats['del_inc'] += bool(np.all(np.diff(d) > 0))
    if e['replaceable'] == '1':
        w = wi[r['window_id']]; a0, n = int(w['row_offset']), int(w['n_rows'])
        ii = np.asarray(idx[a0:a0 + n])
        stats['oi_match'] += bool(np.array_equal(ii[:, 1], o[k == 2]) and np.array_equal(ii[:, 2], i[k == 2]))
    else:
        stats['nonrepl'] += 1
        stats['nonrepl_with_swaps'] += int((k == 2).any())
print(stats)
print('types', sorted({type(x).__name__ for x in side['cand_ids']}), side['cand_ids'][:3], side['slot_ids'][:3])
EOF
