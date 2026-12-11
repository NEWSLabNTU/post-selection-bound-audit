#!/usr/bin/env python3
"""CL447 Wayformer native path.  The unchanged E writer W (run_dynamic_autobot_sample.py, 74afc0e0...) is imported
as-is; this module only supplies what differs because the model is Wayformer:

  1. CONFIG: W.CONFIG with exactly four fields replaced, each taken from the bound wayformer.yaml (eecbb007...):
       method.model_name  autobot -> wayformer   (base_dataset reads it only to special-case 'forecast'/'EMP')
       max_num_agents     15      -> 32          (K = 31 non-target agents + the target)
       max_num_roads      256     -> 384         (map capacity)
       max_points_per_lane 20     -> 30          (map capacity)
     Every other field (past/future length, sample interval, object_type, line_type, masked attributes,
     only_train_on_ego, remove_outliers=False, map offset/range, polyline settings, cache flags) is W.CONFIG verbatim.
  2. native_write: W.native_write line for line, with WayformerDataset (an empty subclass of the same BaseDataset)
     in place of AutoBotDataset and CONFIG in place of W.CONFIG.  Quota / BoundedFile / the fileobj H5 boundary,
     process_data_chunk(0), the tmp pickle and the batch_id + '_sample' naming are W's, unchanged."""
import os
import pickle
import sys
import types
from pathlib import Path

sys.dont_write_bytecode = True

WF_FIELDS = {'max_num_agents': 32, 'max_num_roads': 384, 'max_points_per_lane': 30}
WF_SLOTS = 32
WAYFORMER_DATASET_SHA = 'd2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490'
WAYFORMER_YAML_SHA = 'eecbb0074d3f350124cc1a65ef099a9e240811d51b2cde0ca6538dd49d214392'


def make_config(W):
    """W.CONFIG with the four model-determined fields replaced; refuses if W.CONFIG is not the frozen AutoBot one."""
    base = W.CONFIG
    if (base['method'] != {'model_name': 'autobot'} or base['max_num_agents'] != 15 or base['max_num_roads'] != 256
            or base['max_points_per_lane'] != 20 or base['remove_outliers'] is not False):
        raise ValueError('W.CONFIG is not the frozen AutoBot CONFIG')
    cfg = {k: (dict(v) if isinstance(v, dict) else list(v) if isinstance(v, list) else v) for k, v in base.items()}
    cfg['method'] = {'model_name': 'wayformer'}
    cfg.update(WF_FIELDS)
    return cfg


def config_diff(W, cfg):
    """Every key whose value differs from W.CONFIG (used in receipts and the report)."""
    keys = set(W.CONFIG) | set(cfg)
    return {k: [W.CONFIG.get(k), cfg.get(k)] for k in sorted(keys) if W.CONFIG.get(k) != cfg.get(k)}


def check_yaml(unitraj_root, cfg):
    """The four values must equal the bound wayformer.yaml (read as text; no OmegaConf needed)."""
    path = Path(unitraj_root) / 'unitraj/configs/method/wayformer.yaml'
    import hashlib
    if hashlib.sha256(path.read_bytes()).hexdigest() != WAYFORMER_YAML_SHA:
        raise ValueError('wayformer.yaml SHA mismatch')
    vals = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        head = line.split('#', 1)[0].strip()
        if ':' in head:
            k, v = head.split(':', 1)
            vals[k.strip()] = v.strip()
    want = {'model_name': 'wayformer', 'max_num_agents': '32', 'max_num_roads': '384', 'max_points_per_lane': '30',
            'manually_split_lane': 'False'}
    if any(vals.get(k) != v for k, v in want.items()):
        raise ValueError('wayformer.yaml values differ: %s' % {k: vals.get(k) for k in want})
    if cfg['manually_split_lane'] is not False:
        raise ValueError('manually_split_lane must stay False')


def native_write(W, cfg, unitraj_root, output, work, scenario_root, mapping, names, batch_id, quota):
    # W.native_write with WayformerDataset and the Wayformer CONFIG; nothing else changed.
    sys.path.insert(0, str(unitraj_root))
    for name, path in (('unitraj', unitraj_root / 'unitraj'), ('unitraj.datasets', unitraj_root / 'unitraj/datasets')):
        module = types.ModuleType(name)
        module.__path__, module.__package__ = [str(path)], name
        sys.modules[name] = module
    import unitraj.datasets.base_dataset as base
    from unitraj.datasets.wayformer_dataset import WayformerDataset
    from omegaconf import OmegaConf
    import h5py
    ds = WayformerDataset.__new__(WayformerDataset)
    ds.config, ds.is_validation, ds.starting_frame = OmegaConf.create(cfg), False, 0
    ds.cache_path, ds.data_loaded_memory, ds.file_cache = str(output), [], {}
    quota.write_new(work / 'tmp/0.pkl', pickle.dumps((str(scenario_root), mapping, names, batch_id + '_sample'), protocol=pickle.HIGHEST_PROTOCOL))
    quota.check()
    native_h5py, original_cwd = base.h5py, Path.cwd()
    bounded = None

    def guarded_file(path, mode, **kwargs):
        nonlocal bounded
        if Path(path).resolve() != output / '0.h5' or mode != 'w' or bounded is not None or kwargs:
            raise RuntimeError('unexpected native H5 file invocation')
        bounded = W.BoundedFile(output / '0.h5', quota)
        return h5py.File(bounded, 'w', driver='fileobj')
    try:
        base.h5py = types.SimpleNamespace(File=guarded_file)
        os.chdir(work)
        return ds.process_data_chunk(0)
    finally:
        os.chdir(original_cwd)
        base.h5py = native_h5py
        if bounded is not None:
            bounded.close()
