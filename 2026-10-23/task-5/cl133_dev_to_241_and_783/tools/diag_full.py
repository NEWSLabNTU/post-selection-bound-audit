import json, collections, sys
sys.path.insert(0, '/home/thsxw/cl133/code')
import h5py, numpy as np
from cl133_compare import diff_positions, expected_after_ego_pass
D = '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133'
viol = json.load(open('/home/thsxw/cl133/acceptance/a1_violations.json'))['violations']
def prov(p):
    return {(d['scenario_id'], d['center_objects_id']): d for d in map(json.loads, open(p))}
po, pn = prov(D + '/data/h5/dev-v1-autobot-full/provenance.jsonl'), prov(D + '/h5_b1/provenance.jsonl')
added_scenes = {k[0] for k in set(pn) - set(po)}
c = collections.Counter(); fields = collections.Counter(); extra_total = 0
with h5py.File(D + '/data/h5/dev-v1-autobot-full/0.h5', 'r') as fo, h5py.File(D + '/h5_b1/0.h5', 'r') as fn:
    for v in viol:
        k = tuple(v['key'])
        ro = {x: fo[po[k]['group_name']][x][()] for x in fo[po[k]['group_name']].keys()}
        rn = {x: fn[pn[k]['group_name']][x][()] for x in fn[pn[k]['group_name']].keys()}
        act = diff_positions(ro, rn)
        if k[0] in added_scenes and k[1] != 'ego':
            slot = po[k]['slot_object_ids'].index('ego') if 'ego' in po[k]['slot_object_ids'] else None
            exp, _ = expected_after_ego_pass(ro, slot)
        else:
            exp = set()
        extra = act - exp
        extra_total += len(extra)
        for f in {f for f, _ in extra}: fields[f] += 1
        c['ego_record' if k[1] == 'ego' else 'nonego_record'] += 1
        c['in_783_scenes' if k[0] in added_scenes else 'outside_783_scenes'] += 1
        c['expected_all_present'] += exp <= act
print('records', len(viol), dict(c)); print('fields with extra diffs (records):', dict(fields)); print('extra positions total', extra_total)
print('scenes', len({tuple(v['key'])[0] for v in viol}))
