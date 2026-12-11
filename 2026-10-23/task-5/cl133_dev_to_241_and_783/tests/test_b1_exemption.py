"""CL133 local fixture tests for the B1 ego exemption (synthetic scenes; the REAL native sources run).

Reuses CL131's test harness (stand-ins only for packages missing on this machine) read-only.
  T1  the exemption only adds the ego: other centers are the same as the original filter's.
  T2  non-ego moving-distance filtering is unchanged (slow non-ego vehicles still dropped; pedestrians unaffected).
  T3  exempted ego record == the ego record the original code writes when the ego passes the filter (same input, the
      ego's summary moving_distance >= 2 m): every field element-wise, provenance identical, whole scene output identical.
  T4  original vs exempted code on a slow-ego scene: every non-ego record differs exactly in the expected set
      (cl133_compare.expected_after_ego_pass) and holds the native ego-pass value there; nothing else differs.
  T5  the same when the ego is already invalid at frame 80: expected set empty, records identical.
  T6  scene whose ego is fast (old filter already passes it): original and exempted outputs identical.
Run: python -I tests/test_b1_exemption.py
"""
import copy
import hashlib
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)
T5 = os.path.dirname(TASK)
sys.path.insert(0, os.path.join(TASK, 'tools'))
sys.path.insert(0, os.path.join(T5, 'cl131_post_seed2_tools', 'tests'))
import numpy as np  # noqa: E402
import harness  # noqa: E402
from cl133_compare import diff_positions, expected_after_ego_pass, new_holds_native_value  # noqa: E402

ORIG = (os.path.join(T5, 'cl61_h5_contract', 'stage0', 'code', 'base_dataset_provenance.py'),
        '8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6')
MOD = (os.path.join(TASK, 'tools', 'base_dataset_provenance_cl133.py'),
       '651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7')


def load(name, pair):
    assert hashlib.sha256(open(pair[0], 'rb').read()).hexdigest() == pair[1], pair[0]
    harness.install_stubs()
    harness.native_class()  # installs unitraj namespace packages exactly as CL131 does
    spec = importlib.util.spec_from_file_location(name, pair[0])
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def write(mod, scene):
    from cl131.native_rows import make_config
    inst = object.__new__(mod.BaseDataset)
    inst.config = make_config(harness.read_config())
    inst.starting_frame = 0
    inst._cl61_slots = None
    out = inst.preprocess(copy.deepcopy(scene))
    out = inst.process(out)
    out = inst.postprocess(out)
    slots = mod._cl61_take_slots(inst, len(out))
    recs = {}
    for i, rec in enumerate(out):
        cid = str(rec['center_objects_id'])
        recs[cid] = ({k: (np.bytes_(v) if isinstance(v, str) else v) for k, v in rec.items()},
                     {'slot_object_ids': slots[i]['slot_object_ids'], 'n_valid_slots': slots[i]['n_valid_slots']})
    return recs


def slow_scene(seed, ego_invalid_at_80=False):
    sc = harness.make_scene(seed, ego_v=0.1)            # ego moves ~0.8 m over 8 s -> filtered by the old code
    # one slow non-ego vehicle (must stay filtered) and keep pedestrians (moving < 2 m but not VEHICLE)
    T = 81
    st = copy.deepcopy(sc['tracks']['v000']['state'])
    st['position'][:, 0] = st['position'][0, 0] + np.arange(T) * 0.001
    st['position'][:, 1] = st['position'][0, 1]
    sc['tracks']['slowcar'] = {'type': 'VEHICLE', 'state': st, 'metadata': {}}
    sc['metadata']['object_summary']['slowcar'] = {'type': 'VEHICLE', 'valid_length': T, 'track_length': T,
                                                    'moving_distance': 0.08}
    if ego_invalid_at_80:
        sc['tracks']['ego']['state']['valid'][80] = False
    assert sc['metadata']['object_summary']['ego']['moving_distance'] < 2.0
    return sc


