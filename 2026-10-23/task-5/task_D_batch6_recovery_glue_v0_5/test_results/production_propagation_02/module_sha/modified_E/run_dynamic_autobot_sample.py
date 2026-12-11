#!/usr/bin/env python3
"""D-invoked AutoBot sample writer. External production approval; no self-approval."""
from __future__ import annotations

import argparse
import collections
import contextlib
import io
import json
import os
import pickle
import stat
import subprocess
import sys
import types
from pathlib import Path

sys.dont_write_bytecode = True

from corrected_target_gate import read_bound
from frozen_sample_expectations import build_expectations, file_sha256
from ledger_client import LedgerClient
from native_h5_ledger_adapter import LedgerBackedWriterSession, tree_allocated_bytes
from reservation_semantics_v1 import reservation_for_logical_limit
from external_approval_contract import validate_production, validate_boundary
from external_approval_contract import validate_readonly_scene_reuse, disjoint_readonly_source

COMMIT = 'dea7c7447bb5ea68d907ef7e6f50cbcad80e7476'
BASE_HASHES = {'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3',
               '25ffb558e2b4149ac8b8a2f5c32377264c184af52d882f0d457cdcdb283547ff'}
CHECKER_SHA = 'dee552547910bbef51bc5eaf9fd0af4edcf87139862304a186fa20021a10d14f'
FORMAL_PLAN_SHA = 'ce6cd0d19ee4b1bfcdaaaf8a600392c3ca42ba0d4df1cc0389913befc2e1e7a4'
TINY_SOURCE_SHA = '0d5ae773555cb97b2939fcc0bdb65bc98979e0203e2cb6f623a26c390b69b096'
TINY_REGISTRY_SHA = '98718f760aeb38eb0bf742d8758f29ca84fa22807bb2979b7ad3fadf33c2e051'
A_SHA = '355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3'
READ_CONFIG_SHA = 'c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103'
ENV = {'CUDA_VISIBLE_DEVICES': '', 'OMP_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1',
       'OPENBLAS_NUM_THREADS': '1', 'NUMEXPR_NUM_THREADS': '1',
       'VECLIB_MAXIMUM_THREADS': '1', 'PYTHONDONTWRITEBYTECODE': '1'}
CONFIG = {'method': {'model_name': 'autobot'}, 'starting_frame': 0, 'load_data_workers': 1,
          'past_len': 21, 'future_len': 60, 'trajectory_sample_interval': 1,
          'object_type': ['VEHICLE'],
          'line_type': ['lane', 'stop_sign', 'road_edge', 'road_line', 'crosswalk', 'speed_bump'],
          'masked_attributes': ['z_axis', 'size'], 'only_train_on_ego': False,
          'remove_outliers': False, 'center_offset_of_map': [30.0, 0.0], 'map_range': 100,
          'max_points_per_lane': 20, 'manually_split_lane': False, 'point_sampled_interval': 1,
          'num_points_each_polyline': 20, 'vector_break_dist_thresh': 1.0,
          'store_data_in_memory': False, 'use_cache': False, 'overwrite_cache': False,
          'max_num_agents': 15, 'max_num_roads': 256}


def inside(path, root):
    return Path(path).resolve().is_relative_to(Path(root).resolve())


def load_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def binding(path):
    return {'path': str(Path(path).resolve()), 'sha256': file_sha256(Path(path))}


