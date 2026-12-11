"""Test harness: stand-ins for the packages the bound native code imports but this machine lacks (h5py, metadrive,
scenarionet, pytorch_lightning, wandb, unitraj.utils.visualization), so the REAL bound sources
(base_dataset_provenance 8eb457b6..., common_utils f26f3866..., types ba698386..., autobot ab3e1f1e...,
base_model 86ff41e6...) run on synthetic scenes.  Nothing here is used on the server.
"""
import os
import sys
import types

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FIX = os.path.join(HERE, 'fixtures')
UNITRAJ_ROOT = os.path.join(FIX, 'unitraj_root')
PROVENANCE = os.path.join(FIX, 'base_dataset_provenance.py')
READ_CONFIG = os.path.join(FIX, 'autobot_read_config.json')
SCORER_DIR = os.path.join(os.path.dirname(ROOT), 'cl100_f3_scorer')
sys.path.insert(0, os.path.join(ROOT, 'tools'))


def _mod(name, **attrs):
    m = types.ModuleType(name)
    m.__dict__.update(attrs)
    sys.modules[name] = m
    return m


def install_stubs():
    if 'metadrive' in sys.modules:
        return
    import torch.nn as nn

    class _MDT:
        def __getattr__(self, k):
            return k
    _mod('h5py', File=None, string_dtype=lambda *a, **k: None, Dataset=type('D', (), {}), Group=type('G', (), {}))
    _mod('metadrive')
    _mod('metadrive.scenario')
    _mod('metadrive.scenario.scenario_description', MetaDriveType=_MDT())
    _mod('scenarionet')
    _mod('scenarionet.common_utils', read_scenario=None, read_dataset_summary=None)
    _mod('wandb')
    _mod('hydra', main=lambda **k: (lambda f: f))
    _mod('omegaconf', OmegaConf=None)
    _mod('pytorch_lightning', LightningModule=nn.Module)
    from cl131.native_rows import install_namespace
    install_namespace(UNITRAJ_ROOT, ('unitraj', 'unitraj.datasets', 'unitraj.utils', 'unitraj.models',
                                     'unitraj.models.base_model', 'unitraj.models.autobot'))
    _mod('unitraj.utils.visualization', check_loaded_data=None, concatenate_varying=None)


def native_class():
    install_stubs()
    from cl131.native_rows import load_native_class
    return load_native_class(UNITRAJ_ROOT, PROVENANCE)[0]


def read_config():
    import json
    return json.load(open(READ_CONFIG, encoding='utf-8'))


# ---------------------------------------------------------------- synthetic scenes
def make_scene(seed, n_hist=20, n_cur_invalid=3, n_future_only=2, n_ped=2, sid='s', ego_v=8.0):
    """ego + n_hist vehicles valid over the whole window, n_cur_invalid valid only in early history,
    n_future_only valid only after the anchor (never a candidate), n_ped pedestrians.  81 frames, 10 Hz."""
    rng = np.random.Generator(np.random.PCG64(seed))
    T = 81
    tracks, summary = {}, {}

    def track(kind, valid, x0, y0, vx, vy, heading):
        t = np.arange(T) * 0.1
        pos = np.stack([x0 + vx * t, y0 + vy * t, np.zeros(T)], 1)
        st = {'position': pos, 'length': np.full(T, 4.5), 'width': np.full(T, 1.9), 'height': np.full(T, 1.6),
              'heading': np.full(T, heading), 'velocity': np.stack([np.full(T, vx), np.full(T, vy)], 1),
              'valid': valid.astype(bool)}
        for k in st:
            st[k] = st[k] * (valid[:, None] if st[k].ndim == 2 else valid) if k != 'valid' else st[k]
        return {'type': kind, 'state': st, 'metadata': {}}

    allv = np.ones(T, bool)
    tracks['ego'] = track('VEHICLE', allv, 0.0, 0.0, ego_v, 0.3 * ego_v / 8.0, 0.04)
    k = 0
    for _ in range(n_hist):
        tracks['v%03d' % k] = track('VEHICLE', allv, *rng.uniform(-60, 60, 2), *rng.uniform(-10, 10, 2), rng.uniform(-3, 3))
        k += 1
    for _ in range(n_cur_invalid):
        v = np.zeros(T, bool)
        v[2:12] = True
        tracks['v%03d' % k] = track('VEHICLE', v, *rng.uniform(-30, 30, 2), *rng.uniform(-5, 5, 2), 0.3)
        k += 1
    for _ in range(n_future_only):
        v = np.zeros(T, bool)
        v[25:] = True
        tracks['v%03d' % k] = track('VEHICLE', v, *rng.uniform(-10, 10, 2), 1.0, 0.0, 0.0)
        k += 1
    for j in range(n_ped):
        tracks['p%03d' % j] = track('PEDESTRIAN', allv, *rng.uniform(-20, 20, 2), 1.0, 0.5, 0.0)
    for tid, tr in tracks.items():
        v = tr['state']['valid']
        p = tr['state']['position'][v][:, :2]
        summary[tid] = {'type': tr['type'], 'valid_length': int(v.sum()), 'track_length': T,
                        'moving_distance': float(np.sum(np.linalg.norm(np.diff(p, axis=0), axis=1))) if len(p) > 1 else 0.0}
    lanes = {}
    for j in range(6):
        y = -15 + 6 * j
        lanes['lane%d' % j] = {'type': 'LANE_SURFACE_STREET', 'polyline': np.stack([np.linspace(-80, 80, 40), np.full(40, y), np.zeros(40)], 1)}
    lanes['line0'] = {'type': 'LINE_SOLID_SINGLE_WHITE', 'polyline': np.stack([np.linspace(-80, 80, 30), np.full(30, 18.0), np.zeros(30)], 1)}
    meta = {'sdc_id': 'ego', 'ts': np.arange(T) * 0.1, 'scenario_id': sid, 'dataset': 'syn', 'object_summary': summary}
    return {'tracks': tracks, 'map_features': lanes, 'dynamic_map_states': {}, 'metadata': meta}


