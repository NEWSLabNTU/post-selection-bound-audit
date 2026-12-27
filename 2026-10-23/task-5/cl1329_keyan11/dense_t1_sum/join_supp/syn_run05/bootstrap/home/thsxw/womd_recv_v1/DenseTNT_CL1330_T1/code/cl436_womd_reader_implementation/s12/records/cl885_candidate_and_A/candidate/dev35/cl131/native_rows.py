"""Recover every history-valid object's native rows from a scene file, with the future removed first.

The dev H5 was written by the provenance copy of base_dataset (8eb457b6...; c190bd89... plus side-list lines).
Re-running that same code with max_num_agents raised to the scene's track count makes get_agent_data keep every
history-valid object (its native Top-K is then "all of them") and _cl61_slot_rows names each row; the per-object
rows come out of exactly the transform S0 went through (centre frame, one-hot, time/heading embedding, masked
attributes, float32 cast), and nothing is argsorted again by this tool.  T1 then checks the S0 slots built from
those rows against the H5 record bit for bit.

Blind boundary: right after unpickling, every track's frames >= past_len are zeroed (valid False) and traffic-light
states are cut to the history window; postprocess (kalman difficulty / trajectory type, both future based) is never
called.  The future-dependent outputs of process() are therefore zeros and are discarded.
"""
import copy
import importlib
import importlib.machinery
import importlib.util
import io
import os
import pickle
import sys

import numpy as np

from .common import AGENT_FIELDS, BlindRefused, InvariantFailed, guard_path, read_bytes, sha256_bytes, sha256_file

PROVENANCE_BASE_DATASET_SHA256 = '8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6'
READ_CONFIG_SHA256 = 'c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103'

_ALLOWED_GLOBALS = {
    ('builtins', n) for n in ('int', 'float', 'str', 'bool', 'bytes', 'list', 'dict', 'tuple', 'set', 'frozenset', 'complex')
} | {('collections', 'defaultdict'), ('collections', 'OrderedDict'),
     ('numpy', 'dtype'), ('numpy', 'ndarray'),
     ('numpy.core.multiarray', '_reconstruct'), ('numpy._core.multiarray', '_reconstruct'),
     ('numpy.core.multiarray', 'scalar'), ('numpy._core.multiarray', 'scalar'),
     ('numpy.core.numeric', '_frombuffer'), ('numpy._core.numeric', '_frombuffer')}


class _RestrictedUnpickler(pickle.Unpickler):
    seen = None

    def find_class(self, module, name):
        if (module, name) not in _ALLOWED_GLOBALS:
            raise pickle.UnpicklingError('global not allowed: %s.%s' % (module, name))
        self.seen.add((module, name))
        if module.startswith('numpy._core') and not hasattr(np, '_core'):
            module = module.replace('numpy._core', 'numpy.core')
        return super().find_class(module, name)


def load_scene_bytes(path, expected_sha256):
    data = read_bytes(path)
    got = sha256_bytes(data)
    if got != expected_sha256:
        raise InvariantFailed('%s: scene SHA %s != manifest %s' % (path, got, expected_sha256))
    return data


def unpickle_scene(data):
    u = _RestrictedUnpickler(io.BytesIO(data))
    u.seen = set()
    scene = u.load()
    return scene, sorted(u.seen)


def history_only(scene, past_len):
    """Copy of the scene with no information after the anchor frame left in any track state."""
    sc = copy.deepcopy(scene)
    for tid, tr in sc['tracks'].items():
        for key, arr in tr['state'].items():
            a = np.array(arr, copy=True)
            if a.shape[0] > past_len:
                a[past_len:] = 0
            tr['state'][key] = a
    for _, light in (sc.get('dynamic_map_states') or {}).items():
        st = light.get('state', {})
        if isinstance(st.get('object_state'), (list, tuple, np.ndarray)):
            st['object_state'] = list(st['object_state'])[:past_len]
    return sc