def validate_cohort(plan, batch):
    """Separate exact formal and registered-tiny branches; neither can widen the other."""
    kind = plan.get('cohort_kind', 'FORMAL_20')
    if kind == 'FORMAL_20':
        formal = load_json(read_bound(plan['formal_plan'], 'D frozen formal plan'))
        if plan['formal_plan']['sha256'] != FORMAL_PLAN_SHA:
            raise ValueError('unregistered D formal plan version')
        fixed = [r for r in formal['batches'] if r['batch_id'] == batch['batch_id']]
        if len(fixed) != 1 or any(fixed[0][key]['sha256'] != batch[key]['sha256']
                                 for key in ('sample', 'a_targets', 'identities')):
            raise ValueError('runtime sample/A/membership differs from frozen D batch')
        if fixed[0]['models']['autobot']['sha256'] != batch['models']['autobot']['sha256']:
            raise ValueError('runtime AutoBot table differs from frozen D batch')
        expected_config = formal['read_configs']['autobot']['sha256']
        evidence = {'kind': kind, 'formal_plan_sha256': FORMAL_PLAN_SHA}
    elif kind == 'REGISTERED_TINY':
        if plan.get('mode') != 'REAL_SNAPSHOT_ISOLATION':
            raise ValueError('registered tiny cohort is isolation-only')
        source_binding = plan['registered_tiny']['source']
        registry_binding = plan['registered_tiny']['registry']
        if source_binding['sha256'] != TINY_SOURCE_SHA or registry_binding['sha256'] != TINY_REGISTRY_SHA:
            raise ValueError('unregistered tiny source/registry hash')
        source = load_json(read_bound(source_binding, 'registered tiny source'))
        registry = load_json(read_bound(registry_binding, 'registered tiny registry'))
        if [r['test_batch_id'] for r in source] != ['isolated-tiny-01', 'isolated-tiny-02']:
            raise ValueError('registered tiny batch IDs mismatch')
        fixed = [r for r in registry['batches'] if r['batch_id'] == batch['batch_id']]
        if len(fixed) != 1 or any(fixed[0][k]['sha256'] != batch[k]['sha256'] for k in ('sample', 'identities')):
            raise ValueError('tiny sample/identities differ from exact registered files')
        if (fixed[0]['models']['autobot']['sha256'] != batch['models']['autobot']['sha256']
            or batch['a_targets']['sha256'] != A_SHA):
            raise ValueError('tiny expected table/A hash mismatch')
        # Recheck physical files and ordered identities, not only the supplied hash strings.
        sample = load_json(read_bound(batch['sample'], 'tiny sample'))
        members = load_json(read_bound(batch['identities'], 'tiny identities'))
        registered = next(r for r in source if r['test_batch_id'] == batch['batch_id'])
        original_ids = [[r['recording_id'], int(r['actual_anchor_timestamp_us'])] for r in registered['anchors']]
        if sample['batch_id'] != batch['batch_id'] or members != original_ids or len(sample['anchors']) != 2:
            raise ValueError('tiny exact identity/order mismatch')
        for row, original in zip(sample['anchors'], registered['anchors']):
            if any(row[k] != value for k, value in original.items()):
                raise ValueError('tiny original anchor fields changed')
        read_bound(batch['models']['autobot'], 'tiny expected table')
        expected_config = READ_CONFIG_SHA
        evidence = {'kind': kind, 'source_sha256': TINY_SOURCE_SHA, 'registry_sha256': TINY_REGISTRY_SHA,
                    'request_identity_sha256': registered['request_identity_sha256'],
                    'registered_targets': registered['expected_targets_per_model']}
    else:
        raise ValueError('unknown cohort kind')
    read_config = read_bound(plan['read_config'], 'frozen AutoBot config')
    if plan['read_config']['sha256'] != expected_config or load_json(read_config) != CONFIG:
        raise ValueError('native AutoBot preprocessing fields differ from frozen configuration')
    return evidence


def no_link_realpath(path):
    """Resolve existing paths after rejecting symlink/reparse components, including before '..'."""
    path = Path(path)
    if not path.is_absolute():
        raise ValueError('artifact paths must be absolute')
    cursor = Path(path.anchor)
    for part in path.parts[1:]:
        cursor = cursor / part
        info = cursor.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info, 'st_file_attributes', 0) & 0x400:
            raise ValueError('artifact symlink/reparse component forbidden')
    result = path.resolve(strict=True)
    if result.is_file() and result.stat().st_nlink != 1:
        raise ValueError('artifact hard links forbidden')
    return result


def artifact_path(path, artifact_root):
    resolved = no_link_realpath(path)
    if not resolved.is_relative_to(artifact_root):
        raise ValueError('path outside bound batch artifact root')
    return resolved


def artifact_bound(item, artifact_root, label):
    path = artifact_path(item['path'], artifact_root)
    if not path.is_file() or file_sha256(path) != item['sha256']:
        raise ValueError(label + ' hash/type mismatch')
    return path


