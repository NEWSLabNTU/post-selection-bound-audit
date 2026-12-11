#!/usr/bin/env python3
"""CL133 B1 dev H5 rebuild on 241 (single process, CPU).

Native path unchanged: the CL61 writer entry run_full_autobot_h5.py (e7f999e0) is imported and its load_writer,
load_provenance_base, guarded_reader and check_provenance are called as-is; records come from the unchanged E writer
run_dynamic_autobot_sample.native_write (74afc0e0) -> AutoBotDataset.process_data_chunk, with the provenance base
dataset replaced by the CL133 copy (8eb457b6 + one line: ego exempt from the moving-distance condition, 651d3030).

Differences from the 243 dev-v1 run (all outside record values; listed in REPORT_CL133 §7):
  1. metadrive / scenarionet are imported from source copies under /home/thsxw/cl133/src (sys.path, this process only);
  2. scene paths of the bound manifest (31a32838) are re-rooted in memory from 243 to 241; every scene is still SHA-checked
     against the manifest before the native read and metadata.scenario_id after it (guarded_reader, unchanged);
  3. corrected_target_gate is not run (its expected ego count follows the old filter); CL133 acceptance replaces it;
  4. no ledger / reservation; runtime dir under /home/thsxw/cl133/work instead of a tmpfs.
Usage: run_cl133_b1.py PLAN.json PLAN_SHA256
"""
import collections
import contextlib
import hashlib
import importlib.util
import io
import json
import os
import pickle
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
OLD_PREFIX = '/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/'
MANIFEST_FIELDS = {'recording_id', 'actual_anchor_timestamp_us', 'scenario_id', 'export_name', 'path', 'sha256'}


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def bound(b, label):
    if sha_file(b['path']) != b['sha256']:
        raise ValueError(label + ' SHA mismatch')
    return Path(b['path'])


