# CL225 read-only, label-free statistics on 241.  Writes no file (python -I -B, stdin script, stdout only).
# Reads: provenance.jsonl, cache_v2 HEADER/WINDOWS/meta json (no npz), H5 whitelisted pre-anchor fields only
# (obj_trajs_mask, center_objects_world, center_objects_type, center_objects_id, scenario_id via cl131 H5InputSource,
# which refuses every non-whitelisted field).  No truth field, no check_split, no confirmation/sealed path.
nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,process_name,used_memory --format=csv,noheader
date -Iseconds
df -B1 /home /mnt/evo 2>/dev/null
D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1; C7=/home/thsxw/cl131/formal_s20261007
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
sha256sum $D/provenance.jsonl $C7/cache_v2/HEADER.json $C7/cache_v2/WINDOWS.jsonl
du -sb $C7/cache_v2 $C7/ledger /home/thsxw/cl131/formal_s20261008/ledger 2>/dev/null
CUDA_VISIBLE_DEVICES= nice -n 19 $PY -I -B - <<'PY'
import sys, json, hashlib, collections
sys.path.insert(0, '/home/thsxw/cl131/formal_s20261007/code')
import numpy as np
from cl131 import cache_build as CB
from cl131.common import read_jsonl, K, CUR
C = '/home/thsxw/cl131/formal_s20261007/cache_v2'
H5 = '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5'
PROV = '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/provenance.jsonl'
out = {}
prov = read_jsonl(PROV)
out['prov_lines'] = len(prov)
out['prov_keys'] = sorted(prov[0].keys())
by_scen = collections.defaultdict(list)
for p in prov:
    by_scen[str(p['scenario_id'])].append(p)
hdr, rows = CB.cache_index(C)
metas = {}
for wid, row in rows.items():
    m, _ = CB.load_window(C, dict(row, npz_file=None))
    metas[wid] = m
out['windows'] = len(metas)
src = CB.H5InputSource(H5)
FIELDS = ('obj_trajs_mask', 'center_objects_world', 'center_objects_type', 'center_objects_id', 'scenario_id')
def q(v):
    v = np.asarray(v, dtype=np.float64)
    if not len(v):
        return None
    return {'n': int(len(v)), 'min': float(v.min()), 'q25': float(np.quantile(v, .25)), 'median': float(np.median(v)),
            'mean': float(v.mean()), 'q75': float(np.quantile(v, .75)), 'max': float(v.max())}
