#!/usr/bin/env python3
"""CL v0.75 expected-set worker: role EXPECT (regular batch, writes into the product dir) or ACCEPT_EXPECT
(residual acceptance, writes only into a control-dir folder; the product dir is read-only under Landlock).
Runs under supervisor.py in its own shell (dev third-shell form).  Contract revision v0.74 修订版 12:00, §3.1-§3.4.

Order, in one process:
  1. For every scene of the batch scene_manifest.json (path from the manifest, SHA checked; never via the writer's
     file_list.pkl): native read_scenario, then
       E_stored  = VEHICLE set the frozen trajectory_filter returns when preprocess runs on a deep copy of the scene
                   with its ORIGINAL stored metadata.object_summary;
       E_recalc  = the same on another deep copy whose metadata is an independent copy carrying summaries computed
                   by the bound MetaDrive get_object_summary from deep-copied tracks (the stored summary object is
                   never written; its digest is checked before and after);
     plus the §3.4(ii) field comparison stored vs recomputed for every track and the §3.3 identity facts.
     S = union of E_stored over the batch.
  2. S is written as checker inputs in the A/sample formats (expected_targets.csv.gz, expected_sample.json with
     start_token per anchor) and a checker plan binding their SHA-256 (with the product's identities.json and 0.h5
     bindings from the WRITE-time checker_plan.json).
  3. Only then the bound checker corrected_target_gate.py runs on that plan: its expectation source is S.
  4. One expected_set.json (S, E_recalc differences, field statistics, checker inputs + output, input identity).
Judgement belongs to the driver.  Exit 0 = output written; 2 = rejected before output."""
import base64
import copy
import csv
import gzip
import hashlib
import io
import json
import os
import pickle
import subprocess
import sys
import time
import traceback
from pathlib import Path

sys.dont_write_bytecode = True
SCHEMA = 'cl75-expected-set-v1'


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def bound(binding, label):
    if sha_file(binding['path']) != binding['sha256']:
        raise ValueError(label + ' SHA mismatch')
    return Path(binding['path'])


def stat3(path):
    s = os.stat(path)
    return [s.st_ino, s.st_size, s.st_mtime_ns]


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def ids_json(ids):
    return json.dumps(sorted(ids, key=lambda x: x.encode('utf-8')), separators=(',', ':'))


def deterministic_gzip_csv(fields, rows):
    buf = io.BytesIO()
    with gzip.GzipFile(filename='', mode='wb', fileobj=buf, mtime=0) as gz:
        text = io.TextIOWrapper(gz, encoding='utf-8', newline='')
        writer = csv.DictWriter(text, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)
        text.flush()
        text.detach()
    return buf.getvalue()


