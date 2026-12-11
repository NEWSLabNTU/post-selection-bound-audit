#!/usr/bin/env python3
"""CL680 MTR training-input build for one nuPlan batch (CL678 pilot, scheme B).

Derived from CL447 run_full_wayformer_h5.py (10f28c94...) + wf_native.py (cb660212...).  Per ruling CL679 item 6 the
scene -> sample processing is the deployed UniTraj code called as-is:
  unitraj.datasets.MTR_dataset.MTRDataset (empty subclass of BaseDataset), BaseDataset.process_data_chunk(0)
  -> read_scenario / preprocess / process / postprocess, native h5py.File(cache_path/0.h5, 'w').
Kept from CL447 unchanged in meaning: the package stubs for `unitraj` and `unitraj.datasets` (so the package
__init__ files that pull in the models are not executed), the tmp/0.pkl tuple (scenario_root, mapping, names,
batch_id + '_sample'), the allow-list from the bound scene manifest in manifest order, and the guarded reader
(scene SHA before the native read, scenario_id after it; the native read itself unchanged).
Dropped from CL447 (not data-producing): the E-package writer W (Quota/BoundedFile fileobj H5), the provenance copy
of base_dataset (8eb457b6, a modified copy, not allowed by CL679 item 6), the target checker and supervisor shell.
The sample set therefore comes from the scene files' own tracks_to_predict through the native filters, exactly as
in the Wayformer build; P1 compares it with the Wayformer batch file list.
usage: python -B mtr_build.py PLAN_JSON PLAN_SHA256      (exit 0 = built, 1 = failed after start, 2 = preflight)
"""
import collections
import contextlib
import hashlib
import io
import json
import os
import pickle
import sys
import time
import types
from pathlib import Path

sys.dont_write_bytecode = True
MANIFEST_FIELDS = {'recording_id', 'actual_anchor_timestamp_us', 'scenario_id', 'export_name', 'path', 'sha256'}


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def bound(b, label):
    p = Path(b['path'])
    got = sha_file(p)
    if got != b['sha256']:
        raise ValueError('%s SHA mismatch: %s' % (label, got))
    return p


def link_free(path):
    p = Path(os.path.abspath(path))
    if Path(os.path.realpath(p)) != p:
        raise ValueError('path is not link-free/normalized: %s' % path)
    return p


def allowlist(plan):
    doc = json.loads(bound(plan['scene_manifest'], 'scene manifest').read_text(encoding='utf-8'))
    if doc.get('batch_id') != plan['batch_id']:
        raise ValueError('scene manifest batch mismatch')
    rows, keys = collections.OrderedDict(), set()
    for row in doc['scenes']:
        if set(row) != MANIFEST_FIELDS:
            raise ValueError('unexpected scene manifest row')
        name = row['export_name']
        key = (row['recording_id'], row['actual_anchor_timestamp_us'])
        if name != 'sd_nuplan_v1.1_%s.pkl' % row['scenario_id'] or Path(row['path']).name != name:
            raise ValueError('export/scenario/path name mismatch')
        if key in keys or name in rows:
            raise ValueError('duplicate scene identity/name')
        keys.add(key)
        rows[name] = row
    if len(rows) != plan['expected_scene_count']:
        raise ValueError('allow-list size %d differs from plan' % len(rows))
    root = link_free(plan['scenario_root'])
    mapping_path = bound(plan['dataset_mapping'], 'dataset mapping')
    if mapping_path != root / 'dataset_mapping.pkl':
        raise ValueError('mapping must sit in the scenario root')
    mapping = pickle.loads(mapping_path.read_bytes())
    if not isinstance(mapping, dict) or set(mapping) != set(rows):
        raise ValueError('mapping keys differ from the allow-list')
    for name, row in rows.items():
        rel = mapping[name]
        if not isinstance(rel, str) or Path(rel).is_absolute():
            raise ValueError('mapping must hold relative directories')
        if Path(os.path.realpath(root / rel / name)) != Path(row['path']):
            raise ValueError('mapping target differs from allow-list path: ' + name)
    return root, mapping, rows


def guarded_reader(native_read, rows, counters):
    def read_scenario(data_path, mapping, file_name):
        row = rows[file_name]
        path = Path(os.path.realpath(Path(data_path) / mapping[file_name] / file_name))
        if path != Path(row['path']):
            raise ValueError('scene path differs from allow-list: ' + file_name)
        before = os.stat(path)
        if sha_file(path) != row['sha256']:
            raise ValueError('scene SHA differs from allow-list: ' + file_name)
        scenario = native_read(data_path, mapping, file_name)
        after = os.stat(path)
        if (before.st_ino, before.st_size, before.st_mtime_ns) != (after.st_ino, after.st_size, after.st_mtime_ns):
            raise ValueError('scene changed during read: ' + file_name)
        if str(scenario['metadata']['scenario_id']) != row['scenario_id']:
            raise ValueError('metadata.scenario_id differs from allow-list: ' + file_name)
        counters['sha_and_scenario_id_verified'] += 1
        return scenario
    return read_scenario


def stub_and_import(root):
    sys.path.insert(0, str(root))
    for name, path in (('unitraj', root / 'unitraj'), ('unitraj.datasets', root / 'unitraj/datasets')):
        module = types.ModuleType(name)
        module.__path__, module.__package__ = [str(path)], name
        sys.modules[name] = module
    import unitraj.datasets.base_dataset as base
    from unitraj.datasets.MTR_dataset import MTRDataset
    return base, MTRDataset


