#!/usr/bin/env python3
"""CL447 full-batch Wayformer H5 writer, derived line for line from run_full_autobot_h5.py (e7f999e0...).
Runs inside the unchanged supervisor shell; makes no ledger calls.

Differences from run_full_autobot_h5.py, each because the model is Wayformer:
  a. the native path is wf_native.native_write (WayformerDataset; W.CONFIG with model_name / max_num_agents /
     max_num_roads / max_points_per_lane from wayformer.yaml) instead of W.native_write;
  b. the read config must equal that Wayformer CONFIG (bound wayformer_read_config.json), not W.CONFIG;
  c. the provenance check expects 32 slots (K = 31 + target) instead of 15;
  d. unitraj_source_sha256 must bind wayformer_dataset.py (d2bb739f...).
Plus one mode the AutoBot full writer did not need because AutoBot's gate used another script:
  e. GATE mode (plan.gate_sample present): write only the frozen sample's scenes, in sample order, with the sample
     as the checker expectation (as W.execute did for the AutoBot gate); allow-list, mapping, A and checker unchanged.
Unchanged: the E package (W, checker dee55254, expectations), the guarded reader (scene SHA before, scenario_id
after), the provenance base copy (8eb457b6...), Quota / BoundedFile, the checker call and the error strings.
Exit 0 = gate PASS; 1 = written but a check failed; 2 = preflight rejected (nothing written)."""
import collections
import contextlib
import csv
import gzip
import hashlib
import importlib.util
import io
import json
import os
import pickle
import subprocess
import sys
import types
from pathlib import Path

sys.dont_write_bytecode = True

E_FILES = ('run_dynamic_autobot_sample.py', 'corrected_target_gate.py', 'frozen_sample_expectations.py',
           'reservation_semantics_v1.py', 'native_h5_ledger_adapter.py', 'ledger_client.py',
           'external_approval_contract.py')
WRITER_SHA = '74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c'
CHECKER_SHA = 'dee552547910bbef51bc5eaf9fd0af4edcf87139862304a186fa20021a10d14f'
BASE_SHA = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
AUX_LIMIT = 512 * 1024 * 1024
MANIFEST_FIELDS = {'recording_id', 'actual_anchor_timestamp_us', 'scenario_id', 'export_name', 'path', 'sha256'}


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def bound(binding, label):
    path = Path(binding['path'])
    if sha_file(path) != binding['sha256']:
        raise ValueError(label + ' SHA mismatch')
    return path


def load_writer(plan):
    """Verify and import the unchanged E package (W and its helpers), then wf_native from the bound code dir."""
    e_dir = Path(plan['e_dir'])
    for name in E_FILES:
        if sha_file(e_dir / name) != plan['e_sha256'][name]:
            raise ValueError('E package SHA mismatch: ' + name)
    if plan['e_sha256']['run_dynamic_autobot_sample.py'] != WRITER_SHA or plan['e_sha256']['corrected_target_gate.py'] != CHECKER_SHA:
        raise ValueError('unregistered E writer/checker version')
    sys.path.insert(0, str(e_dir))
    import run_dynamic_autobot_sample as W
    wf_path = Path(plan['wf_native']['path'])
    if sha_file(wf_path) != plan['wf_native']['sha256']:
        raise ValueError('wf_native SHA mismatch')
    spec = importlib.util.spec_from_file_location('wf_native', str(wf_path))
    WF = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(WF)
    return W, WF


