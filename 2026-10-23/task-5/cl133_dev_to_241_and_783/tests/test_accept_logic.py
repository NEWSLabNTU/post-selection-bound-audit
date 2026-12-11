"""Local test of tools/accept_cl133.py on synthetic data (real native code via the CL131 harness; h5py replaced by a
pickle-backed stand-in because this machine has no h5py).

Fixture: 5 scenes.  Scenes 0-2 have a slow ego (old filter drops it), scenes 3-4 a fast ego.  Old "H5" = original
writer 8eb457b6, new "H5" = CL133 writer 651d3030.  The frozen list holds all 5 egos; the receipt lists scenes 0-2.
Cases: PASS as built; FAIL when (a) one non-rule element changes, (b) a rule cell holds a non-native value,
(c) one new ego record is dropped, (d) an extra non-ego record appears.
Run: python -I tests/test_accept_logic.py
"""
import copy
import csv
import gzip
import hashlib
import json
import os
import pickle
import shutil
import sys
import tempfile
import types

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import test_b1_exemption as tb  # noqa: E402  (loads harness + both writer versions)


class _DS:
    def __init__(self, v):
        self.v = v

    def __getitem__(self, k):
        assert k == ()
        return self.v


class _File:
    def __init__(self, path, mode):
        assert mode == 'r'
        self.d = pickle.load(open(path, 'rb'))

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def keys(self):
        return self.d.keys()

    def __getitem__(self, g):
        grp = self.d[g]

        class G(dict):
            pass
        out = G({k: _DS(v) for k, v in grp.items()})
        return out


sys.modules['h5py'] = types.SimpleNamespace(File=_File)
sys.path.insert(0, os.path.join(TASK, 'tools'))
import accept_cl133 as A  # noqa: E402

PREFIX = A.OLD_PREFIX


def sha(b):
    return hashlib.sha256(b).hexdigest()


def build(tmp):
    orig, mod = tb.load('cl133_base_orig', tb.ORIG), tb.load('cl133_base_mod', tb.MOD)
    root = os.path.join(tmp, 'scen')
    os.makedirs(root)
    mrows, trows, cb, miss = [], [], [], []
    old_h5, new_h5, old_p, new_p = {}, {}, [], []
    for cnt in range(5):
        sc = tb.slow_scene(cnt + 10) if cnt < 3 else tb.harness.make_scene(cnt + 10)
        sid = 'sid%05d' % cnt
        rec = '2021.01.0%d.00.00.00_veh-1' % cnt
        ts = 1600000002000000 + cnt
        sc['metadata'].update(scenario_id=sid, log_name=rec + '_00001_00002')
        raw = pickle.dumps(sc, protocol=4)
        name = 'sd_nuplan_v1.1_%s.pkl' % sid
        open(os.path.join(root, name), 'wb').write(raw)
        mrows.append({'recording_id': rec, 'actual_anchor_timestamp_us': ts, 'scenario_id': sid, 'export_name': name,
                      'path': PREFIX + name, 'sha256': sha(raw)})
        trows.append({'recording_id': rec, 'actual_anchor_timestamp_us': str(ts), 'eligible_vehicle_track_ids_json': '["ego"]'})
        cb.append({'start_token': sid, 'recording_id': rec, 'actual_anchor_timestamp_us': ts, 'start_timestamp_us': ts - 2000000})
        if cnt < 3:
            miss.append({'recording_id': rec, 'actual_anchor_timestamp_us': ts})
        for store, prov, m in ((old_h5, old_p, orig), (new_h5, new_p, mod)):
            for i, (cid, (r, slots)) in enumerate(tb.write(m, sc).items()):
                g = 'dev-v1_sample-0-%d-%d' % (cnt, i)
                store[g] = r
                prov.append({'group_name': g, 'scenario_id': sid, 'center_objects_id': cid, **slots})
    return root, mrows, trows, cb, miss, old_h5, new_h5, old_p, new_p


