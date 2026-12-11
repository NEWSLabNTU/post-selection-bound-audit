"""CL133: list of the 403 records whose map_polylines differ old-vs-new only by the order of distance-tied polylines.
Per record: identity, scene, old/new group, and the ruling's criterion (same polyline multiset; mask and center
element-wise equal; no other field differs beyond the option-A rule).  Input fields only; no future values output."""
import csv, json, sys
sys.path.insert(0, '/home/thsxw/cl133/code')
import h5py, numpy as np
from cl133_compare import diff_positions, expected_after_ego_pass
D = '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133'
viol = json.load(open('/home/thsxw/cl133/acceptance/a1_violations.json'))['violations']
man = {r['scenario_id']: r for r in json.load(open(D + '/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json'))['scenes']}
def prov(p):
    return {(d['scenario_id'], d['center_objects_id']): d for d in map(json.loads, open(p))}
po, pn = prov(D + '/data/h5/dev-v1-autobot-full/provenance.jsonl'), prov(D + '/h5_b1/provenance.jsonl')
added_scenes = {k[0] for k in set(pn) - set(po)}
rows = []
with h5py.File(D + '/data/h5/dev-v1-autobot-full/0.h5', 'r') as fo, h5py.File(D + '/h5_b1/0.h5', 'r') as fn:
    for v in sorted(viol, key=lambda v: tuple(v['key'])):
        k = tuple(v['key'])
        go, gn = fo[po[k]['group_name']], fn[pn[k]['group_name']]
        ro = {x: go[x][()] for x in go.keys()}; rn = {x: gn[x][()] for x in gn.keys()}
        if k[0] in added_scenes and k[1] != 'ego':
            slot = po[k]['slot_object_ids'].index('ego') if 'ego' in po[k]['slot_object_ids'] else None
            exp, _ = expected_after_ego_pass(ro, slot)
        else:
            exp = set()
        extra = diff_positions(ro, rn) - exp
        a, b = ro['map_polylines'], rn['map_polylines']
        rows.append({'scenario_id': k[0], 'center_objects_id': k[1], 'is_ego': k[1] == 'ego',
                     'recording_id': man[k[0]]['recording_id'], 'actual_anchor_timestamp_us': man[k[0]]['actual_anchor_timestamp_us'],
                     'in_783_scenes': k[0] in added_scenes,
                     'old_group_name': po[k]['group_name'], 'new_group_name': pn[k]['group_name'],
                     'extra_diff_positions': len(extra),
                     'extra_only_in_map_polylines': all(f == 'map_polylines' for f, _ in extra),
                     'polyline_multiset_equal': sorted(x.tobytes() for x in a) == sorted(x.tobytes() for x in b),
                     'map_polylines_mask_equal': bool(np.array_equal(ro['map_polylines_mask'], rn['map_polylines_mask'])),
                     'map_polylines_center_equal': bool(np.array_equal(ro['map_polylines_center'], rn['map_polylines_center']))})
w = csv.DictWriter(sys.stdout, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