def sh(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()
kw, chk = [], collections.Counter()
recs = []          # per non-ego candidate centre
win = {}
for wid in sorted(metas):
    m = metas[wid]
    sdc = str(m['sdc_id']); scen = str(m['scenario_id'])
    lines = by_scen.get(scen, [])
    ego_l = [p for p in lines if str(p['center_objects_id']) == sdc]
    non = [p for p in lines if str(p['center_objects_id']) != sdc]
    chk['ego_line_count_%d' % len(ego_l)] += 1
    kw.append(len(non))
    eh = src.read(ego_l[0]['group_name'], FIELDS)
    ew = np.asarray(eh['center_objects_world'], dtype=np.float64).reshape(-1)
    s0ids = [x for x in m['slot_ids'] if x is not None]
    nv_ego = len(s0ids)
    ids_seen = set()
    cl = []
    for p in non:
        cid = str(p['center_objects_id'])
        if cid in ids_seen:
            chk['dup_centre_in_scene'] += 1
        ids_seen.add(cid)
        slots = [None if x is None else str(x) for x in p['slot_object_ids']]
        nvs = int(p['n_valid_slots'])
        chk['slot0_is_centre' if slots[0] == cid else 'slot0_not_centre'] += 1
        chk['n_valid_equal_ego' if nvs == nv_ego else 'n_valid_differs_ego'] += 1
        chk['sdc_in_centre_slots' if sdc in slots else 'sdc_not_in_centre_slots'] += 1
        where = 'ego_S0' if cid in s0ids[1:] else ('ego_cand' if cid in m['cand_ids'] else 'neither')
        chk['centre_in_' + where] += 1
        h = src.read(p['group_name'], FIELDS)
        if str(h['center_objects_id']) != cid or str(h['scenario_id']) != scen:
            chk['h5_identity_mismatch'] += 1
        typ = int(np.asarray(h['center_objects_type']).reshape(()))
        mask0 = np.asarray(h['obj_trajs_mask'])[0].astype(bool)
        w = np.asarray(h['center_objects_world'], dtype=np.float64).reshape(-1)
        rec = {'wid': wid, 'cid': cid, 'type': typ, 'hist': int(mask0.sum()), 'anchor_valid': bool(mask0[CUR]),
               'speed': float(np.hypot(w[7], w[8])), 'dist_ego': float(np.hypot(w[0] - ew[0], w[1] - ew[1])),
               'in_ego_s0': where == 'ego_S0', 'world_valid': float(w[9])}
        cl.append(rec); recs.append(rec)
    win[wid] = {'k': len(non), 'cands': cl, 'n_occ': int(m['n_occ']), 'L': int(m['L_w']), 'N': int(m['N_w']),
                'day': m['vehicle_day'], 'rec': m['recording_id']}
src.close()
kw = np.array(kw)
out['checks'] = dict(chk)
out['k_per_window'] = {'zero': int((kw == 0).sum()), 'one': int((kw == 1).sum()), 'dist': q(kw),
                       'hist': {str(k): int(v) for k, v in sorted(collections.Counter(kw.tolist()).items())},
                       'sum': int(kw.sum())}
out['centre_type'] = dict(collections.Counter(r['type'] for r in recs))
out['centre_hist_frames'] = {str(k): v for k, v in sorted(collections.Counter(r['hist'] for r in recs).items())}
out['centre_anchor_valid'] = dict(collections.Counter(str(r['anchor_valid']) for r in recs))
out['centre_speed_mps'] = q([r['speed'] for r in recs])
out['centre_dist_ego_m'] = q([r['dist_ego'] for r in recs])
out['centre_in_ego_s0_share'] = float(np.mean([r['in_ego_s0'] for r in recs]))
# action counts: per window 1 + n_occ + K*L (ego values; n_valid equality checked above)
def acts(w): return 1 + w['n_occ'] + K * w['L']
out['ego_actions_all'] = int(sum(acts(w) for w in win.values()))
out['nonego_actions_one_centre'] = int(sum(acts(w) for w in win.values() if w['k'] >= 1))
out['L_dist_windows_with_centre'] = q([w['L'] for w in win.values() if w['k'] >= 1])
out['L0_windows_with_centre'] = int(sum(1 for w in win.values() if w['k'] >= 1 and w['L'] == 0))
# candidate deterministic rules (label-free); report coverage and properties of the picked centre only
def pick(rule, w):
    c = w['cands']
    if rule == 'R1_sha_min':
        c2 = c
        key = lambda r: (sh('cl225|' + r['wid'] + '|' + r['cid']), r['cid'].encode())
    elif rule == 'R2_nearest_ego':
        c2 = c
        key = lambda r: (r['dist_ego'], r['cid'].encode())
    elif rule == 'R3_sha_min_full_hist':
        c2 = [r for r in c if r['hist'] == 21]
        key = lambda r: (sh('cl225|' + r['wid'] + '|' + r['cid']), r['cid'].encode())
    elif rule == 'R4_sha_min_not_in_ego_s0':
        c2 = [r for r in c if not r['in_ego_s0']]
        key = lambda r: (sh('cl225|' + r['wid'] + '|' + r['cid']), r['cid'].encode())
    if not c2:
        return None
    return min(c2, key=key)
rules = {}
for rule in ('R1_sha_min', 'R2_nearest_ego', 'R3_sha_min_full_hist', 'R4_sha_min_not_in_ego_s0'):
    picks = [(w, pick(rule, w)) for w in win.values()]
    got = [(w, p) for w, p in picks if p is not None]
    ties = 0
    if rule == 'R2_nearest_ego':
        for w, p in got:
            ties += int(sum(1 for r in w['cands'] if r['dist_ego'] == p['dist_ego']) > 1)
    rules[rule] = {'windows_with_pick': len(got), 'windows_without': len(picks) - len(got),
                   'days_with_pick': len({w['day'] for w, _ in got}), 'recordings_with_pick': len({w['rec'] for w, _ in got}),
                   'actions': int(sum(acts(w) for w, _ in got)), 'L_dist': q([w['L'] for w, _ in got]),
                   'picked_dist_ego_m': q([p['dist_ego'] for _, p in got]), 'picked_speed_mps': q([p['speed'] for _, p in got]),
                   'picked_hist21_share': float(np.mean([p['hist'] == 21 for _, p in got])) if got else None,
                   'picked_in_ego_s0_share': float(np.mean([p['in_ego_s0'] for _, p in got])) if got else None,
                   'exact_distance_ties': ties}
out['rules'] = rules
days_all = {w['day'] for w in win.values()}
out['days_total'] = len(days_all)
out['days_lost_if_k0_dropped'] = sorted(days_all - {w['day'] for w in win.values() if w['k'] >= 1})
out['h5_fields_opened'] = sorted({f for _, f in src.opened})
print(json.dumps(out, indent=1, sort_keys=True))
PY
echo === end