def load_provenance_base(plan):
    """Stub the unitraj packages exactly like W.native_write, then install the provenance copy
    under the module name the dataset module will import (sys.modules hit), so wayformer_dataset subclasses it."""
    root = Path(plan['unitraj_root'])
    for rel, digest in plan['unitraj_source_sha256'].items():
        if sha_file(root / rel) != digest:
            raise ValueError('UniTraj source SHA mismatch: ' + rel)
    if plan['unitraj_source_sha256'].get('unitraj/datasets/base_dataset.py') != BASE_SHA:
        raise ValueError('bound native base_dataset must be c190bd89')
    if 'unitraj/datasets/wayformer_dataset.py' not in plan['unitraj_source_sha256']:
        raise ValueError('wayformer_dataset.py must be bound')
    prov = Path(plan['provenance_base_dataset']['path'])
    if sha_file(prov) != plan['provenance_base_dataset']['sha256']:
        raise ValueError('provenance base_dataset SHA mismatch')
    sys.path.insert(0, str(root))
    for name, path in (('unitraj', root / 'unitraj'), ('unitraj.datasets', root / 'unitraj/datasets')):
        module = types.ModuleType(name)
        module.__path__, module.__package__ = [str(path)], name
        sys.modules[name] = module
    spec = importlib.util.spec_from_file_location('unitraj.datasets.base_dataset', str(prov))
    module = importlib.util.module_from_spec(spec)
    sys.modules['unitraj.datasets.base_dataset'] = module
    spec.loader.exec_module(module)
    return module


def allowlist(W, plan):
    doc = json.loads(bound(plan['scene_manifest'], 'scene manifest').read_text(encoding='utf-8'))
    if doc.get('batch_id') != plan['batch_id']:
        raise ValueError('scene manifest batch mismatch')
    rows, keys, names = collections.OrderedDict(), set(), set()
    for row in doc['scenes']:
        if set(row) != MANIFEST_FIELDS or type(row['actual_anchor_timestamp_us']) is not int:
            raise ValueError('unexpected scene manifest row')
        key = (row['recording_id'], row['actual_anchor_timestamp_us'])
        name = row['export_name']
        if name != 'sd_nuplan_v1.1_%s.pkl' % row['scenario_id'] or Path(row['path']).name != name:
            raise ValueError('export/scenario/path name mismatch')
        if key in keys or name in names:
            raise ValueError('duplicate scene identity/name')
        if W.no_link_realpath(row['path']) != Path(row['path']):
            raise ValueError('scene path is not normalized/link-free')
        keys.add(key)
        names.add(name)
        rows[name] = row
    if len(rows) != plan['expected_scene_count']:
        raise ValueError('allow-list size differs from plan')
    root = W.no_link_realpath(plan['scenario_root'])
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
        if W.no_link_realpath(root / rel / name) != Path(row['path']):
            raise ValueError('mapping target differs from allow-list path: ' + name)
    return root, mapping, rows


def full_sample(plan, rows):
    """Every allow-list identity with its complete A row fields (same fields the sample rows carry)."""
    wanted = collections.OrderedDict(((r['recording_id'], r['actual_anchor_timestamp_us']), None) for r in rows.values())
    a_path = bound(plan['a_targets'], 'A list')
    with gzip.open(a_path, 'rt', encoding='utf-8-sig', newline='') as handle:
        for x in csv.DictReader(handle):
            key = (x['recording_id'], int(x['actual_anchor_timestamp_us']))
            if key in wanted:
                if wanted[key] is not None:
                    raise ValueError('duplicate A identity')
                wanted[key] = {'recording_id': key[0], 'actual_anchor_timestamp_us': key[1],
                               'actual_anchor_token': x['actual_anchor_token'],
                               'model_timestamps_sha256': x['model_timestamps_sha256'],
                               'eligible_vehicle_track_ids_json': x['eligible_vehicle_track_ids_json'],
                               'eligible_vehicle_target_count': int(x['eligible_vehicle_target_count'])}
    if any(v is None for v in wanted.values()):
        raise ValueError('allow-list identity absent from A')
    anchors = list(wanted.values())
    if plan.get('start_tokens'):  # batches without conversion_binding.json (first batch): bind start_token
        tokens = json.loads(bound(plan['start_tokens'], 'start token list').read_text(encoding='utf-8'))
        by_key = {(r['recording_id'], int(r['actual_anchor_timestamp_us'])): r for r in tokens['rows']}
        for anchor in anchors:
            row = by_key[(anchor['recording_id'], anchor['actual_anchor_timestamp_us'])]
            if row['actual_anchor_token'] != anchor['actual_anchor_token']:
                raise ValueError('start-token row differs from A')
            anchor['start_token'] = row['start_token']
    return {'batch_id': plan['batch_id'], 'anchors': anchors}, [[a['recording_id'], a['actual_anchor_timestamp_us']] for a in anchors]