def run(tmp, case, parts):
    root, mrows, trows, cb, miss, old_h5, new_h5, old_p, new_p = copy.deepcopy(parts)
    if case == 'nonrule_change':
        g = next(p['group_name'] for p in new_p if p['center_objects_id'] != 'ego' and p['scenario_id'] == 'sid00000')
        new_h5[g]['obj_trajs'] = new_h5[g]['obj_trajs'].copy()
        new_h5[g]['obj_trajs'][0, 0, 0] += 1.0
    elif case == 'rule_cell_wrong':
        p = next(p for p in new_p if p['center_objects_id'] != 'ego' and p['scenario_id'] == 'sid00001' and 'ego' in p['slot_object_ids'])
        s = p['slot_object_ids'].index('ego')
        new_h5[p['group_name']]['obj_trajs_future_mask'] = new_h5[p['group_name']]['obj_trajs_future_mask'].copy()
        new_h5[p['group_name']]['obj_trajs_future_mask'][s, 59] = True
    elif case == 'drop_ego':
        p = next(p for p in new_p if p['center_objects_id'] == 'ego' and p['scenario_id'] == 'sid00002')
        new_p.remove(p)
        del new_h5[p['group_name']]
    elif case == 'extra_nonego':
        p = next(p for p in old_p if p['center_objects_id'] != 'ego')
        old_p.remove(p)
        del old_h5[p['group_name']]
    d = os.path.join(tmp, case)
    os.makedirs(d)
    files = {}
    for label, obj in (('old_h5', old_h5), ('new_h5', new_h5)):
        files[label] = os.path.join(d, label + '.pkl')
        pickle.dump(obj, open(files[label], 'wb'))
    for label, prov in (('old_provenance', old_p), ('new_provenance', new_p)):
        files[label] = os.path.join(d, label + '.jsonl')
        open(files[label], 'w').write(''.join(json.dumps(x) + '\n' for x in prov))
    files['scene_manifest'] = os.path.join(d, 'manifest.json')
    json.dump({'batch_id': 'dev-v1', 'scenes': mrows}, open(files['scene_manifest'], 'w'))
    files['targets'] = os.path.join(d, 'targets.csv.gz')
    with gzip.open(files['targets'], 'wt', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(trows[0]))
        w.writeheader()
        w.writerows(trows)
    files['cbound'] = os.path.join(d, 'cbound.json')
    json.dump({'rows': cb}, open(files['cbound'], 'w'))
    files['cl75_receipt'] = os.path.join(d, 'receipt.json')
    json.dump({'dev': {'ego_missing': miss}}, open(files['cl75_receipt'], 'w'))
    cfg = {k: {'path': v, 'sha256': sha(open(v, 'rb').read())} for k, v in files.items()}
    cfg['scenario_root'] = root
    cp = os.path.join(d, 'cfg.json')
    json.dump(cfg, open(cp, 'w'))
    # the fixture has 3 / 5 instead of 783 / 2915: patch the two constants the pass rules use
    src = open(A.__file__, encoding='utf-8').read().replace('== 2915', '== 5').replace('== 783', '== 3')
    sys.modules['h5py'] = types.SimpleNamespace(File=_File)   # the CL131 stubs installed later replace it; restore
    ns = {'__name__': 'acc_fixture', '__file__': A.__file__}
    exec(compile(src, A.__file__, 'exec'), ns)
    rc = ns['main'](['x', cp, sha(open(cp, 'rb').read()), os.path.join(d, 'out')])
    return rc, json.load(open(os.path.join(d, 'out', 'acceptance.json')))


def main():
    tmp = tempfile.mkdtemp(prefix='cl133acc_')
    try:
        parts = build(tmp)
        rc, r = run(tmp, 'clean', parts)
        assert rc == 0 and r['status'] == 'PASS', r
        assert r['A1']['actual_diff_positions'] == r['A1']['expected_diff_positions'] > 0, r['A1']
        assert r['A3']['records'] == 3 and r['A2']['new_ego_records'] == 5
        summary = {'clean': (r['A1']['actual_diff_positions'], r['A1']['expected_diff_positions'])}
        for case, part in (('nonrule_change', 'A1'), ('rule_cell_wrong', 'A1'), ('drop_ego', 'A2'), ('extra_nonego', 'A2')):
            rc, r = run(tmp, case, parts)
            assert rc == 1 and r['status'] == 'FAIL' and not r[part]['pass'], (case, r)
            summary[case] = 'FAIL as required (%s)' % part
        print('PASS', summary)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    main()
