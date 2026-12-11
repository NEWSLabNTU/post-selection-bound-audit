"""CL968 supplement 07 item 4 and acceptance check P3: compare the rehearsal H5 with the matching records of the current
dev H5, by the CL133 method (record identity = (scenario_id, center_objects_id) from provenance; element positions from
cl133_compare.diff_positions, loaded from the CL133 file and digest-checked).
usage: python -I -B s07_compare.py --rows ROWS.json --new-h5 H5 --new-prov JSONL --dev-h5 H5 --dev-h5-sha SHA
                                   --dev-prov JSONL --cmp-module cl133_compare.py --cmp-module-sha SHA --out-json OUT
                                   [--p3-stub-always-same]   (local rehearsal only: replaces the comparison by one
                                                              that always returns 'no difference'; P3 must then FAIL)
Scope: dev records whose scenario_id is one of the rows' start_token (the 55 anchors), against every new record.
Reports:
  missing (dev scope records absent from new), extra (new records absent from dev scope), duplicate identities in either;
  provenance identity / input fields (scenario_id, center_objects_id, n_valid_slots, slot_object_ids) differing;
  differing element positions, classified per record:
    class 1 (REPORT_CL133 section 4, option A): positions inside the cells expected_after_ego_pass names for a non-ego
      record whose slots hold the ego, where the new record holds the native ego-pass value;
    class 2 (REPORT_CL133 line 142, section 5): the remaining positions are all in map_polylines and the record's
      polyline multiset is equal, map_polylines_mask and map_polylines_center element-wise equal;
    unclassified: everything else, reported by field path with position and record counts (record identities, at most 50).
P3 control (run every time, before the main loop): a dev record compared with itself (read twice) must be SAME; a dev
  record compared with a new record of another scene must be DIFFERENT with at least one field path.
Never prints or stores a tensor value, trajectory or error; no metric. Exit 0 = no unclassified difference and P3 PASS;
1 = unclassified differences (STOP: report, do not rerun with changed parameters); 2 = input / binding failure.
"""
import argparse, collections, hashlib, importlib.util, json, os, sys, time

import h5py
import numpy as np

ap = argparse.ArgumentParser()
for a in ('--rows', '--new-h5', '--new-prov', '--dev-h5', '--dev-h5-sha', '--dev-prov', '--cmp-module', '--cmp-module-sha',
          '--out-json'):
    ap.add_argument(a, required=True)
ap.add_argument('--p3-stub-always-same', action='store_true')
A = ap.parse_args()
EGO = 'ego'
t0 = time.time()


def stop(msg):
    print('STOP:', msg, flush=True); sys.exit(2)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


if os.path.lexists(A.out_json):
    stop('output exists')
got = sha(A.cmp_module)
print('cl133_compare.py sha256 %s %s' % (got, 'match' if got == A.cmp_module_sha else 'MISMATCH'), flush=True)
if got != A.cmp_module_sha:
    stop('comparison module digest')
spec = importlib.util.spec_from_file_location('cl133_compare', A.cmp_module)
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
diff_positions = (lambda a, b: set()) if A.p3_stub_always_same else C.diff_positions
if A.p3_stub_always_same:
    print('REHEARSAL STUB: comparison always returns no difference', flush=True)

got = sha(A.dev_h5)
print('dev H5 sha256 %s %s (%.0f s)' % (got, 'match' if got == A.dev_h5_sha else 'MISMATCH', time.time() - t0), flush=True)
if got != A.dev_h5_sha:
    stop('dev H5 digest')
print('dev provenance sha256 %s' % sha(A.dev_prov), flush=True)
print('new H5 sha256 %s; new provenance sha256 %s' % (sha(A.new_h5), sha(A.new_prov)), flush=True)

scope = {r['start_token'] for r in json.load(open(A.rows, encoding='utf-8'))['rows']}


def read_prov(p, keep):
    out, dup = {}, 0
    for line in open(p, encoding='utf-8'):
        d = json.loads(line)
        if not keep(d['scenario_id']):
            continue
        k = (d['scenario_id'], d['center_objects_id'])
        if k in out:
            dup += 1
            continue
        out[k] = d
    return out, dup


dev_p, dev_dup = read_prov(A.dev_prov, lambda s: s in scope)
new_p, new_dup = read_prov(A.new_prov, lambda s: True)
res = collections.OrderedDict(schema='cl968-s07-compare-v1', scope_scenes=len(scope),
                              dev_scope_records=len(dev_p), new_records=len(new_p),
                              dev_scope_duplicate_identities=dev_dup, new_duplicate_identities=new_dup)
res['dev_scope_scenes_with_records'] = len({k[0] for k in dev_p})
res['new_records_outside_scope_scenes'] = sum(1 for k in new_p if k[0] not in scope)
missing, extra = sorted(set(dev_p) - set(new_p)), sorted(set(new_p) - set(dev_p))
res['missing_in_new'], res['extra_in_new'] = len(missing), len(extra)
res['ego_records_dev_scope'] = sum(1 for k in dev_p if k[1] == EGO)
res['ego_records_new'] = sum(1 for k in new_p if k[1] == EGO)


def load(f, name):
    g = f[name]
    return {k: g[k][()] for k in g.keys()}


def gid(v):
    return v.decode() if isinstance(v, bytes) else str(v)


