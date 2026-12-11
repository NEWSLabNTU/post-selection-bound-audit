set -u
# CL829 WOMD label-free throughput, prep probe 04 (read-only, CPU, first 6 windows in the
# cache's registered order): MTR eval_history_map record schema, identity fields, and whether
# every occupied MTR native row equals exactly one row of the label-free cache universe
# (slot rows + candidate rows) bit for bit, which would give the physical identity of each
# MTR slot and the MTR outside candidates. Prints counts and identities, no array values.
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free --format=csv,noheader,nounits
date -Iseconds
cd /home/thsxw
CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c 3 /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B - <<'CL829_WOMD_PROBE04'
import json
import h5py
import numpy as np
from pathlib import Path
FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
cache = Path('/mnt/evo/thsxw/womd_eval/formal_v1/cache')
rows = [json.loads(line) for line in (cache / 'WINDOWS.jsonl').read_bytes().splitlines()]
h5 = h5py.File('/home/thsxw/cl722_supp06_20261129/eval_history_map/0.h5', 'r')
print('H5_KEYS', len(h5.keys()))
for r in rows[:6]:
    wid = r['window_id']
    g = h5[wid]
    if r is rows[0]:
        for k in sorted(g.keys()):
            d = g[k]
            print('H5_FIELD', k, d.dtype.str, list(d.shape))
    ident = {k: (g[k][()].decode() if isinstance(g[k][()], bytes) else g[k][()].tolist()) for k in ('center_objects_id', 'center_objects_type', 'dataset_name', 'track_index_to_predict', 'scenario_id')}
    meta = json.loads((cache / r['meta_file']).read_bytes())
    z = np.load(cache / r['npz_file'], allow_pickle=False)
    uni = {f: np.concatenate([z['s0_' + f], z['cand_' + f]]) for f in FIELDS}
    ids = list(meta['slot_ids']) + list(meta['cand_ids'])
    mtr = {f: g[f][()] for f in FIELDS}
    occupied = mtr['obj_trajs_mask'].any(axis=1)
    nv = int(occupied.sum())
    first_empty = int(np.argmin(occupied)) if not occupied.all() else 32
    tail_zero = all(not np.any(mtr[f][nv:]) for f in FIELDS)
    matches = []
    for j in range(32):
        hits = [k for k in range(len(ids)) if all(mtr[f][j].dtype == uni[f][k].dtype and mtr[f][j].tobytes() == uni[f][k].tobytes() for f in FIELDS)]
        matches.append(hits)
    unique = [h[0] for h in matches[:nv] if len(h) == 1]
    zero = sum(1 for h in matches[:nv] if not h)
    multi = sum(1 for h in matches[:nv] if len(h) > 1)
    mtr_ids = [ids[h[0]] for h in matches[:nv] if len(h) == 1]
    rest = [x for x in ids if x not in set(mtr_ids)]
    print('WIN', wid, json.dumps(ident), 'N_w', meta['N_w'], 'L_w', meta['L_w'], 'n_occ', meta['n_occ'],
          'mtr_n_valid', nv, 'occupied_prefix', first_empty == nv, 'tail_zero', tail_zero,
          'unique', len(unique), 'zero', zero, 'multi', multi,
          'slot0_is_cache_slot0', bool(matches[0] == [0]), 'target_is_slot0', ident['center_objects_id'] == meta['slot_ids'][0] if isinstance(ident['center_objects_id'], str) else None)
    print('ORDER', wid, 'mtr_index_in_cache_universe', json.dumps([h[0] if len(h) == 1 else None for h in matches[:nv]]))
    print('CAND', wid, 'n_rest', len(rest), 'rest_is_cache_order_suffix', rest == [x for x in ids if x in set(rest)], 'expected_L_mtr', max(0, meta['N_w'] - 31))
h5.close()
CL829_WOMD_PROBE04
echo PROBE04_END