def gate_names(plan, rows, sample):
    """GATE mode: the frozen sample's scenes, in sample order (as W.native_inputs orders them)."""
    by_key = {(r['recording_id'], r['actual_anchor_timestamp_us']): name for name, r in rows.items()}
    names = []
    for anchor in sample['anchors']:
        key = (str(anchor['recording_id']), int(anchor['actual_anchor_timestamp_us']))
        name = by_key.get(key)
        if name is None or name in names:
            raise ValueError('gate sample identity missing from / duplicated in the allow-list')
        if 'start_token' in anchor and name != 'sd_nuplan_v1.1_%s.pkl' % anchor['start_token']:
            raise ValueError('gate sample start_token differs from the allow-list scene')
        names.append(name)
    return names


def guarded_reader(native_read, W, rows, counters):
    """SHA before the native read, scenario_id after it; the native read itself is unchanged."""
    def read_scenario(data_path, mapping, file_name):
        row = rows[file_name]
        path = W.no_link_realpath(Path(data_path) / mapping[file_name] / file_name)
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


def check_provenance(output, result, slots_expected):
    """Every H5 group has exactly one provenance line with the same (scenario_id, center) and slot 0 == center."""
    import h5py
    lines = [json.loads(l) for l in (output / 'provenance.jsonl').read_text(encoding='utf-8').splitlines()]
    by_group = {}
    for line in lines:
        if line['group_name'] in by_group:
            raise ValueError('duplicate provenance group')
        by_group[line['group_name']] = line
    stats = collections.Counter()
    with h5py.File(output / '0.h5', 'r') as handle:
        groups = list(handle.keys())
        for name in groups:
            line = by_group.get(name)
            if line is None:
                stats['h5_group_without_provenance'] += 1
                continue
            sid = handle[name]['scenario_id'][()]
            cid = handle[name]['center_objects_id'][()]
            sid = sid.decode() if isinstance(sid, bytes) else str(sid)
            cid = cid.decode() if isinstance(cid, bytes) else str(cid)
            stats['pair_matches_h5'] += (sid, cid) == (line['scenario_id'], line['center_objects_id'])
            slots = line['slot_object_ids']
            stats['slot0_equals_center'] += slots[0] == line['center_objects_id']
            stats['padding_consistent'] += (len(slots) == slots_expected and 1 <= line['n_valid_slots'] <= slots_expected
                                            and all(s is not None for s in slots[:line['n_valid_slots']])
                                            and all(s is None for s in slots[line['n_valid_slots']:]))
            stats['n_valid_slots_gt_15'] += line['n_valid_slots'] > 15
    n = len(groups)
    ok = (n == len(lines) == len(result) and set(groups) == set(by_group) == set(result)
          and stats['pair_matches_h5'] == stats['slot0_equals_center'] == stats['padding_consistent'] == n
          and stats['h5_group_without_provenance'] == 0)
    return {'status': 'PASS' if ok else 'FAIL', 'h5_groups': n, 'provenance_lines': len(lines),
            'file_list_entries': len(result), 'slots_expected': slots_expected, **dict(stats)}


