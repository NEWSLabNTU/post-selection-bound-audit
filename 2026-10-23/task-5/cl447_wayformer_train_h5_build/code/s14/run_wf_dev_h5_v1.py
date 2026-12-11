#!/usr/bin/env python3
"""CL447 supplement 14: Wayformer development H5 on 241, one process, CPU.

Derived line for line from CL133's run_cl133_b1.py (00180434), which built the AutoBot development H5 on 241.
Differences, each because the model is Wayformer or because the paths are this task's:
  a. the bound entry is CL447's training writer run_full_wayformer_h5.py (10f28c94): its load_writer,
     load_provenance_base, guarded_reader and check_provenance (32 slots) are called as-is;
  b. records come from wf_native.native_write (cb660212) with the Wayformer CONFIG, which must equal the bound
     wayformer_read_config.json (the training build's) and the bound wayformer.yaml;
  c. the manifest's path prefix comes from the plan (the rehearsal uses the same code on train scenes);
  d. native.log stays in the product; only counts of its lines are put in the receipt (no line is printed).
Unchanged: provenance base 651d3030 (ego exempt from the moving-distance condition), E package, CL133 guard (strict),
manifest re-rooting in memory, scene SHA before and scenario_id after every native read, exclusive creation.
corrected_target_gate is not run (its expected ego count follows the old filter); the acceptance replaces it.
argv: PLAN.json PLAN_SHA256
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
MANIFEST_FIELDS = {'recording_id', 'actual_anchor_timestamp_us', 'scenario_id', 'export_name', 'path', 'sha256'}
LOG_CLASSES = (('warning_center_invalid_at_anchor', 'Warning: obj_idx='),
               ('warning_center_type', 'Warning: object type in data'),
               ('warning_no_center', 'Warning: no center objects'),
               ('warning_empty_map', 'Warning: empty HDMap'),
               ('warning_other', 'Warning:'))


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


def log_counts(text):
    n = collections.Counter(lines=0)
    for line in text.splitlines():
        n['lines'] += 1
        for name, head in LOG_CLASSES:
            if line.startswith(head):
                n[name] += 1
                break
    return dict(n)


def main(argv):
    plan_path, plan_sha = argv[1], argv[2]
    if sha_file(plan_path) != plan_sha:
        raise SystemExit('plan SHA mismatch')
    plan = json.loads(Path(plan_path).read_text(encoding='utf-8'))
    work = Path(plan['work_dir'])
    output = Path(plan['output_root'])
    env = {'CUDA_VISIBLE_DEVICES': '', 'OMP_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1',
           'NUMEXPR_NUM_THREADS': '1', 'VECLIB_MAXIMUM_THREADS': '1', 'PYTHONDONTWRITEBYTECODE': '1',
           'MPLCONFIGDIR': str(work / 'mpl'), 'XDG_CACHE_HOME': str(work / 'cache'), 'TMPDIR': str(work / 'tmp'),
           'NUMBA_CACHE_DIR': str(work / 'numba')}
    for k, v in env.items():
        if os.environ.get(k) != v:
            raise SystemExit('launcher must set %s=%s' % (k, v))
    if Path(sys.executable) != Path(plan['python']):
        raise SystemExit('must run under the bound python')
    guard_path = bound(plan['guard'], 'cl133_guard.py')
    gspec = importlib.util.spec_from_file_location('cl133_guard', str(guard_path))
    G = importlib.util.module_from_spec(gspec)
    gspec.loader.exec_module(G)
    events = G.install([str(output), str(work)], strict=True)
    for sub in ('tmp', 'mpl', 'cache', 'numba'):
        (work / sub).mkdir(parents=True, exist_ok=True)
    for item in plan['source_roots']:
        sys.path.insert(0, item)
    t0 = time.time()
    entry_path = bound(plan['wf_entry'], 'run_full_wayformer_h5.py')
    spec = importlib.util.spec_from_file_location('cl447_full_entry', str(entry_path))
    F = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(F)
    W, WF = F.load_writer(plan)                                 # E package (7 files) and wf_native SHA-checked
    cfg = WF.make_config(W)
    WF.check_yaml(plan['unitraj_root'], cfg)
    if json.loads(bound(plan['read_config'], 'read config').read_text(encoding='utf-8')) != cfg:
        raise SystemExit('read config differs from the Wayformer CONFIG of the training build')
    doc = json.loads(bound(plan['scene_manifest'], 'scene manifest').read_text(encoding='utf-8'))
    if doc.get('batch_id') != plan['batch_id']:
        raise SystemExit('manifest batch mismatch')
    prefix = plan['manifest_path_prefix']
    root = Path(plan['scenario_root'])
    rows, keys = collections.OrderedDict(), set()
    for r in doc['scenes']:
        if set(r) != MANIFEST_FIELDS or type(r['actual_anchor_timestamp_us']) is not int:
            raise SystemExit('unexpected manifest row')
        if not r['path'].startswith(prefix) or r['export_name'] != 'sd_nuplan_v1.1_%s.pkl' % r['scenario_id']:
            raise SystemExit('unexpected manifest path/name: ' + r['export_name'])
        r = dict(r, path=str(root) + '/' + r['path'][len(prefix):])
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
    if loaded['unitraj.datasets.base_dataset'] != plan['provenance_base_dataset']['path']:
        raise SystemExit('the dataset base is not the bound provenance copy')
    if output.exists():
        raise SystemExit('output exists: %s' % output)
    output.mkdir()
    limits = {'logical_limit_bytes': plan['limit_bytes'], 'auxiliary_limit_bytes': 512 * 1024 * 1024,
              'h5_limit_bytes': plan['limit_bytes'], 'reservation_bytes': plan['limit_bytes']}
    quota = W.Quota(output, limits)
    receipt = {'schema': 'cl447-s14-wayformer-dev-h5-receipt-v1', 'model': 'wayformer', 'batch_id': plan['batch_id'],
               'plan_sha256': plan_sha, 'entry_sha256': sha_file(__file__),
               'wf_entry_sha256': plan['wf_entry']['sha256'], 'wf_native_sha256': plan['wf_native']['sha256'],
               'writer_sha256': F.WRITER_SHA, 'provenance_base_sha256': plan['provenance_base_dataset']['sha256'],
               'read_config_sha256': plan['read_config']['sha256'], 'config_diff_vs_autobot': WF.config_diff(W, cfg),
               'pid': os.getpid(), 'scenes': len(rows), 'modules': loaded}
    quota.write_new(output / 'writer_identity.json', json.dumps(
        {k: receipt[k] for k in ('pid', 'entry_sha256', 'wf_entry_sha256', 'wf_native_sha256', 'writer_sha256',
                                 'provenance_base_sha256', 'read_config_sha256')}, sort_keys=True).encode())
    counters = collections.Counter()
    native_read = base.read_scenario
    base.read_scenario = F.guarded_reader(native_read, W, rows, counters)
    log = io.StringIO()
    try:
        try:
            with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
                result = WF.native_write(W, cfg, Path(plan['unitraj_root']), output, work, root, mapping, list(rows),
                                         plan['batch_id'], quota)
        finally:
            base.read_scenario = native_read
            quota.write_new(output / 'native.log', log.getvalue().encode())
            receipt['native_log_line_counts'] = log_counts(log.getvalue())
        receipt['scene_reads_verified'] = counters['sha_and_scenario_id_verified']
        quota.write_new(output / 'file_list.pkl', pickle.dumps(result, protocol=pickle.HIGHEST_PROTOCOL))
        receipt['provenance'] = F.check_provenance(output, result, WF.WF_SLOTS)
        receipt['wayformer_dataset_module'] = sys.modules['unitraj.datasets.wayformer_dataset'].__file__
        ok = receipt['provenance']['status'] == 'PASS' and receipt['scene_reads_verified'] == len(rows)
        receipt['h5'] = W.binding(output / '0.h5')
        receipt['provenance_jsonl'] = W.binding(output / 'provenance.jsonl')
        receipt['file_list'] = W.binding(output / 'file_list.pkl')
        receipt['native_log'] = W.binding(output / 'native.log')
        receipt['status'] = 'BUILT' if ok else 'FAIL'
    except BaseException as exc:
        receipt.update(status='FAIL', error='%s: %s' % (type(exc).__name__, exc))
    receipt['guard_events'] = dict(collections.Counter('%s:%s' % (e[0], e[1]) for e in events))
    receipt['seconds'] = round(time.time() - t0, 1)
    quota.write_new(output / 'build_receipt.json', json.dumps(receipt, sort_keys=True, indent=1).encode())
    print(json.dumps(receipt, sort_keys=True), flush=True)
    return 0 if receipt['status'] == 'BUILT' else 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
