"""Read historical Wayformer fields on 241 and build a transportable feature cache."""
from collections import defaultdict
import csv
import gzip
import itertools
import sys
from pathlib import Path, PurePosixPath

import numpy as np

from model import bind_files
from wfledger.history import AGENT_FIELDS, MAP_FIELDS, PAST, build_window, save_cache
from wfledger.storage import canonical, digest, file_sha, json_new, json_verified

ANCHORS = {'path': '/home/thsxw/cl133/inputs/dev2915.cbound.json',
           'sha256': '7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d'}
T1_FIELDS = AGENT_FIELDS + MAP_FIELDS + ('map_polylines_center', 'center_objects_world', 'map_center')
WHITELIST = T1_FIELDS + ('scenario_id', 'center_objects_id')
KEY_FIELDS = ('recording_id', 'anchor_us', 'center_id')
UNSAFE = ('truth', 'sealed', 'heldout', 'confirmation', 'judgement')


def read_group(group, names=WHITELIST):
    if any(name not in WHITELIST for name in names):
        raise ValueError('non-history field refused before lookup')
    result = {}
    for name in names:
        value = group[name][()]
        result[name] = value.decode('utf-8') if isinstance(value, bytes) else value
    return result


def h5_group(handle, key):
    import h5py
    if not isinstance(key, str) or not key or key.startswith(('/', '.')) or '/' in key:
        raise ValueError('unexpected HDF5 group identity')
    if not isinstance(handle.get(key, getlink=True), h5py.HardLink):
        raise ValueError('HDF5 group is not internal')
    group = handle[key]
    if not isinstance(group, h5py.Group):
        raise ValueError('unexpected HDF5 object')
    for name in WHITELIST:
        if not isinstance(group.get(name, getlink=True), h5py.HardLink):
            raise ValueError(f'nonlocal history dataset: {name}')
        node = group[name]
        if not isinstance(node, h5py.Dataset) or node.is_virtual or node.external:
            raise ValueError(f'nonlocal history data: {name}')
    return group


def current_key(row):
    return str(row['recording_id']), int(row['actual_anchor_timestamp_us'])


def read_windows(dev, coverage_path, subset_path=None):
    if file_sha(coverage_path) != dev['coverage_sha256'] or file_sha(dev['windows']['path']) != dev['windows']['sha256']:
        raise ValueError('registered window or coverage identity differs')
    with Path(coverage_path).open(encoding='utf-8-sig', newline='') as stream:
        coverage = list(csv.DictReader(stream))
    cov = {current_key(r): r for r in coverage}
    with gzip.open(dev['windows']['path'], 'rt', encoding='utf-8-sig', newline='') as stream:
        registry = list(csv.DictReader(stream))
    rows = {}
    for row in registry:
        pair = current_key(row)
        source = cov[pair]
        if pair in rows or source['in_wayformer'] != 'True' or source['same'] != 'True':
            raise ValueError('duplicates or unpaired registered ego key')
        rows[pair] = dict(recording_id=pair[0], anchor_us=pair[1], center_id=source['sdc_id'],
                          scenario_id=source['scenario_id'],
                          coverage='added' if source['exempted_in_wayformer'] == 'True' else 'original',
                          vehicle_day=row['vehicle_day'])
    if len(rows) != 2915 or set(rows) != set(cov) or len(coverage) != len(cov):
        raise ValueError('CL447 and the registered window list disagree')
    if subset_path is None:
        return list(rows.values()), dev['windows']['sha256']
    subset = json_verified(subset_path, dev['rehearsal_sha256'])
    selection = []
    for row in subset:
        master = rows[row['recording_id'], row['anchor_us']]
        if {k: master[k] for k in row} != row or master in selection:
            raise ValueError('fixed rehearsal window differs from the registered key')
        selection.append(master)
    return selection, dev['rehearsal_sha256']


def one_window(row, scene_row, anchor, scene_hist, provenance, native, producer):
    sid, center = row['scenario_id'], row['center_id']
    key = {k: row[k] for k in KEY_FIELDS}
    if (current_key(scene_row) != (row['recording_id'], row['anchor_us'])
            or current_key(anchor) != current_key(scene_row)
            or str(scene_hist['metadata']['scenario_id']) != sid
            or str(scene_hist['metadata']['sdc_id']) != center
            or str(native['scenario_id']) != sid or str(native['center_objects_id']) != center):
        raise ValueError('scene, registration, provenance or H5 anchor identity differs')
    ts = scene_hist['metadata']['ts']
    if abs(float(ts[20]-ts[0]) - (row['anchor_us'] - anchor['start_timestamp_us']) / 1e6) >= 0.05:
        raise ValueError('history anchor differs from CL447 bound timing')
    slots = [None if x is None else str(x) for x in provenance['slot_object_ids']]
    if len(slots) != 32 or slots[0] != center or sum(x is not None for x in slots) != provenance['n_valid_slots']:
        raise ValueError('written provenance slots differ')
    expected = producer.count_pool(scene_hist, center, PAST)[0]
    rec = producer.project(scene_hist, center)
    if len(rec['rows']) != expected + 1:
        raise ValueError('independent legal pool count differs from native projection')
    for field in T1_FIELDS:
        wanted = np.asarray(native[field])
        if field in AGENT_FIELDS:
            rebuilt = np.zeros_like(wanted)
            for i, identity in enumerate(slots):
                if identity is not None:
                    rebuilt[i] = rec['rows'][identity][field]
        else:
            rebuilt = np.asarray(rec['window'][field])
        if wanted.shape != rebuilt.shape or wanted.dtype != rebuilt.dtype or wanted.tobytes() != rebuilt.tobytes():
            raise ValueError(f'native S0 differs at {field} for {sid}')
    return build_window(key, key, row['vehicle_day'], 'filled' if row['coverage'] == 'added' else row['coverage'], slots, native, rec['rows'])