def prepare(plan_path, plan_sha):
    if sha_file(plan_path) != plan_sha:
        raise ValueError('plan SHA mismatch')
    whole = json.loads(Path(plan_path).read_text(encoding='utf-8'))
    plan = whole['writer']
    if Path(sys.executable).resolve() != Path(plan['python']).resolve():
        raise ValueError('must run under the bound python')
    W, WF = load_writer(plan)
    cfg = WF.make_config(W)
    WF.check_yaml(plan['unitraj_root'], cfg)
    if json.loads(bound(plan['read_config'], 'read config').read_text(encoding='utf-8')) != cfg:
        raise ValueError('read config differs from the Wayformer CONFIG')
    output = W.no_link_realpath(plan['output_root'])
    if not output.is_dir() or any(output.iterdir()):
        raise ValueError('product dir must exist (created by D) and be empty')
    work = Path(os.environ['CL61_WORK'])
    if output in work.parents or work in output.parents or not str(work).startswith('/tmp/'):
        raise ValueError('runtime must be under the tmpfs, outside the product dir')
    scenario_root, mapping, rows = allowlist(W, plan)
    sample, identities = full_sample(plan, rows)
    names = list(rows)
    if plan.get('gate_sample'):
        sample = json.loads(bound(plan['gate_sample'], 'gate sample').read_text(encoding='utf-8'))
        if sample.get('batch_id') != plan['batch_id']:
            raise ValueError('gate sample batch mismatch')
        names = gate_names(plan, rows, sample)
    base = load_provenance_base(plan)
    limits = {'logical_limit_bytes': plan['reservation_bytes'], 'auxiliary_limit_bytes': AUX_LIMIT,
              'h5_limit_bytes': plan['reservation_bytes'], 'reservation_bytes': plan['reservation_bytes']}
    quota = W.Quota(output, limits)
    return W, WF, cfg, base, output, work, scenario_root, mapping, rows, names, sample, identities, quota, limits


