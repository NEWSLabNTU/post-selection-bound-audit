"""§1.2 local unit tests for the insert-only provenance copy of base_dataset.py.

Only imports unavailable on this host are stubbed (metadrive / scenarionet / hydra / omegaconf types,
the visualization helper, and h5py as an in-memory recorder); numpy, torch and scipy are real.
Checks: (1) original vs patched preprocess/process/postprocess records are key-by-key exactly equal;
(2) process_data_chunk writes identical groups/datasets in both, and the patched one adds only
provenance.jsonl; (3) slot ids equal a hand computation of the native distance rule; (4) padding
slots are None and n_valid_slots matches; (5) objects without a valid past never appear."""
import hashlib
import importlib.util
import json
import os
import pickle
import sys
import tempfile
import types
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parents[1]
UNITRAJ = Path(r'D:\Codex\2026-10-23\task-5\readonly_consumer_binding_20261026\originals\project')
E_DIR = Path(r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\E')
ORIGINAL = UNITRAJ / 'unitraj/datasets/base_dataset.py'
PATCHED = CODE / 'base_dataset_provenance.py'
RESULTS = {}


class _MetaType(type):
    def __getattr__(cls, name):
        return name


class MetaDriveType(metaclass=_MetaType):
    pass


class FakeGroup(dict):
    def create_dataset(self, key, data):
        self[key] = np.array(data, copy=True)


class FakeFile:
    files = {}

    def __init__(self, path, mode):
        assert mode == 'w'
        self.path, self.groups = path, {}
        FakeFile.files[path] = self.groups

    def create_group(self, name):
        assert name not in self.groups
        self.groups[name] = FakeGroup()
        return self.groups[name]

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def install_stubs():
    def mod(name, **attrs):
        m = types.ModuleType(name)
        m.__dict__.update(attrs)
        sys.modules[name] = m
        return m
    mod('metadrive'); mod('metadrive.scenario')
    mod('metadrive.scenario.scenario_description', MetaDriveType=MetaDriveType)
    mod('scenarionet'); mod('scenarionet.common_utils', read_scenario=None, read_dataset_summary=None)
    mod('hydra', main=lambda **kw: (lambda f: f)); mod('omegaconf', OmegaConf=None)
    mod('h5py', File=FakeFile)
    for name, path in (('unitraj', UNITRAJ / 'unitraj'), ('unitraj.datasets', UNITRAJ / 'unitraj/datasets'),
                       ('unitraj.utils', UNITRAJ / 'unitraj/utils')):
        m = types.ModuleType(name)
        m.__path__, m.__package__ = [str(path)], name
        sys.modules[name] = m
    mod('unitraj.utils.visualization', check_loaded_data=None)


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


class Cfg(dict):
    def __getattr__(self, key):
        return self[key]


def make_scene(scenario_id, n_vehicles, seed):
    rng = np.random.default_rng(seed)
    T = 81
    tracks, summary = {}, {}
    ids = ['ego'] + ['veh%02d_%s' % (i, scenario_id) for i in range(1, n_vehicles)]
    for i, tid in enumerate(ids):
        start = np.array([rng.uniform(-60, 60), rng.uniform(-30, 30), 0.0]) if i else np.zeros(3)
        if i == 1:
            start = np.array([0.0, 1e-3, 0.0])  # nearly co-located but distinct distance
        vel = np.array([rng.uniform(2, 12), rng.uniform(-1, 1)])
        t = np.arange(T) * 0.1
        pos = np.stack([start[0] + vel[0] * t, start[1] + vel[1] * t, np.zeros(T)], axis=1)
        valid = np.ones(T)
        if i == 2:
            valid[15:] = 0          # valid early in the past, invalid at the current frame -> distance 1e10
        if i == 3:
            valid[:21] = 0          # no valid past -> excluded by valid_past_mask
        tracks[tid] = {'type': 'VEHICLE', 'state': {
            'position': pos, 'length': np.full(T, 4.5), 'width': np.full(T, 1.9), 'height': np.full(T, 1.5),
            'heading': np.full(T, np.arctan2(vel[1], vel[0])), 'velocity': np.tile(vel, (T, 1)), 'valid': valid}}
        summary[tid] = {'type': 'VEHICLE', 'valid_length': int(valid.sum()), 'track_length': T,
                        'moving_distance': float(np.linalg.norm(vel) * 8.0)}
    lanes = {}
    for k in range(4):
        xs = np.linspace(-100, 100, 60)
        lanes['lane%d' % k] = {'type': 'LANE_SURFACE_STREET',
                               'polyline': np.stack([xs, np.full(60, -6.0 + 4 * k), np.zeros(60)], axis=1)}
    return {'dynamic_map_states': {}, 'tracks': tracks, 'map_features': lanes,
            'metadata': {'scenario_id': scenario_id, 'sdc_id': 'ego', 'ts': np.arange(T) * 0.1,
                         'dataset': 'synthetic', 'object_summary': summary}}


def records(module, config, scene):
    import copy
    ds = module.BaseDataset.__new__(module.BaseDataset)
    ds.config, ds.is_validation, ds.starting_frame = config, False, 0
    out = ds.postprocess(ds.process(ds.preprocess(copy.deepcopy(scene))))
    return ds, out


def exact(a, b):
    if isinstance(a, (str, list)) or isinstance(b, (str, list)):
        return a == b and type(a) is type(b)
    a, b = np.asarray(a), np.asarray(b)
    return a.dtype == b.dtype and a.shape == b.shape and a.tobytes() == b.tobytes()


def text(value):
    value = value.item() if hasattr(value, 'item') else value
    return value.decode('utf-8') if isinstance(value, bytes) else str(value)


def hand_slots(scene, center_id, max_agents=15):
    """Independent recomputation of the native slot rule from world coordinates."""
    ids = list(scene['tracks'])
    cur = 20
    c = scene['tracks'][center_id]['state']
    rows = []
    for tid in ids:
        valid = scene['tracks'][tid]['state']['valid']
        if valid[:cur + 1].sum() == 0:
            continue  # valid_past_mask
        if valid[cur] > 0:
            d = float(np.linalg.norm(scene['tracks'][tid]['state']['position'][cur, :2] - c['position'][cur, :2]))
        else:
            d = 1e10
        rows.append((d, ids.index(tid), tid))
    rows.sort()
    chosen = [r[2] for r in rows[:max_agents]]
    return chosen + [None] * (max_agents - len(chosen)), len(chosen)


def main():
    install_stubs()
    sys.path.insert(0, str(E_DIR))
    import run_dynamic_autobot_sample as W
    config = Cfg(W.CONFIG)
    config['method'] = Cfg(config['method'])
    assert hashlib.sha256(ORIGINAL.read_bytes()).hexdigest() == 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
    orig = load(ORIGINAL, 'cl61_original_base')
    patched = load(PATCHED, 'cl61_patched_base')
    scenes = {'sceneA': make_scene('sceneA', 20, 1), 'sceneB': make_scene('sceneB', 6, 2)}

    # (1) record equality and (3)(4)(5) slot rule
    checked = slot_ok = 0
    for sid, scene in scenes.items():
        _, a = records(orig, config, scene)
        ds, b = records(patched, config, scene)
        assert len(a) == len(b) > 0
        for ra, rb in zip(a, b):
            assert set(ra) == set(rb), 'key sets differ'
            for k in ra:
                assert exact(ra[k], rb[k]), 'record value differs: ' + k
                checked += 1
        slots = ds._cl61_slots  # taken by process_data_chunk in production; still set here
        assert len(slots) == len(b)
        for rec, row in zip(b, slots):
            want, n_valid = hand_slots(scene, str(rec['center_objects_id']))
            assert row['slot_object_ids'] == want, (sid, row['slot_object_ids'], want)
            assert row['n_valid_slots'] == n_valid and row['slot_object_ids'][0] == str(rec['center_objects_id'])
            assert 'veh03_' + sid not in row['slot_object_ids']  # no valid past
            slot_ok += 1
    RESULTS['record_values_compared'] = checked
    RESULTS['slot_rows_hand_checked'] = slot_ok

    # (2) process_data_chunk: same groups/datasets, provenance.jsonl only in the patched run
    names = list(scenes)
    for module in (orig, patched):
        module.read_scenario = lambda data_path, mapping, name: __import__('copy').deepcopy(scenes[name])
    outputs = {}
    for label, module in (('orig', orig), ('patched', patched)):
        work = Path(tempfile.mkdtemp(prefix='cl61_%s_' % label))
        (work / 'tmp').mkdir()
        (work / 'out').mkdir()
        (work / 'tmp/0.pkl').write_bytes(pickle.dumps(('root', {n: '.' for n in names}, names, 'synthetic_full')))
        ds = module.BaseDataset.__new__(module.BaseDataset)
        ds.config, ds.is_validation, ds.starting_frame, ds.cache_path = config, False, 0, str(work / 'out')
        cwd = os.getcwd()
        os.chdir(work)
        try:
            file_list = ds.process_data_chunk(0)
        finally:
            os.chdir(cwd)
        outputs[label] = (FakeFile.files[os.path.join(str(work / 'out'), '0.h5')], file_list, work / 'out')
    g1, fl1, out1 = outputs['orig']
    g2, fl2, out2 = outputs['patched']
    assert list(g1) == list(g2) and list(fl1) == list(fl2)
    for name in g1:
        assert list(g1[name]) == list(g2[name]), 'dataset order/keys differ'
        for key in g1[name]:
            assert exact(g1[name][key], g2[name][key]), (name, key)
    assert sorted(p.name for p in out1.iterdir()) == []
    assert sorted(p.name for p in out2.iterdir()) == ['provenance.jsonl']
    lines = [json.loads(l) for l in (out2 / 'provenance.jsonl').read_text(encoding='utf-8').splitlines()]
    assert [l['group_name'] for l in lines] == list(g2)
    for line in lines:
        grp = g2[line['group_name']]
        assert line['scenario_id'] == text(grp['scenario_id'][()])
        assert line['center_objects_id'] == text(grp['center_objects_id'][()])
        assert line['slot_object_ids'][0] == line['center_objects_id']
        assert len(line['slot_object_ids']) == 15
        assert sorted(line) == ['center_objects_id', 'group_name', 'n_valid_slots', 'scenario_id', 'slot_object_ids']
    RESULTS['h5_groups_compared'] = len(g1)
    RESULTS['h5_datasets_compared'] = sum(len(v) for v in g1.values())
    RESULTS['provenance_lines'] = len(lines)
    RESULTS['padded_rows'] = sum(1 for l in lines if l['n_valid_slots'] < 15)
    RESULTS['status'] = 'PASS'
    print(json.dumps(RESULTS, sort_keys=True))


if __name__ == '__main__':
    main()