def limits_for(target_count, spec):
    # Operational write ceilings, NOT byte-cost estimates or scientific bounds.
    keys = ('h5_bytes_per_target_limit', 'h5_fixed_limit_bytes', 'auxiliary_limit_bytes', 'batch_logical_hard_limit_bytes')
    if type(target_count) is not int or any(type(spec[k]) is not int or spec[k] < 0 for k in keys):
        raise ValueError('limits must be nonnegative integer bytes')
    h5_limit = target_count * int(spec['h5_bytes_per_target_limit']) + int(spec['h5_fixed_limit_bytes'])
    aux_limit = int(spec['auxiliary_limit_bytes'])
    logical = h5_limit + aux_limit
    if min(target_count, h5_limit, aux_limit) < 0 or aux_limit == 0:
        raise ValueError('invalid nonnegative byte limits')
    if h5_limit < target_count * 666867:
        raise ValueError('H5 limit is below configured fixed numeric tensor bytes')
    if logical > int(spec['batch_logical_hard_limit_bytes']):
        raise ValueError('computed logical limit exceeds declared batch hard limit')
    size = reservation_for_logical_limit(logical_limit_bytes=logical)
    return {**size.as_dict(), 'h5_limit_bytes': h5_limit, 'auxiliary_limit_bytes': aux_limit}


def expectations(batch):
    sample_path = read_bound(batch['sample'], 'sample')
    a_path = read_bound(batch['a_targets'], 'A targets')
    identities = load_json(read_bound(batch['identities'], 'identities'))
    members = {(str(r[0]), int(r[1])) for r in identities}
    if len(members) != len(identities):
        raise ValueError('duplicate batch identities')
    sample = load_json(sample_path)
    expected = build_expectations(a_list=a_path, a_sha256=batch['a_targets']['sha256'],
                                  sample=sample, batch_id=batch['batch_id'], batch_identities=members)
    table = load_json(read_bound(batch['models']['autobot'], 'frozen AutoBot count table'))
    triples = [tuple(row) for row in table['expected_training_triplets']]
    if (table['batch_id'] != batch['batch_id'] or table['a_sha256'] != batch['a_targets']['sha256']
        or table['sample_sha256'] != batch['sample']['sha256'] or table['model'] != 'autobot'
        or collections.Counter(triples) != collections.Counter(expected['training_identities'])
        or table['expected_target_count'] != expected['target_count']
        or table['expected_ego_training_targets'] != expected['expected_ego_training_targets']
        or table['expected_scene_sdc_mappings'] != expected['scene_sdc_mappings_expected']):
        raise ValueError('frozen count table differs from complete A identities')
    return sample, expected, members


def strict_scene_manifest(path):
    """The C six-field rows are compared in original order; no rewriting/sorting."""
    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError('duplicate JSON object key in scene manifest')
            result[key] = value
        return result
    doc = json.loads(Path(path).read_text(encoding='utf-8'), object_pairs_hook=unique_object)
    if (not isinstance(doc, dict) or set(doc) != {'batch_id', 'scenes'}
            or doc['batch_id'] != 'train-s02-batch-0006'
            or not isinstance(doc['scenes'], list) or len(doc['scenes']) != 3532):
        raise ValueError('fixed batch6 scene manifest requires exactly 3532 rows')
    identities, names, paths = set(), set(), set()
    fields = {'recording_id', 'actual_anchor_timestamp_us', 'scenario_id', 'export_name', 'path', 'sha256'}
    for row in doc['scenes']:
        if not isinstance(row, dict) or set(row) != fields:
            raise ValueError('unexpected scene manifest row fields')
        if (any(not isinstance(row[k], str) or not row[k] for k in fields - {'actual_anchor_timestamp_us'})
                or type(row['actual_anchor_timestamp_us']) is not int
                or len(row['sha256']) != 64 or any(c not in '0123456789abcdef' for c in row['sha256'])):
            raise ValueError('invalid scene identity/path/full SHA types')
        key = (row['recording_id'], row['actual_anchor_timestamp_us'])
        name = row['export_name']
        if (Path(name).name != name or name != 'sd_nuplan_v1.1_{}.pkl'.format(row['scenario_id'])
                or Path(row['path']).name != name):
            raise ValueError('scene export/scenario/path name mismatch')
        if key in identities or name in names or row['path'] in paths:
            raise ValueError('duplicate scene identity/name/path')
        identities.add(key); names.add(name); paths.add(row['path'])
    return doc