def native_write(scene, group_prefix='syn-0-%d', cnt=0):
    """What process_data_chunk writes for one scene: {group: record} and provenance lines (real bound code)."""
    import copy
    cls = native_class()
    inst = object.__new__(cls)
    from cl131.native_rows import make_config
    inst.config = make_config(read_config())
    inst.starting_frame = 0
    inst._cl61_slots = None
    out = inst.preprocess(copy.deepcopy(scene))
    out = inst.process(out)
    out = inst.postprocess(out)
    import cl131  # noqa
    mod = sys.modules['cl131_native_base_dataset']
    slots = mod._cl61_take_slots(inst, len(out))
    records, prov = {}, []
    for i, rec in enumerate(out):
        g = (group_prefix % cnt) + '-%d' % i
        records[g] = {k: (np.bytes_(v) if isinstance(v, str) else v) for k, v in rec.items()}
        prov.append({'group_name': g, 'scenario_id': str(rec['scenario_id']), 'center_objects_id': str(rec['center_objects_id']),
                     'slot_object_ids': slots[i]['slot_object_ids'], 'n_valid_slots': slots[i]['n_valid_slots']})
    return records, prov


def build_fixture(tmp, scenes):
    """Write scene pickles, a manifest, a window list and in-memory 'H5' + provenance for scenes [(sid, scene)]."""
    import csv
    import hashlib
    import json
    import pickle
    recs, prov, mscenes, wl = {}, {}, [], []
    os.makedirs(os.path.join(tmp, 'scenes'), exist_ok=True)
    for cnt, (sid, sc, day, rec_id, ts) in enumerate(scenes):
        p = os.path.join(tmp, 'scenes', 'sd_%s.pkl' % sid)
        data = pickle.dumps(sc, protocol=4)
        open(p, 'wb').write(data)
        mscenes.append({'actual_anchor_timestamp_us': ts, 'path': p, 'recording_id': rec_id, 'scenario_id': sid,
                        'sha256': hashlib.sha256(data).hexdigest(), 'export_name': os.path.basename(p)})
        wl.append({'vehicle_day': day, 'recording_id': rec_id, 'actual_anchor_timestamp_us': ts})
        try:
            r, pv = native_write(sc, 'syn-0-%d', cnt)
        except Exception:
            r, pv = {}, []
        # native filter drops a slow ego (moving < 2 m): no ego record, like the dev 783
        recs.update(r)
        prov[sid] = pv
    json.dump({'scenes': mscenes}, open(os.path.join(tmp, 'manifest.json'), 'w'))
    with open(os.path.join(tmp, 'windows.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['vehicle_day', 'recording_id', 'actual_anchor_timestamp_us'])
        w.writeheader()
        w.writerows(wl)
    return recs, prov


def autobot_model(seed=0):
    install_stubs()
    import importlib
    import torch
    mod = importlib.import_module('unitraj.models.autobot.autobot')
    cfg = {'future_len': 60, 'past_len': 21, 'hidden_size': 128, 'num_modes': 6, 'num_encoder_layers': 2, 'dropout': 0.1,
           'tx_num_heads': 16, 'num_decoder_layers': 2, 'tx_hidden_size': 384, 'entropy_weight': 40.0, 'kl_weight': 20.0,
           'use_FDEADE_aux_loss': True}
    torch.manual_seed(seed)
    return mod.AutoBotEgo(config=cfg)