class NativeProjector:
    def __init__(self, dev):
        from cl131 import native_rows
        self.nr = native_rows
        self.count_pool = native_rows.count_pool
        bind_files(dev['unitraj_root'], dev['unitraj_source_sha256'])
        for source in reversed(dev['source_roots']):
            sys.path.insert(0, source)
        base = dev['provenance_base_dataset']
        self.native, _ = native_rows.load_native_class(dev['unitraj_root'], base['path'], base['sha256'])
        self.cfg = json_verified(dev['read_config']['path'], dev['read_config']['sha256'])
        if (self.cfg['past_len'], self.cfg['max_num_agents'], int(self.cfg['starting_frame'])) != (21, 32, 0):
            raise ValueError('the reader must match the frozen development history shape and origin')

    def project(self, history, center):
        # Reuse the original writer's native centre construction after the
        # archived scene has been SHA-checked and its track futures zeroed.
        return self.nr.recompute(self.native, self.cfg, history, center, centers='native')


def local_scene(row, dev):
    prefix = dev['manifest_path_prefix']
    if not row['path'].startswith(prefix):
        raise ValueError('scene is not in the bound registered prefix')
    rel = PurePosixPath(row['path'][len(prefix):])
    root = Path(dev['scenario_root']).resolve()
    path = (root / rel).resolve()
    if root not in path.parents or any(word in str(path).lower() for word in UNSAFE):
        raise ValueError('scene escaped its permitted root')
    return path


def build_real_cache(dev, coverage_path, subset_path, destination, build_log, code_binding):
    """This entry is deferred to an explicit build-only release on 241."""
    import h5py
    log = json_verified(build_log['path'], build_log['sha256'])
    if (log.get('event') != 'Wayformer development cache build, no label read'
            or log.get('host') != 241 or log.get('h5_sha256') != dev['h5']['sha256']
            or log.get('scope') != ('rehearsal' if subset_path else 'full')):
        raise ValueError('registered pre-open build record is absent or wrong')
    h5 = dev['h5']
    source_path = Path(h5['path'])
    before = source_path.stat()
    if before.st_size != dev['h5_bytes'] or file_sha(source_path) != h5['sha256']:
        raise ValueError('H5 recorded byte identity differs')
    windows, window_sha = read_windows(dev, coverage_path, subset_path)
    manifest = json_verified(dev['scene_manifest']['path'], dev['scene_manifest']['sha256'])['scenes']
    scenarios = {str(r['scenario_id']): r for r in manifest}
    anchor_rows = json_verified(ANCHORS['path'], ANCHORS['sha256'])['rows']
    anchors = {current_key(r): r for r in anchor_rows}
    provenance = defaultdict(list)
    p = dev['provenance']
    if file_sha(p['path']) != p['sha256']:
        raise ValueError('H5 provenance digest differs')
    import json
    with Path(p['path']).open(encoding='utf-8') as stream:
        for line in stream:
            row = json.loads(line)
            provenance[str(row['scenario_id']), str(row['center_objects_id'])].append(row)
    native = NativeProjector(dev)
    binding = dict(h5_sha256=h5['sha256'], window_manifest_sha256=window_sha,
                   projection_sha256=digest(canonical((WHITELIST, code_binding))),
                   source_sha256=digest(canonical((dev, ANCHORS))))
    receipt_path = Path(destination).with_suffix('.receipt.json')
    with h5py.File(source_path, 'r') as handle:
        def produce():
            for row in windows:
                sid, center = row['scenario_id'], row['center_id']
                scene = scenarios[sid]
                prov, = provenance[sid, center]
                raw = native.nr.load_scene_bytes(str(local_scene(scene, dev)), scene['sha256'])
                record, _ = native.nr.unpickle_scene(raw)
                hist = native.nr.history_only(record, PAST)
                del raw, record
                src = read_group(h5_group(handle, prov['group_name']))
                yield one_window(row, scene, anchors[row['recording_id'], row['anchor_us']],
                                 hist, prov, src, native)
        cache_sha = save_cache(destination, produce(), binding)
    after = source_path.stat()
    if (after.st_size, after.st_mtime_ns, after.st_ino) != (before.st_size, before.st_mtime_ns, before.st_ino):
        raise ValueError('H5 changed between identity check and projection')
    json_new(receipt_path, dict(status='pass', host=241, cache_sha256=cache_sha, windows=len(windows),
                                whitelist=WHITELIST, build_log_sha256=build_log['sha256'], **binding))
    return cache_sha