def readonly_native_scenes(batch, root, artifact_root, members):
    reuse = batch['readonly_scene_reuse']
    validate_readonly_scene_reuse(reuse, batch['batch_id'])
    source_root = no_link_realpath(reuse['source_root'])
    if not source_root.is_dir():
        raise ValueError('registered readonly source directory missing')
    disjoint_readonly_source(artifact_root, source_root)
    disjoint_readonly_source(batch['writer_output_root'], source_root)
    if root != artifact_root / 'index':
        raise ValueError('readonly reuse requires the new artifact root/index')
    source_path = no_link_realpath(reuse['source_manifest']['path'])
    read_bound(reuse['source_manifest'], 'readonly source manifest')
    source = strict_scene_manifest(source_path)
    # Keep every new metadata file in the direct index directory, not merely
    # anywhere beneath artifact_root. Hash all four even if sample has tokens.
    metadata = {}
    for key, name in (('scene_manifest', 'scene_manifest.json'),
                      ('conversion_binding', 'conversion_binding.json'),
                      ('dataset_mapping', 'dataset_mapping.pkl'),
                      ('batch_index', 'production_manifest.json')):
        path = artifact_bound(batch[key], artifact_root, key)
        if path != root / name:
            raise ValueError('readonly reuse metadata outside exact new index: ' + key)
        metadata[key] = path
    manifest = strict_scene_manifest(metadata['scene_manifest'])
    if manifest != source:
        raise ValueError('new scene manifest differs from exact readonly source rows/order')
    if load_json(metadata['batch_index']).get('batch_id') != batch['batch_id']:
        raise ValueError('readonly reuse production manifest batch mismatch')
    scenes, allowed_names = {}, {}
    for row in source['scenes']:
        key = (row['recording_id'], row['actual_anchor_timestamp_us'])
        path = no_link_realpath(row['path'])
        if Path(row['path']) != path or not path.is_relative_to(source_root):
            raise ValueError('readonly scene is not a normalized registered source path')
        if not stat.S_ISREG(path.stat().st_mode) or file_sha256(path) != row['sha256']:
            raise ValueError('readonly scene regular-file/full SHA mismatch')
        scenes[key] = path
        allowed_names[row['export_name']] = path
    if set(scenes) != members:
        raise ValueError('complete readonly manifest membership differs from frozen members')
    return manifest, scenes, allowed_names


