"""Local rehearsal of remote_cl82.r1 / r2 on synthetic fixtures (scratch dir given as argv[1]).
Real eligibility_v1_0_1.py (0de57301) and real cross_stage_ledger.py (81af7620, local copy); h5py is a stand-in
(no local Python has h5py), so the real H5 read is NOT covered.  Prints one JSON summary."""
import base64
import contextlib
import hashlib
import io
import json
import pickle
import sys
import types
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ELIG = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_A\code\eligibility_v1_0_1.py')
CSL = Path(r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\C\cross_stage_ledger.py')
READ_CONFIG = Path(r'D:\Codex\2026-10-23\task-5\task_D_v0_47_scene_structure_readonly\autobot_read_config.json')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def scene(sid, valid, n=81, ts_step=0.1):
    pos = np.zeros((n, 3))
    import collections
    counts = collections.defaultdict(int)  # real dev scenes carry defaultdict(int) (R2 attempt_01: builtins.int)
    counts['VEHICLE'] += 2
    return {'id': sid, 'length': n, 'metadata': {'number_summary': {'num_objects_each_type': counts},
                                                'scenario_id': sid, 'sdc_id': 'ego', 'ts': np.arange(n, dtype=np.float32) * ts_step,
                                                'object_summary': {'ego': {'type': 'VEHICLE', 'moving_distance': np.float32(5.0),
                                                                           'valid_length': int(sum(valid)), 'track_length': n}}},
            'tracks': {'ego': {'type': 'VEHICLE', 'state': {'position': pos, 'valid': np.asarray(valid, dtype=bool)}},
                       'x1': {'type': 'VEHICLE', 'state': {'position': pos, 'valid': np.ones(n, dtype=bool)}}}}


class FakeGroup(dict):
    pass


def fake_h5py(groups):
    mod = types.ModuleType('h5py')
    mod.Group = FakeGroup
    mod.__version__ = 'stand-in'
    mod.version = types.SimpleNamespace(hdf5_version='stand-in')

    class File:
        def __init__(self, path, mode='r'):
            assert mode == 'r'
            self.attrs = {}
        def __enter__(self):
            return self
        def __exit__(self, *a):
            return False
        def keys(self):
            return list(groups)
        def __getitem__(self, k):
            return groups[k]
    mod.File = File
    return mod


def run_mode(ns, fn):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ok = ns[fn](*([ns['_C']] if fn == 'r1' else []))
    return ok, [json.loads(l) for l in buf.getvalue().splitlines()]


def main():
    root = Path(sys.argv[1])
    root.mkdir(parents=True, exist_ok=False)
    # --- R2 fixtures
    good = [1] * 81
    anchor_bad = [1] * 81
    anchor_bad[20] = 0
    lag = [1] * 81
    lag[19] = 0  # (19,20) pair broken -> nearest pair (17,18), lag 2
    nopair = [1 if i % 2 == 0 else 0 for i in range(81)]
    nopair[20] = 1
    nopair[19] = 0
    nofuture = [1] * 21 + [0] * 60
    cases = [('a' * 16, scene('a' * 16, good)), ('b' * 16, scene('b' * 16, anchor_bad)), ('c' * 16, scene('c' * 16, lag)),
             ('d' * 16, scene('d' * 16, nopair)), ('e' * 16, scene('e' * 16, nofuture)),
             ('f' * 16, scene('f' * 16, [1] * 60, n=60)), ('9' * 16, scene('9' * 16, good))]
    rows = []
    for sid, sc in cases:
        p = root / ('sd_nuplan_v1.1_%s.pkl' % sid)
        data = pickle.dumps(sc, protocol=4)
        p.write_bytes(data)
        rows.append({'scenario_id': sid, 'path': str(p), 'sha256': sha(data) if sid != '9' * 16 else '0' * 64,
                     'export_name': p.name, 'recording_id': 'r', 'actual_anchor_timestamp_us': len(rows)})
    man = json.dumps({'scenes': rows}).encode()
    (root / 'manifest.json').write_bytes(man)
    elig = ELIG.read_bytes()
    rc = READ_CONFIG.read_bytes()
    payload = {'mode': 'R2', 'python': sys.executable, 'project_root': str(root), 'endpoint': {}, 'watch_names': [],
               'manifest': {'b64': base64.b64encode(man).decode(), 'sha256': sha(man), 'server_path': str(root / 'manifest.json')},
               'eligibility': {'b64': base64.b64encode(elig).decode(), 'sha256': sha(elig)},
               'read_config': {'path': str(READ_CONFIG), 'sha256': sha(rc)}}
    src = (HERE / 'remote_cl82.py').read_text(encoding='utf-8')
    ns = {'PAYLOAD_B64': base64.b64encode(json.dumps(payload).encode()).decode(), '__name__': 'rehearsal'}
    exec(compile(src, 'remote_cl82.py', 'exec'), ns)
    ok2, out2 = run_mode(ns, 'r2')
    scenes = {r['scenario_id']: r for r in out2 if r['kind'] == 'scene'}
    axis = next(r for r in out2 if r['kind'] == 'time_axis')
    summary = {'r2_ok_flag': ok2, 'time_axis': {k: axis[k] for k in ('ok', 'anchor_scene_index', 'ego_eval_window_scene_indices',
                                                                       'scoring_scene_indices', 'history_scene_indices', 'future_scene_indices')},
               'scenes': {sid: {'T': (r.get('T') or {}).get('eligible') if r.get('T') else None,
                                'reasons': (r.get('T') or {}).get('reasons'), 'closed': r.get('time_axis_closed'),
                                'skipped': r.get('skipped'), 'error': r.get('error'), 'valid': r.get('ego_valid')}
                          for sid, r in scenes.items()},
               'unpickle_globals': next(r for r in out2 if r['kind'] == 'scene_signatures')['unpickle_globals']}
    # --- R1 fixtures
    prod = root / 'product'
    prod.mkdir()
    log = b'0/3 data processed\nWarning: no center objects at time step 20, scene_id=bbbbbbbbbbbbbbbb\n' \
          b"Warning: 'NoneType' object is not iterable in sd_nuplan_v1.1_bbbbbbbbbbbbbbbb.pkl\n1/3 data processed\n"
    (prod / 'native.log').write_bytes(log)
    names = ['dev-v1_sample-0-0-0', 'dev-v1_sample-0-0-1', 'dev-v1_sample-0-2-0']
    fl = {n: {'kalman_difficulty': np.zeros((2, 3)), 'h5_path': str(prod / '0.h5')} for n in names}
    (prod / 'file_list.pkl').write_bytes(pickle.dumps(fl, protocol=pickle.HIGHEST_PROTOCOL))
    (prod / 'provenance.jsonl').write_text(''.join(json.dumps({'group_name': n, 'scenario_id': 'a' * 16, 'center_objects_id': 'ego',
                                                               'slot_object_ids': ['ego'] + [None] * 14, 'n_valid_slots': 1}) + '\n'
                                                   for n in names), encoding='utf-8')
    (prod / 'checker_plan.json').write_text(json.dumps({'batches': [{'target_artifact': {'sha256': 'x'}}]}), encoding='utf-8')
    (prod / '0.h5').write_bytes(b'\0' * 1000)
    class DS:
        def __init__(self, v):
            self.v = v
        def __getitem__(self, k):
            assert k == ()
            return self.v
    groups = {n: FakeGroup(scenario_id=DS(np.bytes_('a' * 16)), center_objects_id=DS(np.bytes_('ego' if i < 2 else 'x1')),
                           obj_trajs=DS(np.zeros(2)))
              for i, n in enumerate(names)}
    sys.modules['h5py'] = fake_h5py(groups)
    csl = CSL.read_bytes()
    ns['PAYLOAD'].update({'mode': 'R1', 'output_root': str(prod)})
    C = ns['module_from_bytes']('cross_stage_ledger', csl, sha(csl), str(CSL))
    ns['PAYLOAD']['tree_state_sha256'] = C._tree_state(prod)['tree_state_sha256']
    ns['_C'] = C
    ok1, out1 = run_mode(ns, 'r1')
    kinds = [r['kind'] for r in out1]
    nl = next(r for r in out1 if r['kind'] == 'native_log')
    summary['r1'] = {'ok_flag': ok1, 'kinds': kinds,
                     'native_log_roundtrip_sha_ok': sha(__import__('zlib').decompress(base64.b64decode(nl['zlib_b64']))) == sha(log),
                     'native_log_lines': nl['splitlines_count'],
                     'file_list': {k: v for k, v in next(r for r in out1 if r['kind'] == 'file_list_summary').items() if k not in ('t_ns', 'kind')},
                     'h5_rows': next(r for r in out1 if r['kind'] == 'h5_rows')['rows'],
                     'after': {k: v for k, v in next(r for r in out1 if r['kind'] == 'objects_after').items() if k in ('changed', 'listing_unchanged', 'tree_state_unchanged')}}
    print(json.dumps(summary, indent=1, default=str))


if __name__ == '__main__':
    main()