def imported_sources(root):
    """Every module file actually imported from the UniTraj tree, MetaDrive, ScenarioNet (path + SHA)."""
    out = {}
    for name, mod in sorted(sys.modules.items()):
        f = getattr(mod, '__file__', None)
        if not f:
            continue
        f = os.path.realpath(f)
        if f.startswith(str(root) + '/') or '/MetaDrive/' in f or '/ScenarioNet/' in f:
            out[name] = {'path': f, 'sha256': sha_file(f)}
    return out


def main(argv):
    t0 = time.time()
    try:
        plan_path = Path(argv[1])
        if sha_file(plan_path) != argv[2]:
            raise ValueError('plan SHA mismatch')
        plan = json.loads(plan_path.read_text(encoding='utf-8'))
        if Path(sys.executable).resolve() != Path(plan['python']).resolve():
            raise ValueError('must run under the bound python')
        root = link_free(plan['unitraj_root'])
        for rel, digest in plan['unitraj_source_sha256'].items():
            if sha_file(root / rel) != digest:
                raise ValueError('UniTraj source SHA mismatch: ' + rel)
        cfg = json.loads(bound(plan['read_config'], 'read config').read_text(encoding='utf-8'))
        output = link_free(plan['output_root'])
        if not output.is_dir() or any(output.iterdir()):
            raise ValueError('product dir must exist and be empty')
        work = link_free(plan['work_dir'])
        if not work.is_dir() or any(work.iterdir()) or output in work.parents or work in output.parents:
            raise ValueError('work dir must exist, be empty and sit outside the product dir')
        scenario_root, mapping, rows = allowlist(plan)
        names = list(rows)
    except Exception as exc:
        print(json.dumps({'status': 'PREFLIGHT_REJECTED', 'exit_code': 2, 'error': '%s: %s' % (type(exc).__name__, exc)}), flush=True)
        return 2
    receipt = {'schema': 'cl680-mtr-build-receipt-v1', 'batch_id': plan['batch_id'], 'plan_sha256': argv[2],
               'entry_sha256': sha_file(__file__), 'read_config_sha256': plan['read_config']['sha256'], 'pid': os.getpid(),
               'scenes': len(names), 'mode': plan.get('mode', 'FULL')}
    try:
        if plan.get('smoke_scene_count'):
            names = names[:int(plan['smoke_scene_count'])]
            receipt['scenes'] = len(names)
        base, MTRDataset = stub_and_import(root)
        from omegaconf import OmegaConf
        (work / 'tmp').mkdir()
        counters = collections.Counter()
        native_read = base.read_scenario
        base.read_scenario = guarded_reader(native_read, rows, counters)
        ds = MTRDataset.__new__(MTRDataset)
        ds.config, ds.is_validation, ds.starting_frame = OmegaConf.create(cfg), False, 0
        ds.cache_path, ds.data_loaded_memory, ds.file_cache = str(output), [], {}
        with open(work / 'tmp/0.pkl', 'xb') as f:
            pickle.dump((str(scenario_root), mapping, names, plan['batch_id'] + '_sample'), f, protocol=pickle.HIGHEST_PROTOCOL)
        log = io.StringIO()
        cwd = Path.cwd()
        t1 = time.time()
        try:
            os.chdir(work)
            with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
                result = ds.process_data_chunk(0)
        finally:
            os.chdir(cwd)
            base.read_scenario = native_read
            with open(output / 'native.log', 'x', encoding='utf-8') as f:
                f.write(log.getvalue())
        receipt['native_seconds'] = round(time.time() - t1, 1)
        with open(output / 'file_list.pkl', 'xb') as f:
            pickle.dump(result, f, protocol=pickle.HIGHEST_PROTOCOL)
        warn = [l for l in log.getvalue().splitlines() if l.startswith('Warning')]
        receipt.update(records=len(result), scene_reads_verified=counters['sha_and_scenario_id_verified'],
                       native_warning_lines=len(warn), native_warning_head=warn[:20],
                       imported_sources=imported_sources(root),
                       h5_sha256=sha_file(output / '0.h5'), h5_bytes=os.path.getsize(output / '0.h5'),
                       file_list_sha256=sha_file(output / 'file_list.pkl'))
        if receipt['scene_reads_verified'] != len(names):
            raise RuntimeError('not every listed scene went through the guarded read')
        receipt['status'], receipt['exit_code'] = 'BUILT', 0
    except BaseException as exc:
        receipt.update(status='FAIL', exit_code=1, error='%s: %s' % (type(exc).__name__, exc))
    receipt['entry_seconds'] = round(time.time() - t0, 1)
    try:
        with open(output / 'build_receipt.json', 'x', encoding='utf-8') as f:
            json.dump(receipt, f, sort_keys=True, indent=1)
    except BaseException as exc:
        receipt.update(status='FAIL', exit_code=1, receipt_write_error='%s: %s' % (type(exc).__name__, exc))
    print(json.dumps({k: v for k, v in receipt.items() if k != 'imported_sources'}, sort_keys=True), flush=True)
    return receipt['exit_code']


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