def native_inputs(batch, sample, members):
    artifact_root = no_link_realpath(batch['batch_artifact_root'])
    if not artifact_root.is_dir():
        raise ValueError('batch artifact root must be a directory')
    root = artifact_path(batch['scenario_root'], artifact_root)
    if not root.is_dir() or root not in (artifact_root, artifact_root / 'index'):
        raise ValueError('reader root must be batch artifact root or its index directory')
    reuse = 'readonly_scene_reuse' in batch
    if reuse:
        manifest, scenes, allowed_names = readonly_native_scenes(batch, root, artifact_root, members)
    else:
        manifest = load_json(artifact_bound(batch['scene_manifest'], artifact_root, 'scene manifest'))
        if manifest['batch_id'] != batch['batch_id']:
            raise ValueError('scene manifest batch mismatch')
        scenes = {}
        for row in manifest['scenes']:
            key = (str(row['recording_id']), int(row['actual_anchor_timestamp_us']))
            if key in scenes:
                raise ValueError('duplicate scene identity')
            scenes[key] = artifact_bound(row, artifact_root, 'scene')
    if set(scenes) != members:
        raise ValueError('complete scene manifest membership mismatch')
    conversion = {}
    if any('start_token' not in row for row in sample['anchors']):
        document = load_json(artifact_bound(batch['conversion_binding'], artifact_root, 'conversion binding'))
        if document['schema'] != 'task-d-train-c-bound-v0.1' or document['batch_id'] != batch['batch_id']:
            raise ValueError('conversion binding schema/batch mismatch')
        for row in document['rows']:
            key = (str(row['recording_id']), int(row['actual_anchor_timestamp_us']))
            if key in conversion:
                raise ValueError('duplicate conversion identity')
            conversion[key] = row
        if set(conversion) != members:
            raise ValueError('complete conversion binding membership mismatch')
    mapping_path = artifact_bound(batch['dataset_mapping'], artifact_root, 'native mapping')
    if mapping_path != root / 'dataset_mapping.pkl':
        raise ValueError('native mapping path mismatch')
    mapping = pickle.loads(mapping_path.read_bytes())
    if reuse:
        if not isinstance(mapping, dict) or set(mapping) != set(allowed_names):
            raise ValueError('readonly mapping keys differ from complete allowlist')
        for name, target in allowed_names.items():
            if not isinstance(mapping[name], str) or Path(mapping[name]).is_absolute() or Path(mapping[name]).anchor:
                raise ValueError('native mapping must contain relative directory strings')
            mapped = no_link_realpath(root / mapping[name] / name)
            if mapped != target:
                raise ValueError('readonly mapping target differs from exact file allowlist')
    names, seen = [], set()
    for row in sample['anchors']:
        key = (str(row['recording_id']), int(row['actual_anchor_timestamp_us']))
        token = row.get('start_token')
        if token is None:
            cb = conversion[key]
            if (cb['actual_anchor_token'] != row['actual_anchor_token']
                or cb['expected_timestamps_sha256'] != row['model_timestamps_sha256']
                or json.loads(cb['eligible_vehicle_track_ids_json']) != json.loads(row['eligible_vehicle_track_ids_json'])):
                raise ValueError('conversion binding differs from frozen sample')
            token = cb['start_token']
        name = 'sd_nuplan_v1.1_{}.pkl'.format(token)
        if name in seen or name not in mapping:
            raise ValueError('missing/duplicate native scenario name')
        # ScenarioNet read_scenario uses root/mapping[name]/name.
        if not isinstance(mapping[name], str) or Path(mapping[name]).is_absolute():
            raise ValueError('native mapping must contain relative directory strings')
        mapped = (no_link_realpath(root / mapping[name] / name) if reuse
                  else artifact_path(root / mapping[name] / name, artifact_root))
        if mapped != scenes[key]:
            raise ValueError('native mapping differs from manifest physical file')
        seen.add(name)
        names.append(name)
    return root, mapping, names