def write_new(path, data):
    with open(path, 'xb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    return {'path': str(path), 'sha256': sha_bytes(data), 'bytes': len(data)}


def run_filter(ds, scenario, vehicle_types):
    """Frozen trajectory_filter as preprocess calls it (instance attribute capture, function unchanged)."""
    frozen = type(ds).trajectory_filter
    captured = {}

    def observed(data):
        out = frozen(ds, data)
        captured['returned'] = {str(k): str(v['object_type']) for k, v in out.items()}
        return out
    ds.trajectory_filter = observed
    error = None
    try:
        ds.preprocess(scenario)
    except Exception as exc:
        error = '%s: %s' % (type(exc).__name__, exc)
    finally:
        del ds.trajectory_filter
    returned = captured.get('returned')
    return {'invoked': returned is not None, 'error': error,
            'vehicle': sorted((k for k, t in (returned or {}).items() if t in vehicle_types), key=lambda x: x.encode()),
            'returned_count': len(returned or {})}


def rows_by_key(rows, label):
    out = {}
    for r in rows:
        key = (str(r['recording_id']), int(r['actual_anchor_timestamp_us']))
        if key in out:
            raise ValueError('duplicate identity in ' + label)
        out[key] = r
    return out


def main(argv):
    t_start = time.time()
    perf = {'started_unix_ns': time.time_ns()}
    plan_sha = os.environ['CL61_PLAN_SHA256']
    if sha_file(argv[1]) != plan_sha:
        raise ValueError('plan SHA mismatch')
    whole = json.loads(Path(argv[1]).read_text(encoding='utf-8'))
    plan = whole['expect']
    if Path(sys.executable).resolve() != Path(plan['python']).resolve():
        raise ValueError('must run under the bound python')
    code = Path(plan['code_dir'])
    for name in ('dev_filter_confirm.py', 'v4_rules.py', 'expected_set.py'):
        if sha_file(code / name) != plan['code_sha256'][name]:
            raise ValueError('code SHA mismatch: ' + name)
    sys.path.insert(0, str(code))
    import dev_filter_confirm as DF
    import v4_rules as R
    ds, read_scenario = DF.native_instance({'unitraj_root': plan['unitraj_root'],
                                            'unitraj_source_sha256': plan['unitraj_source_sha256'],
                                            'e_dir': plan['e_dir'], 'writer_sha256': plan['writer_sha256']})
    import metadrive.scenario.scenario_description as SDm
    md_sha = sha_file(SDm.__file__)
    if md_sha != plan['metadrive_sha256']:
        raise ValueError('MetaDrive scenario_description.py SHA differs from the binding')
    SD = SDm.ScenarioDescription
    base_module = sys.modules[type(ds).trajectory_filter.__module__]
    vehicle_types = set(str(t) for t in ds.config['object_type'])
    config_items = {k: (list(ds.config[k]) if k == 'object_type' else ds.config[k])
                    for k in ('past_len', 'future_len', 'trajectory_sample_interval', 'only_train_on_ego', 'object_type')}
    perf['imports_seconds'] = round(time.time() - t_start, 3)

    manifest = json.loads(bound(plan['scene_manifest'], 'scene manifest').read_text(encoding='utf-8'))
    if manifest.get('batch_id') != plan['batch_id']:
        raise ValueError('scene manifest batch mismatch')
    mapping = pickle.loads(bound(plan['dataset_mapping'], 'dataset mapping').read_bytes())
    with gzip.open(bound(plan['a_targets'], 'A list'), 'rt', encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        a_fields = list(reader.fieldnames)
        keys = {(str(s['recording_id']), int(s['actual_anchor_timestamp_us'])) for s in manifest['scenes']}
        a_rows = rows_by_key([r for r in reader if (r['recording_id'], int(r['actual_anchor_timestamp_us'])) in keys], 'A list')
    ident_rows = {}
    if plan.get('identity_binding'):
        doc = json.loads(bound(plan['identity_binding'], 'identity binding').read_text(encoding='utf-8'))
        if doc.get('batch_id') != plan['batch_id'] or doc.get('schema') != 'task-d-train-c-bound-v0.1':
            raise ValueError('identity binding schema/batch mismatch')
        ident_rows = rows_by_key(doc['rows'], 'identity binding')
    product = Path(plan['product_dir'])
    wplan = json.loads((product / 'checker_plan.json').read_text(encoding='utf-8'))['batches'][0]
    root = Path(os.path.realpath(plan['scenario_root']))

    anchors, scene_failures, numeric_out, within, fields_seen = [], [], [], {}, {}
    membership_mismatches, untouched_failures, stored_errors, recalc_errors, track_set_mismatches = [], [], [], [], []
    tracks_compared = 0
    t_scan = time.time()
    seen = set()
    for row in manifest['scenes']:
        key = (str(row['recording_id']), int(row['actual_anchor_timestamp_us']))
        name = row['export_name']
        base_info = {'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'scenario_id': row['scenario_id'],
                     'export_name': name}
        if key in seen:
            scene_failures.append({**base_info, 'reason': 'duplicate identity in manifest'})
            continue
        seen.add(key)
        rel = mapping.get(name)
        path = os.path.normpath(os.path.join(str(root), rel)) if isinstance(rel, str) else None
        path = os.path.join(path, name) if path else None
        if path is None or path != row['path'] or os.path.realpath(path) != path or Path(path).name != name:
            scene_failures.append({**base_info, 'reason': 'path differs from manifest / mapping or is not link-free'})
            continue
        before = stat3(path)
        digest = sha_file(path)
        if digest != row['sha256']:
            scene_failures.append({**base_info, 'reason': 'scene SHA differs from manifest', 'sha256': digest})
            continue
        scenario = read_scenario(str(root), {name: rel}, name)
        if stat3(path) != before:
            scene_failures.append({**base_info, 'reason': 'scene changed during read'})
            continue
        md = scenario['metadata']
        sid, sdc = str(md['scenario_id']), str(md['sdc_id'])
        if sid != row['scenario_id']:
            scene_failures.append({**base_info, 'reason': 'metadata.scenario_id differs from manifest'})
            continue
        stored_summary = md['object_summary']
        fingerprint = sha_bytes(canonical({str(k): {str(f): R.fmt(v) for f, v in s.items()}
                                           for k, s in stored_summary.items()}).encode())
        stored = run_filter(ds, copy.deepcopy(scenario), vehicle_types)
        tracks = copy.deepcopy(scenario['tracks'])
        recalc_summary = {str(k): SD.get_object_summary(tracks[k], k) for k in tracks}
        recalc_scenario = copy.deepcopy(scenario)
        recalc_scenario['metadata'] = dict(recalc_scenario['metadata'])
        recalc_scenario['metadata']['object_summary'] = recalc_summary
        recalc = run_filter(ds, recalc_scenario, vehicle_types)
        after = sha_bytes(canonical({str(k): {str(f): R.fmt(v) for f, v in s.items()}
                                     for k, s in stored_summary.items()}).encode())
        if after != fingerprint:
            untouched_failures.append(base_info)
        if not stored['invoked'] or stored['error']:
            stored_errors.append({**base_info, 'invoked': stored['invoked'], 'error': stored['error']})
        if not recalc['invoked'] or recalc['error']:
            recalc_errors.append({**base_info, 'invoked': recalc['invoked'], 'error': recalc['error']})
        stored_keys, recalc_keys = set(map(str, stored_summary)), set(recalc_summary)
        if stored_keys != recalc_keys:
            track_set_mismatches.append({**base_info, 'stored_only': sorted(stored_keys - recalc_keys),
                                         'recalc_only': sorted(recalc_keys - stored_keys)})
        stored_by_str = {str(k): v for k, v in stored_summary.items()}
        for tid in sorted(stored_keys & recalc_keys):
            tracks_compared += 1
            for f in R.compare_summary(stored_by_str[tid], recalc_summary[tid]):
                fields_seen[f['field']] = fields_seen.get(f['field'], 0) + 1
                if f['kind'] == 'within_tolerance':
                    w = within.setdefault(f['field'], {'count': 0, 'max_abs_diff': 0.0})
                    w['count'] += 1
                    w['max_abs_diff'] = max(w['max_abs_diff'], float(f['abs_diff']))
                elif f['kind'] != 'equal':
                    numeric_out.append({**base_info, 'track_id': tid, **f})
        mem = R.membership(stored['vehicle'], recalc['vehicle'])
        if not mem['same']:
            membership_mismatches.append({**base_info, **mem})
        a_row = a_rows.get(key)
        a_ids = json.loads(a_row['eligible_vehicle_track_ids_json']) if a_row else None
        ident = {'in_a': a_row is not None,
                 'a_ids_absent_from_scene': sorted(t for t in (a_ids or []) if t not in scenario['tracks'])}
        irow = ident_rows.get(key)
        if plan.get('identity_binding'):
            ident['in_identity_binding'] = irow is not None
            ident['start_token_matches'] = bool(irow) and str(irow.get('start_token')) == sid
            ident['timestamps_sha_matches'] = (bool(irow) and bool(a_row)
                                               and irow.get('expected_timestamps_sha256') == a_row['model_timestamps_sha256'])
            ident['anchor_token_matches'] = (bool(irow) and bool(a_row)
                                             and str(irow.get('actual_anchor_token')) == str(a_row['actual_anchor_token']))
        anchors.append({**base_info, 'sdc_id': sdc, 's_ids': stored['vehicle'], 'erecalc_ids': recalc['vehicle'],
                        'filter_returned_count': stored['returned_count'], 'identity': ident})
        del scenario, recalc_scenario, tracks
    perf['scan_seconds'] = round(time.time() - t_scan, 3)
    scan_done_ns = time.time_ns()
    perf['scenes'] = len(manifest['scenes'])
    s_triples = sum(len(a['s_ids']) for a in anchors)

    # 2. S as checker inputs, written and SHA-bound before the checker runs
    work = Path(os.environ.get('CL61_WORK', '/tmp/work')) / 'expect'
    work.mkdir(parents=True, exist_ok=True)
    t_bind = time.time()
    target_rows, sample_rows = [], []
    for a in anchors:
        key = (a['recording_id'], a['actual_anchor_timestamp_us'])
        src = dict(a_rows.get(key) or {f: '' for f in a_fields})
        src.update({'recording_id': key[0], 'actual_anchor_timestamp_us': key[1],
                    'eligible_vehicle_target_count': len(a['s_ids']), 'eligible_vehicle_track_ids_json': ids_json(a['s_ids'])})
        target_rows.append(src)
        sample_rows.append({'recording_id': key[0], 'actual_anchor_timestamp_us': key[1],
                            'actual_anchor_token': src.get('actual_anchor_token', ''),
                            'model_timestamps_sha256': src.get('model_timestamps_sha256', ''),
                            'eligible_vehicle_track_ids_json': ids_json(a['s_ids']),
                            'eligible_vehicle_target_count': len(a['s_ids']), 'start_token': a['scenario_id']})
    targets_raw = deterministic_gzip_csv(a_fields, target_rows)
    sample_raw = json.dumps({'batch_id': plan['batch_id'], 'anchors': sample_rows}, sort_keys=True).encode('utf-8')
    targets = write_new(work / 'expected_targets.csv.gz', targets_raw)
    sample = write_new(work / 'expected_sample.json', sample_raw)
    check_batch = {'batch_id': plan['batch_id'], 'model_window_frames': 81,
                   'sample': {'path': sample['path'], 'sha256': sample['sha256']},
                   'identities': wplan['identities'], 'a_targets': {'path': targets['path'], 'sha256': targets['sha256']},
                   'scene_manifest': plan['scene_manifest'], 'target_artifact': wplan['target_artifact']}
    plan_raw = json.dumps({'mode': 'READ_ONLY_PRODUCTION', 'batches': [check_batch]}, sort_keys=True).encode('utf-8')
    cplan = write_new(work / 'checker_plan_s.json', plan_raw)
    bound_ns = time.time_ns()
    perf['bind_seconds'] = round(time.time() - t_bind, 3)

    # 3. the bound checker, expectation source = S
    checker = Path(plan['e_dir']) / 'corrected_target_gate.py'
    if sha_file(checker) != plan['checker_sha256']:
        raise ValueError('checker code SHA mismatch')
    t_check = time.time()
    checker_start_ns = time.time_ns()
    run = subprocess.run([sys.executable, '-B', str(checker), '--plan', cplan['path'], '--plan-sha256', cplan['sha256'],
                          '--batch-id', plan['batch_id']], stdin=subprocess.DEVNULL, capture_output=True, text=True,
                         env=dict(os.environ), cwd=str(work), timeout=int(plan['checker_timeout_seconds']), check=False)
    checker_end_ns = time.time_ns()
    perf['checker_seconds'] = round(time.time() - t_check, 3)
    try:
        checker_out = json.loads(run.stdout) if run.stdout.strip() else None
    except ValueError:
        checker_out = None

    result = {
        'schema': SCHEMA, 'role': whole.get('role'), 'batch_id': plan['batch_id'], 'plan_sha256': plan_sha,
        'rule_version': R.RULE_VERSION, 'approved_contract_sha256': R.APPROVED_CONTRACT_SHA256,
        'tolerance': {'name': R.TOLERANCE_NAME, 'rule': 'abs(a - b) <= 8 * numpy.spacing(max(abs(a), abs(b), 1.0))'},
        'inputs': {'scene_manifest': plan['scene_manifest'], 'dataset_mapping': plan['dataset_mapping'],
                   'a_targets': plan['a_targets'], 'identity_binding': plan.get('identity_binding'),
                   'base_dataset_file': base_module.__file__, 'base_dataset_sha256': sha_file(base_module.__file__),
                   'metadrive_scenario_description_file': SDm.__file__, 'metadrive_scenario_description_sha256': md_sha,
                   'dev_filter_confirm_sha256': sha_file(DF.__file__), 'v4_rules_sha256': sha_file(R.__file__),
                   'worker_sha256': sha_file(__file__), 'config': config_items,
                   'writer_checker_plan': {'identities': wplan['identities'], 'target_artifact': wplan['target_artifact']}},
        'scenes': {'manifest': len(manifest['scenes']), 'read': len(anchors), 'failures': scene_failures},
        'S': {'anchors': len(anchors), 'triples': s_triples},
        'anchors': anchors,
        'membership': {'mismatch_count': len(membership_mismatches), 'mismatches': membership_mismatches},
        'numeric': {'tracks_compared': tracks_compared, 'fields_seen': fields_seen, 'within_tolerance': within,
                    'out_of_rule_count': len(numeric_out), 'out_of_rule': numeric_out,
                    'track_set_mismatches': track_set_mismatches},
        'stored_summary_untouched': {'ok': not untouched_failures, 'failures': untouched_failures},
        'preprocess_errors': {'stored': stored_errors, 'recalc': recalc_errors},
        'checker': {'code_sha256': plan['checker_sha256'], 'returncode': run.returncode, 'stdout_json': checker_out,
                    'stdout_raw_tail': None if checker_out is not None else run.stdout[-4000:],
                    'stderr_tail': run.stderr[-4000:],
                    'inputs': {'expected_targets': {**targets, 'b64': base64.b64encode(targets_raw).decode('ascii')},
                               'expected_sample': {**sample, 'json': sample_raw.decode('utf-8')},
                               'plan': {**cplan, 'json': plan_raw.decode('utf-8')}}},
        'order': {'s_scan_done_unix_ns': scan_done_ns, 's_inputs_bound_unix_ns': bound_ns,
                  'checker_started_unix_ns': checker_start_ns, 'checker_ended_unix_ns': checker_end_ns},
        'timing': {**perf, 'total_seconds': round(time.time() - t_start, 3)},
    }
    try:
        import resource
        result['timing']['ru_maxrss_kib_self'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        result['timing']['ru_maxrss_kib_children'] = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    except ImportError:
        pass
    data = json.dumps(result, sort_keys=True, default=str).encode('utf-8')
    written = write_new(plan['output'], data)
    print(json.dumps({'status': 'WRITTEN', 'sha256': written['sha256'], 'S_triples': s_triples,
                      'membership_mismatches': len(membership_mismatches), 'out_of_rule': len(numeric_out),
                      'checker_returncode': run.returncode}, sort_keys=True), flush=True)
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main(sys.argv))
    except SystemExit:
        raise
    except BaseException as exc:
        print(json.dumps({'status': 'ERROR', 'error': '%s: %s' % (type(exc).__name__, exc),
                          'trace': traceback.format_exc()[-3000:]}), flush=True)
        raise SystemExit(2)