def main():
    orig, mod = load('cl133_base_orig', ORIG), load('cl133_base_mod', MOD)
    results = {}
    for seed in (1, 2, 3):
        sc = slow_scene(seed)
        ro, rm = write(orig, sc), write(mod, sc)
        # T1 / T2
        assert 'ego' not in ro and 'ego' in rm, 'T1: ego must be added only by the exemption'
        assert set(rm) - {'ego'} == set(ro), 'T1: non-ego centers changed'
        assert 'slowcar' not in rm and 'slowcar' not in ro, 'T2: slow non-ego vehicle must stay filtered'
        # filter level: exempted selection == original selection + ego (pedestrians pass both; centers are later
        # restricted to VEHICLE by get_interested_agents, unchanged)
        sel = {}
        for name, m in (('orig', orig), ('mod', mod)):
            from cl131.native_rows import make_config
            inst = object.__new__(m.BaseDataset)
            inst.config, inst.starting_frame = make_config(harness.read_config()), 0
            pre = inst.preprocess(copy.deepcopy(sc))
            ids = pre['track_infos']['object_id']
            sel[name] = {ids[i] for i in pre['tracks_to_predict']['track_index']}
        assert sel['mod'] == sel['orig'] | {'ego'} and 'ego' not in sel['orig'], 'T1/T2: filter selection'
        assert 'slowcar' not in sel['mod'] and any(c.startswith('p') for c in sel['mod']), 'T2: filter selection'
        # T3: same input but the ego passes the old filter
        sc_pass = copy.deepcopy(sc)
        sc_pass['metadata']['object_summary']['ego']['moving_distance'] = 5.0
        rp = write(orig, sc_pass)
        assert set(rp) == set(rm), 'T3: center sets differ'
        for cid in rm:
            assert diff_positions(rp[cid][0], rm[cid][0]) == set(), 'T3: record %s differs' % cid
            assert rp[cid][1] == rm[cid][1], 'T3: provenance %s differs' % cid
        # T4: expected-difference rule on every non-ego record
        n_pos = 0
        for cid, (rec_o, prov_o) in ro.items():
            rec_m, prov_m = rm[cid]
            assert prov_o == prov_m, 'T4: provenance changed for %s' % cid
            slot = prov_o['slot_object_ids'].index('ego') if 'ego' in prov_o['slot_object_ids'] else None
            exp, cells = expected_after_ego_pass(rec_o, slot)
            act = diff_positions(rec_o, rec_m)
            assert act == exp, 'T4: %s actual %s expected %s' % (cid, sorted(act), sorted(exp))
            assert new_holds_native_value(rec_m, cells), 'T4: new value is not the native ego-pass value'
            n_pos += len(exp)
        assert n_pos > 0, 'T4: fixture must exercise the side effect'
        results['seed%d_T4_positions' % seed] = n_pos
        # T5: ego already invalid at frame 80 -> no difference at all on non-ego records
        sc5 = slow_scene(seed, ego_invalid_at_80=True)
        r5o, r5m = write(orig, sc5), write(mod, sc5)
        for cid, (rec_o, prov_o) in r5o.items():
            slot = prov_o['slot_object_ids'].index('ego') if 'ego' in prov_o['slot_object_ids'] else None
            exp, cells = expected_after_ego_pass(rec_o, slot)
            assert exp == set() and diff_positions(rec_o, r5m[cid][0]) == set(), 'T5'
            assert new_holds_native_value(r5m[cid][0], cells), 'T5'
        # T6: fast ego -> outputs identical
        sc6 = harness.make_scene(seed)
        r6o, r6m = write(orig, sc6), write(mod, sc6)
        assert set(r6o) == set(r6m) and 'ego' in r6o
        assert all(diff_positions(r6o[c][0], r6m[c][0]) == set() and r6o[c][1] == r6m[c][1] for c in r6o), 'T6'
    print('PASS', results)


if __name__ == '__main__':
    main()