class Quota:
    def __init__(self, root, limits):
        self.root, self.limits = Path(root), limits

    def check(self, path=None, next_size=None):
        total, auxiliary = 0, 0
        for item in self.root.rglob('*'):
            if item.is_symlink():
                raise RuntimeError('symlink in controlled writer root')
            if item.is_file():
                size = next_size if path is not None and item == path else item.stat().st_size
                total += size
                if item != self.root / '0.h5':
                    auxiliary += size
        if path is not None and not path.exists():
            total += next_size
            if path != self.root / '0.h5':
                auxiliary += next_size
        if total > self.limits['logical_limit_bytes'] or auxiliary > self.limits['auxiliary_limit_bytes']:
            raise RuntimeError('logical/auxiliary ceiling reached; hold and request reviewed extension')
        if path == self.root / '0.h5' and next_size > self.limits['h5_limit_bytes']:
            raise RuntimeError('H5 logical ceiling reached; hold and request reviewed extension')
        current = tree_allocated_bytes(self.root)
        growth = max(0, next_size - (path.stat().st_size if path.exists() else 0)) if path is not None else 0
        rounded_growth = ((growth + 4095) // 4096) * 4096
        if current + rounded_growth > self.limits['reservation_bytes']:
            raise RuntimeError('reserved allocation ceiling reached')

    def write_new(self, path, data):
        path = Path(path)
        self.check(path, len(data))
        with path.open('xb') as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        self.check()


class BoundedFile:
    """HDF5 fileobj driver boundary; native preprocessing/record writer stays unchanged."""
    def __init__(self, path, quota):
        self.path, self.quota = Path(path), quota
        quota.check(self.path, 0)
        self.handle = self.path.open('x+b', buffering=0)

    def write(self, data):
        size = max(self.path.stat().st_size, self.handle.tell() + len(data))
        self.quota.check(self.path, size)
        return self.handle.write(data)

    def truncate(self, size=None):
        size = self.handle.tell() if size is None else size
        self.quota.check(self.path, size)
        return self.handle.truncate(size)

    def __getattr__(self, name):
        return getattr(self.handle, name)


def native_write(unitraj_root, output, work, scenario_root, mapping, names, batch_id, quota):
    # This is the same deployed process_data_chunk/preprocess/process/postprocess path as D v0.12.
    sys.path.insert(0, str(unitraj_root))
    for name, path in (('unitraj', unitraj_root / 'unitraj'), ('unitraj.datasets', unitraj_root / 'unitraj/datasets')):
        module = types.ModuleType(name)
        module.__path__, module.__package__ = [str(path)], name
        sys.modules[name] = module
    import unitraj.datasets.base_dataset as base
    from unitraj.datasets.autobot_dataset import AutoBotDataset
    from omegaconf import OmegaConf
    import h5py
    ds = AutoBotDataset.__new__(AutoBotDataset)
    ds.config, ds.is_validation, ds.starting_frame = OmegaConf.create(CONFIG), False, 0
    ds.cache_path, ds.data_loaded_memory, ds.file_cache = str(output), [], {}
    quota.write_new(work / 'tmp/0.pkl', pickle.dumps((str(scenario_root), mapping, names, batch_id + '_sample'), protocol=pickle.HIGHEST_PROTOCOL))
    quota.check()
    native_h5py, original_cwd = base.h5py, Path.cwd()
    bounded = None
    def guarded_file(path, mode, **kwargs):
        nonlocal bounded
        if Path(path).resolve() != output / '0.h5' or mode != 'w' or bounded is not None or kwargs:
            raise RuntimeError('unexpected native H5 file invocation')
        bounded = BoundedFile(output / '0.h5', quota)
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


def validate_gate(result, expected):
    if result.get('status') != 'PASS' or any(result.get(k) != 0 for k in
            ('missing_count', 'unexpected_count', 'duplicate_identity_count', 'unmapped_count')):
        raise ValueError('corrected checker identity failure')
    if (result['targets_expected'] != expected['target_count'] or result['targets_actual'] != expected['target_count']
        or result['expected_ego_training_targets'] != expected['expected_ego_training_targets']
        or result['expected_ego_training_targets_present'] != expected['expected_ego_training_targets']
        or result['scene_sdc_status'] != 'PASS'
        or result['scene_sdc_mappings_expected'] != expected['anchor_count']
        or result['scene_sdc_mappings_passed'] != expected['anchor_count']):
        raise ValueError('dynamic target/SDC counts differ from A')
    rows = result['identity_count_table']
    if len(rows) != expected['target_count'] or any(r['expected'] != 1 or r['actual'] != 1 for r in rows):
        raise ValueError('incomplete exact target count evidence')
    if len(result['scene_sdc_evidence']) != expected['anchor_count'] or not all(r['pass'] for r in result['scene_sdc_evidence']):
        raise ValueError('incomplete independent SDC evidence')


def execute(plan, batch, token, plan_sha, approval=None, approval_sha=None):
    if plan['mode'] not in ('REAL_SNAPSHOT_ISOLATION', 'PRODUCTION') or plan.get('replace_before_run'):
        raise ValueError('only concrete isolation or externally approved production is enabled')
    if any(plan['authorization'].get(k) is not False for k in ('production', 'continuation', 'wayformer', 'full_h5', 'training')):
        raise ValueError('runtime must not assert its own authorization')
    if plan['mode'] == 'PRODUCTION':
        approval_evidence = validate_production(plan, batch, approval, approval_sha, Path(__file__))
    else:
        if approval is not None or approval_sha is not None:
            raise ValueError('isolation does not consume production approval')
        approval_evidence = {'mode': 'REAL_SNAPSHOT_ISOLATION', 'production_authorized': False}
    if batch.get('model_window_frames') != 81:
        raise ValueError('registered sample model window must be 81 frames')
    cohort_evidence = validate_cohort(plan, batch)
    if Path(sys.prefix).name != 'unitraj_cu128' or Path(sys.executable).resolve() != Path(plan['python']).resolve():
        raise ValueError('must run under explicitly bound unitraj_cu128 Python')
    for name, digest in plan['code_sha256'].items():
        if Path(name).name != name or file_sha256(Path(__file__).parent / name) != digest:
            raise ValueError('deployed code hash mismatch: ' + name)
    required = {'run_dynamic_autobot_sample.py', 'corrected_target_gate.py', 'frozen_sample_expectations.py',
                'reservation_semantics_v1.py', 'native_h5_ledger_adapter.py', 'ledger_client.py',
                'external_approval_contract.py'}
    if set(plan['code_sha256']) != required or plan['code_sha256']['corrected_target_gate.py'] != CHECKER_SHA:
        raise ValueError('incomplete code binding')
    raw = load_json(read_bound(plan['ledger_config'], 'ledger config'))
    output = validate_boundary(plan, batch, raw, approval_evidence)
    if raw['allocation_quantum_bytes'] != 4096 or raw['per_artifact_allocation_margin_bytes'] != 65536:
        raise ValueError('C sizing configuration mismatch')
    sample, expected, members = expectations(batch)
    scenario_root, mapping, names = native_inputs(batch, sample, members)
    limits = limits_for(expected['target_count'], plan['limits'])
    if batch['logical_limit_bytes'] != limits['logical_limit_bytes'] or batch['reservation_bytes'] != limits['reservation_bytes']:
        raise ValueError('bound logical/reservation quantities mismatch')
    unitraj_root = Path(plan['unitraj']['root']).resolve(strict=True)
    if subprocess.check_output(['git', '-C', str(unitraj_root), 'rev-parse', 'HEAD'], text=True).strip() != COMMIT:
        raise ValueError('deployed UniTraj commit mismatch')
    for relative, digest in plan['unitraj']['source_sha256'].items():
        if not inside(unitraj_root / relative, unitraj_root) or file_sha256(unitraj_root / relative) != digest:
            raise ValueError('deployed UniTraj source hash mismatch')
    if plan['unitraj']['source_sha256'].get('unitraj/datasets/base_dataset.py') not in BASE_HASHES:
        raise ValueError('explicit worker patch mismatch')
    if 'unitraj/datasets/autobot_dataset.py' not in plan['unitraj']['source_sha256']:
        raise ValueError('deployed AutoBot source hash required')
    client = LedgerClient(raw['endpoint'])
    session = LedgerBackedWriterSession(client, token, output, 4096, 65536)
    receipt = {'schema': 'task-e-dynamic-autobot-result-v1', 'batch_id': batch['batch_id'],
               'model': 'autobot', 'plan_sha256': plan_sha, 'limits': limits,
               'cohort_binding': cohort_evidence,
               'external_authorization': approval_evidence,
               'batch_artifact_root': str(no_link_realpath(batch['batch_artifact_root'])),
               'sample_sha256': batch['sample']['sha256'], 'a_sha256': batch['a_targets']['sha256'],
               'writer_sha256': file_sha256(Path(__file__)), 'checker_returncode': None,
               'checker': None, 'workers': 1, 'threads': 1, 'gpu': False, 'pid': os.getpid()}
    quota = Quota(output, limits)
    try:
        receipt['write_authorization'] = session.before_chunk(limits['logical_limit_bytes'])
        output.mkdir()
        work = output / '.work'
        for directory in (work, work / 'tmp', work / 'mpl', work / 'cache'):
            directory.mkdir()
        os.environ.update(ENV)
        os.environ.update({'TMPDIR': str(work / 'tmp'), 'TMP': str(work / 'tmp'), 'TEMP': str(work / 'tmp'),
                           'MPLCONFIGDIR': str(work / 'mpl'), 'XDG_CACHE_HOME': str(work / 'cache')})
        quota.write_new(output / 'writer_identity.json', json.dumps({
            'pid': os.getpid(), 'proc_stat_field_22': int(Path('/proc/self/stat').read_text().rsplit(')', 1)[1].split()[19]),
            'script_path': str(Path(__file__).resolve()), 'script_sha256': receipt['writer_sha256'],
        }, sort_keys=True).encode())
        # Native progress/warnings are retained in the same accounted root.
        log = io.StringIO()
        try:
            with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
                result = native_write(unitraj_root, output, work, scenario_root, mapping, names, batch['batch_id'], quota)
        finally:
            quota.write_new(output / 'native.log', log.getvalue().encode())
        if len(result) != expected['target_count']:
            raise ValueError('native writer record count differs from frozen A')
        quota.write_new(output / 'file_list.pkl', pickle.dumps(result, protocol=pickle.HIGHEST_PROTOCOL))
        check_batch = dict(batch)
        check_batch['target_artifact'] = {**binding(output / '0.h5'), 'format': 'native_h5'}
        check_plan = {'mode': ('READ_ONLY_PRODUCTION' if plan['mode'] == 'PRODUCTION'
                               else 'REAL_SNAPSHOT_ISOLATION'), 'batches': [check_batch]}
        check_plan_path = output / 'checker_plan.json'
        quota.write_new(check_plan_path, json.dumps(check_plan, sort_keys=True).encode())
        checker = Path(__file__).parent / 'corrected_target_gate.py'
        run = subprocess.run([sys.executable, '-B', str(checker), '--plan', str(check_plan_path),
                              '--plan-sha256', file_sha256(check_plan_path), '--batch-id', batch['batch_id']],
                             stdin=subprocess.DEVNULL, capture_output=True, text=True,
                             env=dict(os.environ), timeout=int(plan['checker_timeout_seconds']), check=False)
        receipt['checker_returncode'] = run.returncode
        quota.write_new(output / 'checker.stdout.json', run.stdout.encode())
        quota.write_new(output / 'checker.stderr', run.stderr.encode())
        receipt['checker_evidence'] = {'stdout': binding(output / 'checker.stdout.json'),
                                       'stderr': binding(output / 'checker.stderr'),
                                       'plan': binding(check_plan_path)}
        try:
            receipt['checker'] = json.loads(run.stdout)
        except ValueError:
            pass
        if run.returncode != 0:
            raise RuntimeError('corrected checker exited {}'.format(run.returncode))
        checked = json.loads(run.stdout)
        receipt['checker'] = checked
        execution = checked['checker_execution']
        if execution['code_sha256'] != CHECKER_SHA or execution['plan_sha256'] != file_sha256(check_plan_path):
            raise ValueError('checker execution evidence mismatch')
        validate_gate(checked, expected)
        receipt['h5'] = binding(output / '0.h5')
        receipt['status'] = 'CHECKER_PASS_PENDING_COMMIT'
        quota.write_new(output / 'gate_report.json', json.dumps(receipt, sort_keys=True).encode())
        quota.check()
        receipt['commit'] = session.commit()
        receipt['actual_bytes'] = {
            'h5_logical_bytes': (output / '0.h5').stat().st_size,
            'output_logical_bytes': sum(p.stat().st_size for p in output.rglob('*') if p.is_file()),
            'output_allocated_bytes': tree_allocated_bytes(output),
        }
        receipt['status'], receipt['exit_code'] = 'PASS', 0
        # Do not write into the committed root. D persists this stdout in its own accounted log.
        return receipt, 0
    except BaseException as exc:
        receipt.update(status='FAIL', exit_code=1, error='{}: {}'.format(type(exc).__name__, exc))
        try:
            receipt['hold'] = session.hold(receipt['error'][:1000])
            receipt['held_state'] = 'HELD_CONFIRMED'
        except Exception as hold_exc:
            receipt['held_state'] = 'HELD_UNCONFIRMED_STOP_AND_RECONCILE'
            receipt['hold_error'] = str(hold_exc)
        return receipt, 1


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--plan', type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    parser.add_argument('--batch-id', required=True)
    parser.add_argument('--reservation-token', required=True)
    parser.add_argument('--approval', type=Path)
    parser.add_argument('--approval-sha256')
    args = parser.parse_args()
    try:
        if file_sha256(args.plan) != args.plan_sha256:
            raise ValueError('plan hash mismatch')
        plan = load_json(args.plan)
        rows = [b for b in plan['batches'] if b['batch_id'] == args.batch_id]
        if len(rows) != 1:
            raise ValueError('batch ID missing or ambiguous')
        result, code = execute(plan, rows[0], args.reservation_token, args.plan_sha256,
                               args.approval, args.approval_sha256)
    except Exception as exc:
        result, code = {'status': 'PREFLIGHT_REJECTED', 'exit_code': 2, 'error': str(exc),
                        'writer_started': False, 'reservation_action': 'D_MUST_HOLD_EXISTING_TOKEN_NO_AUTOCLOSE'}, 2
    print(json.dumps(result, sort_keys=True), flush=True)
    return code


if __name__ == '__main__':
    raise SystemExit(main())