def main(argv):
    plan_path, plan_sha = argv[1], argv[2]
    if sha_file(plan_path) != plan_sha:
        raise SystemExit('plan SHA mismatch')
    plan = json.loads(Path(plan_path).read_text(encoding='utf-8'))
    work = Path(plan['work_dir'])
    output = Path(plan['output_root'])
    # runtime env before any heavy import (same values as E's ENV; caches into the task work dir)
    env = {'CUDA_VISIBLE_DEVICES': '', 'OMP_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1',
           'NUMEXPR_NUM_THREADS': '1', 'VECLIB_MAXIMUM_THREADS': '1', 'PYTHONDONTWRITEBYTECODE': '1',
           'MPLCONFIGDIR': str(work / 'mpl'), 'XDG_CACHE_HOME': str(work / 'cache'), 'TMPDIR': str(work / 'tmp'),
           'NUMBA_CACHE_DIR': str(work / 'numba')}
    for k, v in env.items():
        if os.environ.get(k) != v:
            raise SystemExit('launcher must set %s=%s' % (k, v))
    if Path(sys.executable) != Path(plan['python']):
        raise SystemExit('must run under the bound python')
    # strict guard: no network, no writes outside the product dir and the task work dir
    guard_path = bound(plan['guard'], 'cl133_guard.py')
    gspec = importlib.util.spec_from_file_location('cl133_guard', str(guard_path))
    G = importlib.util.module_from_spec(gspec)
    gspec.loader.exec_module(G)
    G.install([str(output), str(work)], strict=True)
    for sub in ('tmp', 'mpl', 'cache', 'numba'):
        (work / sub).mkdir(parents=True, exist_ok=True)
    # source copies first on sys.path (this process only)
    for item in plan['source_roots']:
        sys.path.insert(0, item)
    t0 = time.time()
    entry_path = bound(plan['cl61_entry'], 'run_full_autobot_h5.py')
    spec = importlib.util.spec_from_file_location('cl61_full_entry', str(entry_path))
    F = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(F)
    W = F.load_writer(plan)                                     # E package SHA-checked (7 files) + version pins
    if json.loads(bound(plan['read_config'], 'read config').read_text(encoding='utf-8')) != W.CONFIG:
        raise SystemExit('read config differs from the frozen AutoBot CONFIG')
    # bound manifest, re-rooted in memory
    doc = json.loads(bound(plan['scene_manifest'], 'scene manifest').read_text(encoding='utf-8'))
    if doc.get('batch_id') != plan['batch_id']:
        raise SystemExit('manifest batch mismatch')
    root = Path(plan['scenario_root'])
    rows, keys = collections.OrderedDict(), set()
    for r in doc['scenes']:
        if set(r) != MANIFEST_FIELDS or type(r['actual_anchor_timestamp_us']) is not int:
            raise SystemExit('unexpected manifest row')
        if not r['path'].startswith(OLD_PREFIX) or r['export_name'] != 'sd_nuplan_v1.1_%s.pkl' % r['scenario_id']:
            raise SystemExit('unexpected manifest path/name: ' + r['export_name'])
        r = dict(r, path=str(root) + '/' + r['path'][len(OLD_PREFIX):])
        key = (r['recording_id'], r['actual_anchor_timestamp_us'])
        if key in keys or r['export_name'] in rows:
            raise SystemExit('duplicate manifest identity')
        if W.no_link_realpath(r['path']) != Path(r['path']):
            raise SystemExit('scene path not normalized/link-free')
        keys.add(key)
        rows[r['export_name']] = r
    if len(rows) != plan['expected_scene_count']:
        raise SystemExit('manifest size differs from plan')
    mapping = pickle.loads(bound(plan['dataset_mapping'], 'dataset mapping').read_bytes())
    if Path(plan['dataset_mapping']['path']) != root / 'dataset_mapping.pkl' or set(mapping) != set(rows):
        raise SystemExit('mapping location/keys differ')
    for name, r in rows.items():
        if W.no_link_realpath(root / mapping[name] / name) != Path(r['path']):
            raise SystemExit('mapping target differs: ' + name)
    base = F.load_provenance_base(plan)                         # UniTraj sources + CL133 provenance copy SHA-checked
    loaded = {m: getattr(sys.modules.get(m), '__file__', None) for m in
              ('metadrive', 'metadrive.scenario.scenario_description', 'scenarionet', 'scenarionet.common_utils',
               'unitraj.datasets.base_dataset', 'unitraj.datasets.common_utils', 'unitraj.datasets.types',
               'unitraj.utils.visualization')}
    allowed = tuple(plan['source_roots']) + (plan['unitraj_root'], str(Path(plan['provenance_base_dataset']['path']).parent))
    bad = {m: f for m, f in loaded.items() if f is None or not str(f).startswith(allowed)}
    if bad:
        raise SystemExit('module resolved outside the allowed roots: %r' % bad)
    # output: new, empty, created here
    if output.exists():
        raise SystemExit('output exists: %s' % output)
    output.mkdir()
    limits = {'logical_limit_bytes': plan['limit_bytes'], 'auxiliary_limit_bytes': 512 * 1024 * 1024,
              'h5_limit_bytes': plan['limit_bytes'], 'reservation_bytes': plan['limit_bytes']}
    quota = W.Quota(output, limits)
    receipt = {'schema': 'cl133-b1-dev-h5-receipt-v1', 'batch_id': plan['batch_id'], 'plan_sha256': plan_sha,
               'entry_sha256': sha_file(__file__), 'cl61_entry_sha256': plan['cl61_entry']['sha256'],
               'writer_sha256': F.WRITER_SHA, 'provenance_base_sha256': plan['provenance_base_dataset']['sha256'],
               'pid': os.getpid(), 'scenes': len(rows), 'modules': loaded}
    quota.write_new(output / 'writer_identity.json', json.dumps(
        {k: receipt[k] for k in ('pid', 'entry_sha256', 'cl61_entry_sha256', 'writer_sha256', 'provenance_base_sha256')},
        sort_keys=True).encode())
    counters = collections.Counter()
    native_read = base.read_scenario
    base.read_scenario = F.guarded_reader(native_read, W, rows, counters)
    log = io.StringIO()
    try:
        try:
            with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
                result = W.native_write(Path(plan['unitraj_root']), output, work, root, mapping, list(rows),
                                        plan['batch_id'], quota)
        finally:
            base.read_scenario = native_read
            quota.write_new(output / 'native.log', log.getvalue().encode())
        receipt['scene_reads_verified'] = counters['sha_and_scenario_id_verified']
        quota.write_new(output / 'file_list.pkl', pickle.dumps(result, protocol=pickle.HIGHEST_PROTOCOL))
        receipt['provenance'] = F.check_provenance(output, result)
        ok = receipt['provenance']['status'] == 'PASS' and receipt['scene_reads_verified'] == len(rows)
        receipt['h5'] = W.binding(output / '0.h5')
        receipt['provenance_jsonl'] = W.binding(output / 'provenance.jsonl')
        receipt['status'] = 'BUILT' if ok else 'FAIL'
    except BaseException as exc:
        receipt.update(status='FAIL', error='%s: %s' % (type(exc).__name__, exc))
    receipt['seconds'] = round(time.time() - t0, 1)
    quota.write_new(output / 'build_receipt.json', json.dumps(receipt, sort_keys=True, indent=1).encode())
    print(json.dumps(receipt, sort_keys=True), flush=True)
    return 0 if receipt['status'] == 'BUILT' else 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
