import json, collections, sys
import h5py, numpy as np
D = '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133'
viol = json.load(open('/home/thsxw/cl133/acceptance/a1_violations.json'))['violations']
def prov(p):
    return {(d['scenario_id'], d['center_objects_id']): d['group_name'] for d in map(json.loads, open(p))}
po, pn = prov(D + '/data/h5/dev-v1-autobot-full/provenance.jsonl'), prov(D + '/h5_b1/provenance.jsonl')
c = collections.Counter()
with h5py.File(D + '/data/h5/dev-v1-autobot-full/0.h5', 'r') as fo, h5py.File(D + '/h5_b1/0.h5', 'r') as fn:
    for v in viol:
        k = tuple(v['key'])
        a = fo[po[k]]['map_polylines'][()]; b = fn[pn[k]]['map_polylines'][()]
        ma = fo[po[k]]['map_polylines_mask'][()]; mb = fn[pn[k]]['map_polylines_mask'][()]
        ca = fo[po[k]]['map_polylines_center'][()]; cb = fn[pn[k]]['map_polylines_center'][()]
        rows = sorted(set(i[0] for f, i in v['unexpected']))
        geo_same = np.array_equal(a[..., :15], b[..., :15]) and np.array_equal(a[..., 17:], b[..., 17:])
        c['geometry_and_other_channels_identical'] += geo_same
        c['mask_identical'] += np.array_equal(ma, mb)
        c['center_identical'] += np.array_equal(ca, cb)
        # whole polylines as multisets: same set of polylines, only order differs?
        ka = sorted(x.tobytes() for x in a); kb = sorted(x.tobytes() for x in b)
        c['same_polyline_multiset'] += ka == kb
        # every differing polyline has a twin in the same record with identical channels 0:15 (geometry) and swapped type
        twin = True
        for r in rows:
            g = a[r, :, :15]
            peers = [q for q in range(a.shape[0]) if q != r and np.array_equal(a[q, :, :15], g)]
            twin &= len(peers) > 0
        c['every_diff_polyline_has_geometric_twin'] += twin
        c['n'] += 1
        c['types_only_6_7'] += all(f == 'map_polylines' and i[2] in (15, 16) for f, i in v['unexpected'])
print(dict(c))