def install_namespace(root, packages):
    """unitraj packages as search paths into the bound tree, without running any __init__.py (as rev11 does)."""
    if root not in sys.path:
        sys.path.insert(0, root)
    for name in packages:
        if name in sys.modules:
            continue
        directory = os.path.join(root, *name.split('.'))
        spec = importlib.machinery.ModuleSpec(name, None, is_package=True)
        spec.submodule_search_locations = [directory]
        mod = importlib.util.module_from_spec(spec)
        sys.modules[name] = mod
        parent, _, short = name.rpartition('.')
        if parent:
            setattr(sys.modules[parent], short, mod)


def load_native_class(unitraj_root, provenance_path, expected_sha256=PROVENANCE_BASE_DATASET_SHA256):
    got = sha256_file(provenance_path)
    if got != expected_sha256:
        raise InvariantFailed('provenance base_dataset SHA %s != %s' % (got, expected_sha256))
    install_namespace(unitraj_root, ('unitraj', 'unitraj.datasets', 'unitraj.utils'))
    name = 'cl131_native_base_dataset'
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, provenance_path)
        mod = importlib.util.module_from_spec(spec)
        sys.modules[name] = mod
        spec.loader.exec_module(mod)
    return sys.modules[name].BaseDataset, got


class AttrDict(dict):
    """Item and attribute access, like the OmegaConf node the native code is written against."""
    def __getattr__(self, k):
        try:
            return self[k]
        except KeyError as exc:
            raise AttributeError(k) from exc


def make_config(read_config, **override):
    cfg = AttrDict(copy.deepcopy(read_config))
    cfg['method'] = AttrDict(cfg.get('method', {}))
    cfg.update(override)
    return cfg


def recompute(native_cls, read_config, scene_hist, sdc_id, centers='ego'):
    """All history-valid objects' native rows for the sdc centre.

    centers='ego': only the sdc is a centre (no use of object_summary).  centers='native': the native centre set
    (needed only if per-centre numerics turned out to depend on the batch of centres; T1 decides).
    Returns {'order': [ids in native order], 'rows': {id: {field: row}}, 'window': {field: value}, 'n_tracks': int}.
    """
    inst = object.__new__(native_cls)
    inst.config = make_config(read_config, only_train_on_ego=(centers == 'ego'))
    inst.starting_frame = int(read_config['starting_frame'])
    sc = copy.deepcopy(scene_hist)
    if centers == 'ego':
        sc['metadata'].pop('object_summary', None)
    internal = inst.preprocess(sc)
    n_tracks = len(internal['track_infos']['object_id'])
    inst.config = make_config(read_config, only_train_on_ego=(centers == 'ego'), max_num_agents=max(n_tracks, int(read_config['max_num_agents'])))
    inst._cl61_slots = None
    records = inst.process(internal)
    if records is None:
        raise InvariantFailed('native process returned no centre (sdc not valid at the anchor?)')
    slots = inst._cl61_slots
    c = [j for j, r in enumerate(records) if str(r['center_objects_id']) == str(sdc_id)]
    if len(c) != 1:
        raise InvariantFailed('sdc %r is centre in %d records' % (sdc_id, len(c)))
    c = c[0]
    rec, side = records[c], slots[c]
    nv = side['n_valid_slots']
    order = side['slot_object_ids'][:nv]
    rows = {oid: {f: np.array(rec[f][j]) for f in AGENT_FIELDS} for j, oid in enumerate(order)}
    window = {k: rec[k] for k in ('map_polylines', 'map_polylines_mask', 'map_polylines_center', 'track_index_to_predict',
                                 'center_objects_world', 'map_center', 'center_objects_type')}
    return {'order': order, 'rows': rows, 'window': window, 'n_tracks': n_tracks, 'centers': centers,
            'center_count': len(records)}


def count_pool(scene_hist, sdc_id, past_len):
    """Label-free N_w from the scene alone (for windows without an H5 record): non-target objects with >= 1 valid
    history frame.  Also the number of them invalid at the anchor frame."""
    n = cur_invalid = 0
    for tid, tr in scene_hist['tracks'].items():
        if str(tid) == str(sdc_id):
            continue
        v = np.asarray(tr['state']['valid'])[:past_len].astype(bool).reshape(-1)
        if v.any():
            n += 1
            cur_invalid += int(not v[past_len - 1])
    return n, cur_invalid
