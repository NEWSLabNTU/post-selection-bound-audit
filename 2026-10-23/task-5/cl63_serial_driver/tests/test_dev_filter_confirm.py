"""dev_filter_confirm.confirm_scene against the real frozen code: the bound, unpatched UniTraj base_dataset.py
(c190bd89; AutoBotDataset 620f04d3 only overrides __init__) under the frozen AutoBot CONFIG of the unchanged E
writer.  Only imports unavailable on this host are stubbed, exactly as in stage 0's test_provenance_patch
(metadrive / scenarionet / hydra / omegaconf / h5py / visualization); numpy, torch, scipy are real.
Shows the frozen trajectory_filter can be called on its own (outside W.native_write) and that its ego verdict
matches whether the native preprocess -> process -> postprocess path emits an ego record."""
import copy
import hashlib
import json
import os
import pickle
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
S0_TESTS = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\code\tests')
sys.path[:0] = [str(ROOT), str(S0_TESTS)]
import test_provenance_patch as T0  # noqa: E402  (stub installer, loader and Cfg of stage 0, unchanged)
import dev_filter_confirm as F  # noqa: E402

BASE_SHA = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'


def scene(sid, ego_speed, ego_valid_at_current=True, with_tracks_to_predict=False):
    T = 81
    tracks, summary = {}, {}
    rng = np.random.default_rng(len(sid))
    for i, tid in enumerate(['ego', 'veh1_' + sid, 'veh2_' + sid]):
        speed = ego_speed if tid == 'ego' else 6.0 + 2 * i
        start = np.zeros(2) if tid == 'ego' else np.array([rng.uniform(-30, 30), rng.uniform(-10, 10)])
        t = np.arange(T) * 0.1
        pos = np.stack([start[0] + speed * t, start[1] + 0 * t, np.zeros(T)], axis=1)
        valid = np.ones(T)
        if tid == 'ego' and not ego_valid_at_current:
            valid[20] = 0
        tracks[tid] = {'type': 'VEHICLE', 'state': {
            'position': pos, 'length': np.full(T, 4.5), 'width': np.full(T, 1.9), 'height': np.full(T, 1.5),
            'heading': np.zeros(T), 'velocity': np.tile([speed, 0.0], (T, 1)), 'valid': valid}}
        summary[tid] = {'type': 'VEHICLE', 'valid_length': int(valid.sum()), 'track_length': T,
                        'moving_distance': float(speed * 8.0)}
    lanes = {'lane%d' % k: {'type': 'LANE_SURFACE_STREET',
                            'polyline': np.stack([np.linspace(-100, 100, 60), np.full(60, -6.0 + 4 * k), np.zeros(60)], axis=1)}
             for k in range(3)}
    metadata = {'scenario_id': sid, 'sdc_id': 'ego', 'ts': np.arange(T) * 0.1, 'dataset': 'synthetic',
                'object_summary': summary}
    if with_tracks_to_predict:
        metadata['tracks_to_predict'] = {'veh1_' + sid: {'track_id': 'veh1_' + sid}}
    return {'dynamic_map_states': {}, 'tracks': tracks, 'map_features': lanes, 'metadata': metadata}


def main():
    T0.install_stubs()
    sys.path.insert(0, str(T0.E_DIR))
    import run_dynamic_autobot_sample as W
    assert hashlib.sha256(T0.ORIGINAL.read_bytes()).hexdigest() == BASE_SHA
    base = T0.load(T0.ORIGINAL, 'cl63_native_base')
    config = T0.Cfg(W.CONFIG)
    config['method'] = T0.Cfg(config['method'])
    ds = base.BaseDataset.__new__(base.BaseDataset)
    ds.config, ds.is_validation, ds.starting_frame = config, False, 0   # W.native_write's instance setup
    tmp = Path(tempfile.mkdtemp(prefix='cl63_devfilter_')).resolve()
    out = {}
    try:
        root = tmp / 'scen'
        (root / 'scenarios').mkdir(parents=True)
        cases = {'moving': scene('moving', 5.0), 'stationary': scene('stationary', 0.1),
                 'invalid_now': scene('invalid_now', 5.0, ego_valid_at_current=False),
                 'listed': scene('listed', 0.1, with_tracks_to_predict=True)}
        rows = {}
        for sid, sc in cases.items():
            name = 'sd_nuplan_v1.1_%s.pkl' % sid
            data = pickle.dumps(sc)
            (root / 'scenarios' / name).write_bytes(data)
            rows[sid] = {'export_name': name, 'path': (root / 'scenarios' / name).as_posix(), 'mapping_dir': 'scenarios',
                         'sha256': hashlib.sha256(data).hexdigest(), 'scenario_id': sid, 'sdc_id': 'ego'}

        def read_scenario(data_path, mapping, name):  # scenarionet.common_utils.read_scenario: pickle at root/mapping/name
            with open(os.path.join(data_path, mapping[name], name), 'rb') as handle:
                return pickle.load(handle)
        verdicts = {sid: F.confirm_scene(ds, read_scenario, root.as_posix(), row) for sid, row in rows.items()}
        assert 'trajectory_filter' not in ds.__dict__  # the instance hook is removed after each scene
        assert verdicts['moving']['verdict'] == 'EGO_KEPT'
        assert verdicts['stationary']['verdict'] == 'EGO_DROPPED'
        assert verdicts['stationary']['sdc_filter_input']['moving_distance'] < 2.0
        assert verdicts['invalid_now']['verdict'] == 'EGO_DROPPED'
        assert verdicts['invalid_now']['sdc_filter_input']['valid_at_current'] == 0.0
        assert verdicts['listed']['verdict'] == 'FILTER_NOT_INVOKED'
        # the verdict agrees with the native record path (preprocess -> process -> postprocess, frozen code)
        native_centers = {}
        for sid in ('moving', 'stationary', 'invalid_now'):
            recs = ds.postprocess(ds.process(ds.preprocess(copy.deepcopy(cases[sid])))) or []
            native_centers[sid] = sorted(T0.text(r['center_objects_id']) for r in recs)
            assert ('ego' in native_centers[sid]) == (verdicts[sid]['verdict'] == 'EGO_KEPT'), (sid, native_centers[sid])
        # binding failures stop before any verdict
        refusals = {}
        bad = dict(rows['moving'], sha256='0' * 64)
        try:
            F.confirm_scene(ds, read_scenario, root.as_posix(), bad)
            raise AssertionError('SHA mismatch must raise')
        except ValueError as exc:
            refusals['sha_mismatch'] = str(exc)
        bad = dict(rows['moving'], scenario_id='other')
        try:
            F.confirm_scene(ds, read_scenario, root.as_posix(), bad)
            raise AssertionError('scenario_id mismatch must raise')
        except ValueError as exc:
            refusals['scenario_id_mismatch'] = str(exc)
        out = {'verdicts': {k: v['verdict'] for k, v in verdicts.items()},
               'stationary_filter_input': verdicts['stationary']['sdc_filter_input'],
               'native_center_ids': native_centers, 'refusals': refusals,
               'frozen_code': {'base_dataset.py': BASE_SHA, 'config': 'W.CONFIG of run_dynamic_autobot_sample.py 74afc0e0'},
               'status': 'PASS'}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(json.dumps(out, sort_keys=True, indent=1, default=str))


if __name__ == '__main__':
    main()
