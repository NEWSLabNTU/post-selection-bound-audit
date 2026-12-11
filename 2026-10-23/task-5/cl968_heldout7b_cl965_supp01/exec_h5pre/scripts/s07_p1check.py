"""CL968 supplement 07 acceptance check P1: the new H5 holds ego records for exactly the 55 anchors of the list.
usage: python -I -B s07_p1check.py ROWS.json NEW_H5 NEW_PROV [SCENES_DIR]
Keys derived from the list: (start_token, 'ego') per row ('ego' = the scene's sdc_id in the nuPlan conversion; with
SCENES_DIR given, every scenarios/*.pkl is opened and the count of metadata.sdc_id == 'ego' and metadata.scenario_id
== a list start_token is printed as a premise line).
Ego records of the new H5: groups whose own center_objects_id dataset is 'ego', keyed by their scenario_id dataset.
PASS iff the multiset of those keys has no duplicate and its set equals the list's key set, the list has no duplicate
start_token, and the provenance file names the same ego keys. Must fail when the list holds one extra row.
Prints counts and the verdict; identities only for mismatches (at most 10 scene tokens), never a recording name.
"""
import collections, glob, json, os, pickle, sys

import h5py

rows_p, h5_p, prov_p = sys.argv[1:4]
scenes = sys.argv[4] if len(sys.argv) > 4 else None
EGO = 'ego'
rows = json.load(open(rows_p, encoding='utf-8'))['rows']
tok = [r['start_token'] for r in rows]
L = collections.Counter((t, EGO) for t in tok)
print('list rows %d; distinct start_token %d' % (len(tok), len(set(tok))))


def gid(v):
    return v.decode() if isinstance(v, bytes) else str(v)


H = collections.Counter()
n_groups = 0
with h5py.File(h5_p, 'r') as f:
    for name in f.keys():
        n_groups += 1
        cid = gid(f[name]['center_objects_id'][()])
        if cid == EGO:
            H[(gid(f[name]['scenario_id'][()]), cid)] += 1
P = collections.Counter()
for line in open(prov_p, encoding='utf-8'):
    d = json.loads(line)
    if d['center_objects_id'] == EGO:
        P[(d['scenario_id'], d['center_objects_id'])] += 1
dupH = sum(1 for v in H.values() if v > 1)
miss, extra = sorted(set(L) - set(H)), sorted(set(H) - set(L))
print('new H5 groups %d; ego records %d (distinct %d, duplicated keys %d)' % (n_groups, sum(H.values()), len(H), dupH))
print('list keys without an ego record %d %s; ego records not in the list %d %s'
      % (len(miss), [m[0] for m in miss[:10]], len(extra), [e[0] for e in extra[:10]]))
print('provenance ego keys %d; equal to H5 ego keys: %s' % (sum(P.values()), P == H))
if scenes:
    c = collections.Counter()
    for p in sorted(glob.glob(os.path.join(scenes, 'scenarios', '*.pkl'))):
        with open(p, 'rb') as fh:
            m = pickle.load(fh)['metadata']
        c['scenes'] += 1
        c['sdc_id_is_ego'] += m['sdc_id'] == EGO
        c['scenario_id_in_list'] += str(m['scenario_id']) in set(tok)
    print('premise: scenes %d; metadata.sdc_id == ego %d; metadata.scenario_id in list %d'
          % (c['scenes'], c['sdc_id_is_ego'], c['scenario_id_in_list']))
ok = (len(tok) == len(set(tok)) and dupH == 0 and set(H) == set(L) and P == H)
print('P1 VERDICT: %s' % ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)
