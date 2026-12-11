set -u
# CL829 WOMD label-free throughput prep, probe 05 (read-only, CPU): why 796 windows failed the builder's identity check
# 'cache universe identities are not unique strings matching the rows' in inputs_r1 (build #6140, receipt in #6141).
# Reads this task's own POPULATION.jsonl / SELECTION.json, the label-free cache meta and npz masks of the failed windows,
# and eval_history_map 0.h5 masks. Prints counts, identity types, lengths and occupancy only (no array values). No writes.
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free --format=csv,noheader,nounits
date -Iseconds
cd /home/thsxw/mtr_formal_241/throughput06_20261206 || { echo "STOP: task root absent"; exit 0; }
CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c 3 /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B - <<'CL829_WOMD_PROBE05'
import collections
import json
from pathlib import Path
import h5py
import numpy as np
cache = Path('/mnt/evo/thsxw/womd_eval/formal_v1/cache')
rows = {}
for line in (cache / 'WINDOWS.jsonl').read_bytes().splitlines():
    r = json.loads(line)
    rows[r['window_id']] = r
pop = [json.loads(line) for line in Path('inputs_r1/POPULATION.jsonl').read_bytes().splitlines()]
sel = json.loads(Path('inputs_r1/SELECTION.json').read_bytes())
failed = [p for p in pop if 'failure' in p]
ok = [p for p in pop if 'failure' not in p]
print('POP', len(pop), 'OK', len(ok), 'FAILED', len(failed), 'REASONS', json.dumps(collections.Counter(p['failure'] for p in failed)))
print('SKIPPED_IN_PREFIX', len(sel['skipped_in_prefix']), 'PREFIX_WINDOWS', sel['prefix_windows'], 'PREFIX_ACTIONS', sel['prefix_actions'])
hist = lambda vals: json.dumps(sorted(collections.Counter(vals).items()))
print('FAILED_N_W', hist(p.get('N_w') for p in failed))
print('OK_N_W_RANGE', min(p['N_w'] for p in ok), max(p['N_w'] for p in ok))
print('FAILED_N_OCC', hist(p.get('n_occ') for p in failed))
print('OK_N_OCC', hist(p['n_occ'] for p in ok))
print('FAILED_L_W', hist(p.get('L_w') for p in failed))
h5 = h5py.File('/home/thsxw/cl722_supp06_20261129/eval_history_map/0.h5', 'r')
kinds = collections.Counter()
shown = 0
for p in failed:
    wid = p['window_id']
    r = rows[wid]
    meta = json.loads((cache / r['meta_file']).read_bytes())
    with np.load(cache / r['npz_file'], allow_pickle=False) as z:
        s0_occ = z['s0_obj_trajs_mask'].any(axis=1)
        c_occ = z['cand_obj_trajs_mask'].any(axis=1)
    occ = np.concatenate([s0_occ, c_occ])
    slot_ids, cand_ids = list(meta['slot_ids']), list(meta['cand_ids'])
    ids = slot_ids + cand_ids
    nonstr = [j for j, x in enumerate(ids) if not isinstance(x, str)]
    counts = collections.Counter(x for x in ids if isinstance(x, str))
    dup = [j for j, x in enumerate(ids) if isinstance(x, str) and counts[x] > 1]
    mtr_nv = int(h5[wid]['obj_trajs_mask'][()].any(axis=1).sum())
    s0_prefix = bool((s0_occ[:int(s0_occ.sum())]).all())
    key = {'len_ids_eq_rows': len(ids) == len(occ), 'n_slot_ids': len(slot_ids), 'n_s0_rows': len(s0_occ),
           'n_cand_ids': len(cand_ids), 'n_cand_rows': len(c_occ), 'nonstr_values': sorted(set(repr(ids[j])[:16] for j in nonstr)),
           'n_nonstr': len(nonstr), 'n_dup_rows': len(dup), 'dup_values_sample': sorted(set(repr(ids[j])[:16] for j in dup))[:3],
           'nonstr_dup_rows_all_unoccupied': all(not occ[j] for j in nonstr + dup),
           'occupied_rows': int(occ.sum()), 'occupied_s0': int(s0_occ.sum()), 's0_occupancy_is_prefix': s0_prefix,
           'mtr_nv': mtr_nv, 'mtr_nv_eq_occupied': mtr_nv == int(occ.sum()), 'N_w_plus_1_eq_occupied': meta['N_w'] + 1 == int(occ.sum())}
    if shown < 5:
        print('WIN', wid, 'N_w', meta['N_w'], 'L_w', meta['L_w'], 'n_occ', meta['n_occ'], json.dumps(key))
        shown += 1
    agg = {'len_ids_eq_rows': key['len_ids_eq_rows'], 'slot_len_eq': len(slot_ids) == len(s0_occ),
           'cand_len_eq': len(cand_ids) == len(c_occ), 'nonstr_values': key['nonstr_values'], 'has_dup': bool(dup),
           'nonstr_dup_rows_all_unoccupied': key['nonstr_dup_rows_all_unoccupied'],
           's0_occupancy_is_prefix': s0_prefix, 'cand_all_occupied': bool(c_occ.all()),
           'mtr_nv_eq_occupied': key['mtr_nv_eq_occupied'], 'N_w_plus_1_eq_occupied': key['N_w_plus_1_eq_occupied'],
           'n_s0_rows': len(s0_occ), 'occupied_s0_lt_rows': int(s0_occ.sum()) < len(s0_occ)}
    kinds[json.dumps(agg, sort_keys=True)] += 1
for k, n in kinds.most_common():
    print('KIND', n, k)
h5.close()
CL829_WOMD_PROBE05
echo PROBE05_END
