"""CL968 supplement 07, read-only diagnosis of the records s07_compare.py left unclassified (no rerun, no new build).
usage: python -I -B s07_slotdiag.py --compare-json run/compare.json --new-h5 H5 --new-prov JSONL --dev-h5 H5
                                    --dev-prov JSONL --out-json OUT
For every record in compare.json unclassified_record_ids_first50, from provenance slot_object_ids and the two records:
  n_valid_slots dev / new; slot positions whose object id differs; whether the valid id sets are equal; ids only in dev /
  only in new;
  obj_trajs_mask[slot, -1] (validity at the last history frame) at the differing slots, dev and new: the writer gives
  every object invalid at that frame distance 1e10 before the argsort (base_dataset_provenance_cl133.py lines 627-630),
  so a differing slot whose object is invalid there in both records sits in a distance tie;
  whether every slot valid at the last history frame holds the same id in dev and new;
  for every id present in both, whether its slot rows are element-wise equal (NaN == NaN) in obj_trajs, obj_trajs_mask,
  obj_trajs_pos, obj_trajs_last_pos, obj_trajs_future_state, obj_trajs_future_mask (per field: objects not equal);
  whether every other field of the record is equal.
Prints and stores booleans, counts, slot indices and record identities only; never a value. Writes only OUT.
"""
import argparse, collections, json, os, sys

import h5py
import numpy as np

ap = argparse.ArgumentParser()
for a in ('--compare-json', '--new-h5', '--new-prov', '--dev-h5', '--dev-prov', '--out-json'):
    ap.add_argument(a, required=True)
A = ap.parse_args()
if os.path.lexists(A.out_json):
    print('STOP: output exists'); sys.exit(2)
SLOT_FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos', 'obj_trajs_future_state',
               'obj_trajs_future_mask')
keys = [tuple(k) for k in json.load(open(A.compare_json, encoding='utf-8'))['unclassified_record_ids_first50']]
want = set(keys)


def prov(p):
    out = {}
    for line in open(p, encoding='utf-8'):
        d = json.loads(line)
        k = (d['scenario_id'], d['center_objects_id'])
        if k in want:
            out[k] = d
    return out


def eq(a, b):
    a, b = np.asarray(a), np.asarray(b)
    if a.shape != b.shape or a.dtype != b.dtype:
        return False
    if a.dtype.kind == 'f':
        return bool(np.all((a == b) | (np.isnan(a) & np.isnan(b))))
    return bool(np.all(a == b))


pd_, pn = prov(A.dev_prov), prov(A.new_prov)
rows, tot = [], collections.Counter()
with h5py.File(A.dev_h5, 'r') as fd, h5py.File(A.new_h5, 'r') as fn:
    for k in keys:
        d, n = pd_[k], pn[k]
        rd = {x: fd[d['group_name']][x][()] for x in fd[d['group_name']].keys()}
        rn = {x: fn[n['group_name']][x][()] for x in fn[n['group_name']].keys()}
        di, ni = d['slot_object_ids'], n['slot_object_ids']
        nv_d, nv_n = d['n_valid_slots'], n['n_valid_slots']
        diff_slots = [i for i in range(len(di)) if di[i] != ni[i]]
        lv_d, lv_n = rd['obj_trajs_mask'][:, -1].astype(bool), rn['obj_trajs_mask'][:, -1].astype(bool)
        vd, vn = set(di[:nv_d]), set(ni[:nv_n])
        both = sorted(vd & vn)
        per_field = collections.Counter()
        obj_all_equal = 0
        for oid in both:
            i, j = di.index(oid), ni.index(oid)
            ok = True
            for f in SLOT_FIELDS:
                if f not in rd or f not in rn:
                    per_field[f + ' (field absent)'] += 1
                    ok = False
                elif not eq(rd[f][i], rn[f][j]):
                    per_field[f] += 1
                    ok = False
            obj_all_equal += ok
        others = sorted(f for f in set(rd) | set(rn) if f not in SLOT_FIELDS and (f not in rd or f not in rn or not eq(rd[f], rn[f])))
        r = {'key': list(k), 'n_valid_slots_dev': nv_d, 'n_valid_slots_new': nv_n,
             'differing_slots': diff_slots, 'n_differing_slots': len(diff_slots),
             'valid_id_sets_equal': vd == vn, 'ids_only_in_dev': len(vd - vn), 'ids_only_in_new': len(vn - vd),
             'differing_slots_invalid_at_last_history_frame_dev': all(not lv_d[i] for i in diff_slots),
             'differing_slots_invalid_at_last_history_frame_new': all(not lv_n[i] for i in diff_slots),
             'slots_valid_at_last_frame_dev': int(lv_d[:nv_d].sum()), 'slots_valid_at_last_frame_new': int(lv_n[:nv_n].sum()),
             'valid_at_last_frame_slots_same_ids': all(di[i] == ni[i] for i in range(len(di)) if lv_d[i] or lv_n[i]),
             'common_ids': len(both), 'common_ids_rows_all_equal': obj_all_equal,
             'common_ids_rows_not_equal_by_field': dict(per_field), 'other_fields_differing': others}
        rows.append(r)
        tot['records'] += 1
        tot['valid_id_sets_equal'] += r['valid_id_sets_equal']
        tot['differing_slots_all_invalid_at_last_frame_both'] += (r['differing_slots_invalid_at_last_history_frame_dev']
                                                                 and r['differing_slots_invalid_at_last_history_frame_new'])
        tot['valid_at_last_frame_slots_same_ids'] += r['valid_at_last_frame_slots_same_ids']
        tot['common_ids_rows_all_equal_records'] += obj_all_equal == len(both)
        tot['no_other_field_differs'] += not others
        print(json.dumps(r, sort_keys=True))
res = {'schema': 'cl968-s07-slotdiag-v1', 'totals': dict(tot), 'records': rows}
with open(A.out_json, 'x', encoding='utf-8') as f:
    json.dump(res, f, indent=1)
print('TOTALS %s' % json.dumps(dict(tot), sort_keys=True))