def main(argv):
    try:
        (W, WF, cfg, base, output, work, scenario_root, mapping, rows, names, sample, identities, quota,
         limits) = prepare(argv[1], os.environ['CL61_PLAN_SHA256'])
    except Exception as exc:
        print(json.dumps({'status': 'PREFLIGHT_REJECTED', 'exit_code': 2, 'error': '%s: %s' % (type(exc).__name__, exc)}),
              flush=True)
        return 2
    plan = json.loads(Path(argv[1]).read_text(encoding='utf-8'))['writer']
    gate = bool(plan.get('gate_sample'))
    receipt = {'schema': 'cl447-full-wayformer-h5-receipt-v1', 'model': 'wayformer', 'mode': 'GATE' if gate else 'FULL',
               'batch_id': plan['batch_id'], 'plan_sha256': os.environ['CL61_PLAN_SHA256'],
               'writer_sha256': WRITER_SHA, 'entry_sha256': sha_file(__file__), 'wf_native_sha256': plan['wf_native']['sha256'],
               'config_diff_vs_autobot': WF.config_diff(W, cfg), 'pid': os.getpid(),
               'scenes': len(names), 'allow_list_scenes': len(rows), 'limits': limits}
    sample_name = 'gate_sample.json' if gate else 'full_sample.json'
    try:
        quota.write_new(output / 'writer_identity.json', json.dumps({
            'pid': os.getpid(), 'entry_sha256': receipt['entry_sha256'], 'writer_sha256': WRITER_SHA,
            'wf_native_sha256': plan['wf_native']['sha256'],
            'provenance_base_sha256': plan['provenance_base_dataset']['sha256']}, sort_keys=True).encode())
        quota.write_new(output / sample_name, json.dumps(sample, sort_keys=True).encode())
        quota.write_new(output / 'identities.json', json.dumps(identities).encode())
        expected = W.build_expectations(a_list=bound(plan['a_targets'], 'A list'), a_sha256=plan['a_targets']['sha256'],
                                        sample=sample, batch_id=plan['batch_id'],
                                        batch_identities={tuple(x) for x in identities})
        receipt['expected'] = {k: expected[k] for k in ('anchor_count', 'target_count', 'expected_ego_training_targets')}
        for sub in ('tmp', 'mpl', 'cache'):
            (work / sub).mkdir(exist_ok=True)
        counters = collections.Counter()
        native_read = base.read_scenario
        base.read_scenario = guarded_reader(native_read, W, rows, counters)
        log = io.StringIO()
        try:
            with contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
                result = WF.native_write(W, cfg, Path(plan['unitraj_root']), output, work, scenario_root, mapping,
                                         names, plan['batch_id'], quota)
        finally:
            base.read_scenario = native_read
            quota.write_new(output / 'native.log', log.getvalue().encode())
        receipt['scene_reads_verified'] = counters['sha_and_scenario_id_verified']
        quota.write_new(output / 'file_list.pkl', pickle.dumps(result, protocol=pickle.HIGHEST_PROTOCOL))
        receipt['provenance'] = check_provenance(output, result, WF.WF_SLOTS)
        check_batch = {'batch_id': plan['batch_id'], 'model_window_frames': 81,
                       'sample': W.binding(output / sample_name), 'identities': W.binding(output / 'identities.json'),
                       'a_targets': plan['a_targets'], 'scene_manifest': plan['scene_manifest'],
                       'target_artifact': {**W.binding(output / '0.h5'), 'format': 'native_h5'}}
        if plan.get('conversion_binding'):
            check_batch['conversion_binding'] = plan['conversion_binding']
        check_plan = output / 'checker_plan.json'
        quota.write_new(check_plan, json.dumps({'mode': plan['checker_mode'], 'batches': [check_batch]},
                                               sort_keys=True).encode())
        checker = Path(plan['e_dir']) / 'corrected_target_gate.py'
        checker_run = subprocess.run([sys.executable, '-B', str(checker), '--plan', str(check_plan), '--plan-sha256',
                              sha_file(check_plan), '--batch-id', plan['batch_id']], stdin=subprocess.DEVNULL,
                             capture_output=True, text=True, env=dict(os.environ), cwd=str(work),
                             timeout=int(plan['checker_timeout_seconds']), check=False)
        quota.write_new(output / 'checker.stdout.json', checker_run.stdout.encode())
        quota.write_new(output / 'checker.stderr', checker_run.stderr.encode())
        receipt['checker_returncode'] = checker_run.returncode
        checked = json.loads(checker_run.stdout) if checker_run.returncode in (0, 1) and checker_run.stdout.strip() else None
        if checked is not None:
            receipt['checker'] = {k: checked.get(k) for k in (
                'status', 'targets_expected', 'targets_actual', 'missing_count', 'unexpected_count',
                'duplicate_identity_count', 'unmapped_count', 'expected_ego_training_targets',
                'expected_ego_training_targets_present', 'scene_sdc_mappings_expected', 'scene_sdc_mappings_passed')}
            if checked['checker_execution']['code_sha256'] != CHECKER_SHA:
                raise ValueError('checker code SHA mismatch at execution')
        if checker_run.returncode != 0:
            raise RuntimeError('checker exited %d' % checker_run.returncode)
        W.validate_gate(checked, expected)
        if receipt['provenance']['status'] != 'PASS':
            raise RuntimeError('provenance check failed')
        if receipt['scene_reads_verified'] != len(names):
            raise RuntimeError('not every listed scene went through the guarded read')
        receipt['h5'] = W.binding(output / '0.h5')
        receipt['status'], receipt['exit_code'] = 'PASS', 0
    except BaseException as exc:
        receipt.update(status='FAIL', exit_code=1, error='%s: %s' % (type(exc).__name__, exc))
    try:
        quota.write_new(output / 'gate_report.json', json.dumps(receipt, sort_keys=True).encode())
    except BaseException as exc:
        receipt.update(status='FAIL', exit_code=1, gate_report_error='%s: %s' % (type(exc).__name__, exc))
    print(json.dumps(receipt, sort_keys=True), flush=True)
    return receipt['exit_code']


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