with h5py.File(A.dev_h5, 'r') as fd, h5py.File(A.new_h5, 'r') as fn:
    res['new_h5_groups_equal_provenance_groups'] = set(fn.keys()) == {d['group_name'] for d in new_p.values()}
    res['dev_scope_groups_present'] = all(d['group_name'] in fd for d in dev_p.values())
    # identity inside the groups (scenario_id / center_objects_id datasets) against provenance
    res['new_group_identity_matches_provenance'] = sum(
        (gid(fn[d['group_name']]['scenario_id'][()]), gid(fn[d['group_name']]['center_objects_id'][()])) == k
        for k, d in new_p.items())
    common = sorted(set(dev_p) & set(new_p))
    # ---- P3 control
    p3 = collections.OrderedDict()
    if len(common) >= 2:
        k1 = common[0]
        k2 = next((k for k in common if k[0] != k1[0]), common[1])
        a1, a2 = load(fd, dev_p[k1]['group_name']), load(fd, dev_p[k1]['group_name'])
        same = diff_positions(a1, a2)
        b = load(fn, new_p[k2]['group_name'])
        dif = diff_positions(a1, b)
        fields = sorted({f for f, _ in dif})
        p3.update(same_pair_result='SAME' if not same else 'DIFFERENT', same_pair_positions=len(same),
                  mismatched_pair_result='DIFFERENT' if dif else 'SAME', mismatched_pair_positions=len(dif),
                  mismatched_pair_field_paths=fields[:12], mismatched_pair_field_count=len(fields),
                  same_pair=list(k1), mismatched_pair=[list(k1), list(k2)])
        p3['verdict'] = 'PASS' if (not same and dif and fields) else 'FAIL'
        del a1, a2, b
    else:
        p3['verdict'] = 'FAIL'
        p3['reason'] = 'fewer than 2 common records'
    res['P3'] = p3
    print('P3 same pair: %s; mismatched pair: %s with %d field paths %s' % (
        p3.get('same_pair_result'), p3.get('mismatched_pair_result'), p3.get('mismatched_pair_field_count', 0),
        p3.get('mismatched_pair_field_paths', [])), flush=True)
    print('P3 VERDICT: %s' % p3['verdict'], flush=True)
    # ---- main comparison
    prov_diff = collections.Counter()
    c = collections.Counter()
    fields_any = collections.Counter()
    unc_pos, unc_rec = collections.Counter(), collections.Counter()
    unc_ids = []
    group_name_changed = 0
    for n, k in enumerate(common):
        pd_, pn = dev_p[k], new_p[k]
        for fld in ('scenario_id', 'center_objects_id', 'n_valid_slots', 'slot_object_ids'):
            if pd_[fld] != pn[fld]:
                prov_diff[fld] += 1
        group_name_changed += pd_['group_name'] != pn['group_name']
        rd, rn = load(fd, pd_['group_name']), load(fn, pn['group_name'])
        act = diff_positions(rd, rn)
        c['records_compared'] += 1
        c['diff_positions'] += len(act)
        c['records_with_diff'] += bool(act)
        for f in {f for f, _ in act}:
            fields_any[f] += 1
        rem = set(act)
        if k[1] != EGO and EGO in pd_['slot_object_ids']:
            _, cells = C.expected_after_ego_pass(rd, pd_['slot_object_ids'].index(EGO))
            hit = rem & set(cells)
            if hit and C.new_holds_native_value(rn, cells):
                c['class1_positions'] += len(hit)
                c['class1_records'] += 1
                rem -= hit
        if rem and all(f == 'map_polylines' for f, _ in rem):
            a, b = rd['map_polylines'], rn['map_polylines']
            ok = (sorted(x.tobytes() for x in a) == sorted(x.tobytes() for x in b)
                  and np.array_equal(rd['map_polylines_mask'], rn['map_polylines_mask'])
                  and np.array_equal(rd['map_polylines_center'], rn['map_polylines_center']))
            if ok:
                c['class2_positions'] += len(rem)
                c['class2_records'] += 1
                rem = set()
        if rem:
            c['unclassified_positions'] += len(rem)
            c['unclassified_records'] += 1
            for f in {f for f, _ in rem}:
                unc_rec[f] += 1
            for f, _ in rem:
                unc_pos[f] += 1
            if len(unc_ids) < 50:
                unc_ids.append(list(k))
        del rd, rn
        if n % 100 == 0:
            print('compared %d/%d %.0fs' % (n, len(common), time.time() - t0), flush=True)
res.update(dict(c))
for key in ('class1_positions', 'class1_records', 'class2_positions', 'class2_records', 'unclassified_positions',
            'unclassified_records', 'diff_positions', 'records_with_diff'):
    res.setdefault(key, 0)
res['provenance_identity_field_diffs'] = sum(prov_diff.values())
res['provenance_identity_field_diffs_by_field'] = dict(prov_diff)
res['group_name_changed'] = group_name_changed
res['fields_with_any_diff_records'] = dict(sorted(fields_any.items()))
res['unclassified_by_field'] = {f: {'positions': unc_pos[f], 'records': unc_rec[f]} for f in sorted(unc_pos)}
res['unclassified_record_ids_first50'] = unc_ids
res['missing_ids_first50'] = [list(k) for k in missing[:50]]
res['extra_ids_first50'] = [list(k) for k in extra[:50]]
res['seconds'] = round(time.time() - t0, 1)
res['verdict'] = ('UNCLASSIFIED_DIFFERENCES' if res['unclassified_positions'] else
                  'ALL_DIFFERENCES_CLASSIFIED') + ('' if res['P3']['verdict'] == 'PASS' else ' (P3 FAIL)')
with open(A.out_json, 'x', encoding='utf-8') as f:
    json.dump(res, f, indent=1)
for k, v in res.items():
    if k != 'P3':
        print('%s: %s' % (k, v))
print('COMPARE VERDICT: %s' % res['verdict'], flush=True)
if res['unclassified_positions']:
    print('STOP: differences outside the two allowed classes; report, do not rerun with changed parameters')
sys.exit(1 if res['unclassified_positions'] or res['P3']['verdict'] != 'PASS' else 0)
