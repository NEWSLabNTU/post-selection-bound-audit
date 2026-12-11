#!/usr/bin/env python3
"""CL63 serial driver: train-s02 batches 7..20, dev, batches 2..5, batch 1 (CL v0.66 order), one complete stage-1
cycle per batch, in this fixed order.

Train batches run the unchanged stage-0 d_parent.run_batch exactly as stage 1 did: four budget gates (in-flight =
production ledger + the isolation commitments bound in the config; future = every later batch of this sequence,
contract §3 formula, dev as a labelled estimate) -> recording/index commit tokens COMMITTED -> reserve once ->
authorize_write(0, reserved) once -> WRITE shell -> exit proof -> VERIFY shell -> exit proof -> product checks ->
two snapshots -> commit.  Each supervisor receipt must carry the plan SHA this driver wrote and swap.peak 0; VERIFY
must have compared every registered sample target (§1.1 scope).
This file adds only:
  * serial control: the next batch starts only after a COMMITTED receipt; any other outcome (hold -> close_held,
    stop before reserve) ends the driver; no skip, no retry; free and ledger status are read fresh per batch;
    per-batch product dir, scope, plans and receipt; one progress.jsonl line per finished batch;
  * explicit resume: the start batch is given on argv; every earlier batch must have exactly one COMMITTED receipt,
    be COMMITTED in the ledger and have a product tree equal to that receipt; otherwise the start is refused;
  * dev (run_dev_batch, a step-for-step copy of run_batch with the reviewed dev judgement, selected by the config):
    ego-only expectations, non-ego records counted, a missing ego allowed only when the frozen trajectory_filter,
    called again on that scene in its own read-only shell (dev_filter_confirm.py), drops the ego;
  * CL v0.66: a train batch without a sample-gate H5 runs only if the config lists it in section_1_1_not_applicable
    (allowed here: batch 1 only); its §1.1 is NOT_APPLICABLE and VERIFY checks dtype/shape against the batch-6
    sample signature only.  A batch with a sample binding can never be marked NOT_APPLICABLE.
Nothing here deletes, renames, truncates or rewrites a product file.
argv: run|launch <config.json> <config-sha256> <start-batch-id> [<through-batch-id>]"""
import collections
import hashlib
import json
import os
import posixpath
import re
import subprocess
import sys
import time
from pathlib import Path

SCHEMA = 'cl63-serial-config-v1'
ORDER = (['train-s02-batch-%04d' % n for n in range(7, 21)] + ['dev-v1']
         + ['train-s02-batch-%04d' % n for n in range(2, 6)] + ['train-s02-batch-0001'])
NO_SAMPLE_ALLOWED = ('train-s02-batch-0001',)  # reviewer, CL v0.66: the only train batch without a sample-gate H5
PREFLIGHT = 'PREFLIGHT_REQUIRED'
CHECKER_SHA = 'dee552547910bbef51bc5eaf9fd0af4edcf87139862304a186fa20021a10d14f'
CHECKER_EXIT_1 = 'RuntimeError: checker exited 1'
NAMING_TRACE = "group names and dataset_name use W:414 batch_id + '_sample' (unchanged W)"
RECEIPT_NAME = {'WRITE': 'supervisor_receipt.json', 'VERIFY': 'supervisor_receipt_verify.json',
                'DEVFILTER': 'supervisor_receipt_devfilter.json'}
BATCH_COMMON = ('code_dir', 'c_dir', 'endpoint', 'project_root', 'python', 'e_dir', 'e_sha256', 'unitraj_root',
                'unitraj_source_sha256', 'provenance_base_dataset', 'read_config', 'tmpfs_bytes', 'rlimit_as_bytes',
                'wall_seconds', 'memory_max_bytes', 'checker_timeout_seconds', 'devfilter_rlimit_fsize_bytes')
BATCH_OWN = ('batch_id', 'task_id', 'component', 'output_root', 'a_targets', 'scene_manifest', 'conversion_binding',
             'start_tokens', 'dataset_mapping', 'scenario_root', 'targets')
SLEEP = time.sleep
DRIVER_VERSION = 'cl63-serial-v3'  # v1 CL v0.63, v2 CL v0.66 (order 7-20, dev, 2-5, 1), v3 CL v0.72 (verify v2.1 / supervisor v2 fields)


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def log(**kw):
    print(json.dumps({'t_ns': time.time_ns(), **kw}, sort_keys=True, default=str), flush=True)


def load_json(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None


def bound_bytes(binding, label):
    raw = Path(binding['path']).read_bytes()
    if hashlib.sha256(raw).hexdigest() != binding['sha256']:
        raise ValueError(label + ' SHA mismatch')
    return raw


def unbound(node, where='$'):
    """Every binding whose SHA is still a preflight placeholder."""
    found = []
    if isinstance(node, dict):
        if 'path' in node and 'sha256' in node and node['sha256'] is None:
            found.append(where + '.sha256')
        for key, value in node.items():
            found += unbound(value, '%s.%s' % (where, key))
    elif isinstance(node, list):
        for i, value in enumerate(node):
            found += unbound(value, '%s[%d]' % (where, i))
    elif node == PREFLIGHT:
        found.append(where)
    return found


def load_config(path, digest):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise SystemExit('config SHA mismatch')
    cfg = json.loads(raw)
    if cfg.get('schema') != SCHEMA:
        raise SystemExit('unsupported config schema')
    missing = unbound(cfg)
    if missing:
        raise SystemExit('unbound preflight items, refusing to start: %s' % missing)
    if [e['batch_id'] for e in cfg['sequence']] != ORDER:
        raise SystemExit('sequence must be exactly %s' % ORDER)
    if type(cfg['external_inflight_bytes']) is not int or cfg['external_inflight_bytes'] < 0:
        raise SystemExit('external_inflight_bytes must be a nonnegative int')
    no_sample = cfg['section_1_1_not_applicable']
    if not isinstance(no_sample, list) or len(set(no_sample)) != len(no_sample) or not set(no_sample) <= set(NO_SAMPLE_ALLOWED):
        raise SystemExit('section_1_1_not_applicable may list only %s' % (NO_SAMPLE_ALLOWED,))
    for e in cfg['sequence']:
        if e.get('sample') is not None and e.get('section_1_1') == 'NOT_APPLICABLE':
            raise SystemExit('a batch with a sample binding cannot be NOT_APPLICABLE: ' + e['batch_id'])
        if e['kind'] == 'TRAIN' and e['batch_id'] in no_sample:
            ok = (e['judgement'] == 'STAGE1_EXACT' and 'reservation_targets' not in e and e.get('sample') is None
                  and e.get('section_1_1') == 'NOT_APPLICABLE')
        elif e['kind'] == 'TRAIN':
            ok = (e['judgement'] == 'STAGE1_EXACT' and 'reservation_targets' not in e and e.get('sample') is not None
                  and e['sample']['compare'] is True and type(e['sample']['targets']) is int and e['sample']['targets'] > 0)
        else:
            ok = (e['kind'] == 'DEV' and e['judgement'] == 'DEV_EGO_SUBSET' and e.get('sample') is None
                  and type(e['reservation_targets']) is int and e['reservation_targets'] >= e['targets'] > 0)
        if not ok:
            raise SystemExit('invalid sequence entry: ' + e['batch_id'])
    return cfg


def check_code(cfg):
    code = Path(cfg['code_dir'])
    if Path(__file__).resolve() != (code / 'serial_driver.py').resolve():
        raise SystemExit('driver must run from the bound code dir')
    for name, digest in cfg['code_sha256'].items():
        if sha_file(code / name) != digest:
            raise SystemExit('code SHA mismatch: ' + name)
    if sha_file(Path(cfg['c_dir']) / 'cross_stage_ledger.py') != cfg['cross_stage_ledger_sha256']:
        raise SystemExit('cross_stage_ledger SHA mismatch')


def reservation_of(entry, D):
    return D.batch_reservation(entry.get('reservation_targets', entry['targets']))


def future_obligations(seq, idx, D):
    """Contract §3 per later batch of this sequence; dev reserved on its estimated target count (labelled)."""
    items = [{'batch_id': e['batch_id'], 'bytes': reservation_of(e, D),
              'basis': ('A registered targets %d' % e['targets']) if e['kind'] == 'TRAIN'
              else ('ESTIMATE %d targets (%s)' % (e['reservation_targets'], e['reservation_basis']))}
             for e in seq[idx + 1:]]
    return {'total': sum(i['bytes'] for i in items), 'items': items}


def batch_cfg(cfg, entry, future_total):
    out = {k: cfg[k] for k in BATCH_COMMON}
    out.update({k: entry[k] for k in BATCH_OWN})
    out['expected_scene_count'] = entry['anchors']
    out['reservation_targets'] = entry.get('reservation_targets', entry['targets'])
    if entry['sample'] is not None:
        out['sample'] = {'h5': entry['sample']['h5'], 'file_list': entry['sample']['file_list'], 'compare': True}
    else:  # dev, or the listed sample-less train batch: dtype/shape against the batch-6 signature only; §1.1 not applicable
        ref = cfg['signature_reference_batch6_sample']
        out['sample'] = {'h5': ref['h5'], 'file_list': ref['file_list'], 'compare': False}
    out['future_by_stage'] = {'autobot_h5': future_total}
    return out


def commit_tokens(entry, status):
    ct = entry['commit_tokens']
    tokens = list(ct['recordings']) + list(ct['index'])
    out = {'source': ct.get('source'), 'source_matches': None, 'count': len(tokens)}
    if ct.get('source'):
        doc = json.loads(bound_bytes(ct['source'], 'commit token source'))
        out['source_matches'] = ([r['token'] for r in doc['recordings']] == ct['recordings']
                                 and [r['token'] for r in doc['index_reservations']] == ct['index'])
    rows = {r['token']: r for r in status['reservations']}
    out['states'] = {t: rows[t]['state'] if t in rows else None for t in tokens}
    out['not_committed'] = [t for t in tokens if out['states'][t] != 'COMMITTED']
    # recorded ledger identity of a token (batch 1: one scenes reservation for 8 recordings + the batch index)
    expected = ct.get('expected_ledger') or {}
    out['expected_ledger_mismatch'] = [t for t, want in expected.items() if t not in tokens or t not in rows
                                       or any(rows[t].get(k) != v for k, v in want.items())]
    out['ok'] = (bool(tokens) and out['source_matches'] is not False and not out['not_committed']
                 and not out['expected_ledger_mismatch'])
    return out


def receipt_clean(rx):
    """No OOM, no swap (same reading as d_parent.product_checks) plus swap.peak 0."""
    if not rx:
        return False
    final = rx.get('cgroup_final') or {}
    events = dict(line.split() for line in str(final.get('memory.events', '')).splitlines() if line)
    return (events.get('oom', '1') == '0' and events.get('oom_kill', '1') == '0'
            and (rx.get('sampled') or {}).get('memory.swap.current_max') == 0
            and str(final.get('memory.swap.current')) == '0' and str(final.get('memory.swap.peak')) == '0')


def compact_run(run):
    lines = run.get('lines') or []
    keep = ('unit', 'command', 'returncode', 'outer', 'started_unix_ns', 'ended_unix_ns', 'killed_by_parent', 'role',
            'plan_sha256', 'wall_seconds', 'receipt_path')
    return {**{k: run.get(k) for k in keep}, 'line_count': len(lines), 'lines_head': lines[:2],
            'lines_tail': lines[-3:], 'stderr_tail': (run.get('stderr') or '')[-4000:]}


def devfilter_plan(bcfg, scenes, devdir):
    shell = {'tmpfs_bytes': bcfg['tmpfs_bytes'], 'shm_bytes': 64 * 1024 * 1024,
             'rlimit_fsize_bytes': bcfg['devfilter_rlimit_fsize_bytes'], 'rlimit_as_bytes': bcfg['rlimit_as_bytes'],
             'wall_seconds': bcfg['wall_seconds'], 'heartbeat_seconds': 10, 'max_files': 16,
             'hash_limit_bytes': 256 * 1024 * 1024, 'writable_dirs': [str(devdir)], 'product_dir': str(devdir),
             'receipt_name': RECEIPT_NAME['DEVFILTER']}
    plan = {'schema': 'cl63-devfilter-plan-v1', 'batch_id': bcfg['batch_id'], 'role': 'DEVFILTER', 'shell': shell,
            'devfilter': {'batch_id': bcfg['batch_id'], 'python': bcfg['python'], 'e_dir': bcfg['e_dir'],
                          'writer_sha256': bcfg['e_sha256']['run_dynamic_autobot_sample.py'],
                          'unitraj_root': bcfg['unitraj_root'], 'unitraj_source_sha256': bcfg['unitraj_source_sha256'],
                          'scenario_root': bcfg['scenario_root'], 'scenes': scenes,
                          'output': str(devdir / 'dev_filter_result.json')}}
    return plan, [bcfg['python'], '-B', '-I', str(Path(bcfg['code_dir']) / 'dev_filter_confirm.py')]


def make_launcher(bcfg, bdir, D, plan_sha, runs, units):
    reservation = D.batch_reservation(bcfg['reservation_targets'])

    def launcher(role, scenes=None):
        if role == 'DEVFILTER':
            devdir = bdir / 'devfilter'
            devdir.mkdir()
            plan, worker = devfilter_plan(bcfg, scenes, devdir)
        else:
            plan, worker = D.build_plan(bcfg, role, reservation)
        plan_path = bdir / ('plan_%s.json' % role.lower())
        plan['shell']['worker_argv'] = worker + [str(plan_path)]
        data = json.dumps(plan, sort_keys=True, indent=1).encode('utf-8')
        with open(plan_path, 'xb') as handle:
            handle.write(data)
        plan_sha[role] = hashlib.sha256(data).hexdigest()
        unit = D.unit_name(bcfg['batch_id'])
        units.append(unit)
        wall = bcfg['wall_seconds']
        log(event='shell_start', batch_id=bcfg['batch_id'], role=role, unit=unit, plan_sha256=plan_sha[role],
            wall_seconds=wall)
        seen = collections.Counter()

        def on_line(row):
            seen['n'] += 1
            if row.get('kind') != 'heartbeat' or seen['n'] % 30 == 1:
                log(event='supervisor_line', batch_id=bcfg['batch_id'], role=role, row=row)
        run = D.launch_shell(unit, D.shell_command(unit, bcfg['memory_max_bytes'], bcfg['python'],
                                                   str(Path(bcfg['code_dir']) / 'supervisor.py'), str(plan_path)),
                             wall + 600, str(bdir / ('shell_%s.stderr' % role.lower())), on_line=on_line)
        run.update(role=role, plan_sha256=plan_sha[role], wall_seconds=wall,
                   receipt_path=str(Path(plan['shell']['product_dir']) / plan['shell']['receipt_name']))
        runs[role] = compact_run(run)
        log(event='shell_end', batch_id=bcfg['batch_id'], role=role, returncode=run['returncode'],
            killed_by_parent=run['killed_by_parent'])
        return run
    return launcher


def make_proof(bcfg, entry, D, C):
    output = Path(bcfg['output_root'])

    def proof(run):
        p = D.exit_proof(run['unit'], run['outer'], bcfg['output_root'], C._processes_referencing)
        rx = load_json(run['receipt_path'])
        p['receipt_plan_sha256_matches'] = bool(rx) and rx.get('plan_sha256') == run['plan_sha256']
        p['swap_peak_zero'] = bool(rx) and str((rx.get('cgroup_final') or {}).get('memory.swap.peak')) == '0'
        ok = p['ok'] and p['receipt_plan_sha256_matches'] and p['swap_peak_zero']
        if run['role'] == 'VERIFY' and run['returncode'] == 0:
            v = load_json(output / 'verification.json') or {}
            sc = v.get('sample_comparison')
            if entry['sample'] is not None:
                sc = sc if isinstance(sc, dict) else {}
                want = entry['sample']['targets']
                p['section_1_1_scope'] = {'registered_sample_targets': want, 'sample_records': sc.get('sample_records'),
                                          'records_equal': sc.get('records_equal'),
                                          'full_records': (v.get('census') or {}).get('records')}
                p['section_1_1_scope_ok'] = sc.get('sample_records') == sc.get('records_equal') == want
            else:  # verify v2.1 with compare=false records §1.1 explicitly as NOT_APPLICABLE (never PASS)
                p['section_1_1_scope'] = 'NOT_APPLICABLE'
                p['section_1_1_scope_ok'] = sc == v.get('section_1_1') == 'NOT_APPLICABLE'
            ok = ok and p['section_1_1_scope_ok']
        p['ok'] = ok
        log(event='exit_proof', batch_id=bcfg['batch_id'], role=run['role'], ok=ok)
        return p
    return proof


def dev_write_accept(output, run, bcfg):
    """WRITE exit 1 is accepted for dev only when the writer finished and its sole failure is the strict checker
    rejecting the non-ego records (expectations are ego-only by the reviewed dev definition)."""
    rx, gate = load_json(output / RECEIPT_NAME['WRITE']) or {}, load_json(output / 'gate_report.json') or {}
    n = bcfg['expected_scene_count']
    checks = {
        'returncode_1': run['returncode'] == 1,
        'not_killed_by_parent': run['killed_by_parent'] is None,
        'supervisor_worker_exit_1': rx.get('worker_exit') == 1,
        'supervisor_no_stop_reason': 'stop_reason' in rx and rx['stop_reason'] is None,
        'gate_failure_is_checker_exit_1': (gate.get('status') == 'FAIL' and gate.get('error') == CHECKER_EXIT_1
                                           and gate.get('checker_returncode') == 1 and 'gate_report_error' not in gate),
        'provenance_pass': (gate.get('provenance') or {}).get('status') == 'PASS',
        'every_scene_guarded_read': gate.get('scene_reads_verified') == n,
        'expectations_ego_only': gate.get('expected') == {'anchor_count': n, 'target_count': n,
                                                          'expected_ego_training_targets': n},
    }
    return {'ok': all(checks.values()), 'checks': checks}


def dev_product_acceptance(checks, write_accepted):
    """d_parent.product_checks (unchanged) read with the two dev deviations: WRITE receipt FAILED + gate FAIL only
    when dev_write_accept passed; everything else exactly as for train."""
    write_pair = ((checks['write_receipt_status'] == 'WORKER_EXIT_0' and checks['gate_status'] == 'PASS')
                  or (write_accepted and checks['write_receipt_status'] == 'FAILED' and checks['gate_status'] == 'FAIL'))
    ok = (checks['file_count_ok'] and checks['non_regular_entries'] == 0 and checks['max_file_size_ok']
          and checks['verify_receipt_status'] == 'WORKER_EXIT_0' and checks['write_no_oom_no_swap']
          and checks['verify_no_oom_no_swap'] and checks['verification_status'] == 'PASS' and write_pair)
    return {'ok': bool(ok), 'write_pair_ok': bool(write_pair)}


def make_dev_judge(bcfg):
    def judge(output, run_filter):
        manifest = json.loads(bound_bytes(bcfg['scene_manifest'], 'dev scene manifest'))
        scenes = {(s['recording_id'], int(s['actual_anchor_timestamp_us'])): s for s in manifest['scenes']}
        return dev_judgement(output, scenes, bcfg['expected_scene_count'], bcfg['scenario_root'], run_filter)
    return judge


def dev_judgement(output, scenes, n, scenario_root, run_filter):
    """Reviewed dev semantics: expected ego ⊆ actual; a missing ego only with a native-log-consistent category AND
    the frozen trajectory_filter (re-run in its own shell) dropping that ego; non-ego records counted and mapped."""
    problems = []
    checker = load_json(output / 'checker.stdout.json') or {}
    prov = [json.loads(l) for l in (output / 'provenance.jsonl').read_text(encoding='utf-8').splitlines()]
    native_log = (output / 'native.log').read_text(encoding='utf-8', errors='replace').splitlines()
    if (checker.get('checker_execution') or {}).get('code_sha256') != CHECKER_SHA:
        problems.append('checker code SHA')
    for key, want in (('unmapped_count', 0), ('duplicate_identity_count', 0), ('targets_expected', n),
                      ('expected_ego_training_targets', n), ('scene_sdc_mappings_expected', n),
                      ('scene_sdc_mappings_passed', n), ('scene_sdc_status', 'PASS')):
        if checker.get(key) != want:
            problems.append('checker %s=%r, want %r' % (key, checker.get(key), want))
    sdc = {(e['identity'][0], int(e['identity'][1])): str(e['sdc_id']) for e in checker.get('scene_sdc_evidence', [])}
    if set(sdc) != set(scenes) or len(scenes) != n:
        problems.append('scene/sdc evidence does not cover the manifest')
    ego_present, ego_missing, non_ego = [], [], 0
    for row in checker.get('identity_count_table', []):
        rid, ts, target = row['identity']
        key, exp, act = (rid, int(ts)), row['expected'], row['actual']
        is_ego = key in sdc and target == sdc[key]
        if key not in scenes:
            problems.append('record outside the dev manifest: %s' % [rid, ts, target])
        elif exp not in (0, 1) or act not in (0, 1):
            problems.append('duplicate or invalid count: %s' % row)
        elif exp == 1 and not is_ego:
            problems.append('non-ego expectation: %s' % row)
        elif exp == 1:
            (ego_present if act == 1 else ego_missing).append(key)
        elif act == 1:
            if is_ego:
                problems.append('ego record without expectation: %s' % row)
            non_ego += 1
    if len(ego_present) + len(ego_missing) != n or len(ego_present) != checker.get('expected_ego_training_targets_present'):
        problems.append('ego accounting differs from the checker')
    by_sid = {s['scenario_id']: key for key, s in scenes.items()}
    per_scene = collections.Counter(p['scenario_id'] for p in prov)
    prov_ego = sum(1 for p in prov if p['scenario_id'] in by_sid and p['center_objects_id'] == sdc.get(by_sid[p['scenario_id']]))
    prov_checks = {'lines_eq_checker_actual': len(prov) == checker.get('targets_actual') == len(ego_present) + non_ego,
                   'every_line_maps_to_manifest': all(p['scenario_id'] in by_sid for p in prov),
                   'ego_lines_eq_ego_present': prov_ego == len(ego_present),
                   'slot0_eq_center_all': all(p['slot_object_ids'][0] == p['center_objects_id'] for p in prov)}
    problems += ['provenance: ' + k for k, v in prov_checks.items() if not v]

    entries = []
    for key in sorted(ego_missing):
        s = scenes[key]
        name, sid = s['export_name'], s['scenario_id']
        exc = [l for l in native_log if l.startswith('Warning: ') and l.endswith(' in ' + name)]
        noc = [l for l in native_log if re.fullmatch(r'Warning: no center objects at time step \d+, scene_id=%s' % re.escape(sid), l)]
        records = per_scene.get(sid, 0)
        if exc:
            candidate = 'EXCEPTION_IN_NATIVE_LOG'
        elif records > 0:
            candidate = 'FILTER_SILENT'
        elif noc:
            candidate = 'NO_CENTER_OBJECTS'
        else:
            candidate = 'UNEXPLAINED'
        entries.append({'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'scenario_id': sid,
                        'export_name': name, 'sdc_id': sdc.get(key), 'records_in_scene': records,
                        'native_log_lines': (exc + noc)[:5], 'candidate': candidate, 'filter_verdict': None,
                        'category': candidate, 'allowed': False})
    filt = {'run': False}
    blocked = [e for e in entries if e['candidate'] not in ('FILTER_SILENT', 'NO_CENTER_OBJECTS')]
    if entries and not blocked and not problems:
        request = [{'export_name': e['export_name'], 'path': scenes[(e['recording_id'], e['actual_anchor_timestamp_us'])]['path'],
                    'sha256': scenes[(e['recording_id'], e['actual_anchor_timestamp_us'])]['sha256'],
                    'scenario_id': e['scenario_id'], 'sdc_id': e['sdc_id'],
                    'mapping_dir': posixpath.relpath(posixpath.dirname(scenes[(e['recording_id'], e['actual_anchor_timestamp_us'])]['path']),
                                                     scenario_root)} for e in entries]
        run, p, devdir = run_filter(request)
        rx = load_json(run['receipt_path'])
        result = load_json(Path(devdir) / 'dev_filter_result.json') or {}
        rows = result.get('rows') or []
        filt = {'run': True, 'returncode': run['returncode'], 'exit_proof_ok': p['ok'],
                'receipt_status': (rx or {}).get('status'), 'receipt_clean': receipt_clean(rx),
                'result_plan_sha256_matches': result.get('plan_sha256') == run['plan_sha256'],
                'result_rows_match_request': [r.get('export_name') for r in rows] == [r['export_name'] for r in request],
                'verdict_counts': result.get('verdict_counts')}
        filt['ok'] = (run['returncode'] == 0 and p['ok'] and filt['receipt_status'] == 'WORKER_EXIT_0'
                      and filt['receipt_clean'] and filt['result_plan_sha256_matches'] and filt['result_rows_match_request'])
        if not filt['ok']:
            problems.append('dev filter confirmation shell did not complete cleanly')
        else:
            for e, row in zip(entries, rows):
                e['filter_verdict'] = row['verdict']
                e['filter_evidence'] = {'sdc_filter_input': row.get('sdc_filter_input'),
                                        'preprocess_error': row.get('preprocess_error')}
                if row['verdict'] == 'EGO_DROPPED' and row['scenario_id'] == e['scenario_id'] and row['sdc_id'] == e['sdc_id']:
                    e['category'] = 'FILTER_CONFIRMED' if e['candidate'] == 'FILTER_SILENT' else 'NO_CENTER_OBJECTS_FILTER_CONFIRMED'
                    e['allowed'] = True
                else:
                    e['category'] = 'NOT_CONFIRMED_' + row['verdict']
    elif entries:
        filt['not_run_because'] = 'blocking categories or other problems present' if (blocked or problems) else None
    disallowed = [e for e in entries if not e['allowed']]
    if disallowed:
        problems.append('%d missing ego not allowed' % len(disallowed))
    report = {
        'section_1_1': 'NOT_APPLICABLE (dev has no sample-gate H5; not replaced by another comparison)',
        'dtype_shape_reference': 'batch-6 sample record signature (compare=False)',
        'anchors': n, 'ego_expected': n, 'ego_records': len(ego_present), 'ego_missing_count': len(entries),
        'ego_missing_by_category': dict(collections.Counter(e['category'] for e in entries)),
        'ego_missing': entries, 'non_ego_records': non_ego, 'records_total': len(prov),
        'provenance_checks': prov_checks, 'dev_filter_confirmation': filt, 'problems': problems,
        'registered_evaluation_population': 'ego records (center_objects_id == metadata.sdc_id); count = ego_records',
        'non_ego_records_status': 'counted only, each mapped to a manifest dev anchor; not a registered population',
        'scoring_window_rule': 'protocol +0.1 s .. +3.0 s common valid frames applied at evaluation, not at write',
    }
    return {'ok': not problems, 'report': report}


def run_dev_batch(cfg, client, ledger_status, free_bytes, launcher, proof, tree_state, judge, D, sleep=time.sleep):
    """d_parent.run_batch, step for step, with the reviewed dev differences (dev_write_accept, dev product
    acceptance, dev_judgement).  Same four gates, single reserve/authorize, hold -> close_held, no retry/delete."""
    receipt = {'schema': 'cl61-d-parent-receipt-v1', 'variant': 'cl63-dev', 'batch_id': cfg['batch_id'], 'steps': []}
    step = lambda name, **kw: receipt['steps'].append({'step': name, 't_ns': time.time_ns(), **kw})
    output = Path(cfg['output_root'])
    reservation = D.batch_reservation(cfg['reservation_targets'])
    receipt['reservation_bytes'] = reservation
    if output.exists() or output.is_symlink():
        raise D.Stop('product dir already exists; no overwrite/resume')
    if not output.parent.is_dir():
        raise D.Stop('product parent dir missing')
    import shared_budget
    status = ledger_status()
    sums = {'unwritten': status['inflight_unwritten_bytes'],
            'artifacts': [{'stage': s, 'actual_allocated_bytes': v['committed_bytes']} for s, v in status['stages'].items()],
            'reservations': [r for r in status['reservations'] if r['state'] in ('ACTIVE', 'HELD')]}
    budgets = {s: {'cap_bytes': v['cap_bytes'], 'fixed_overhead_bytes': v['fixed_overhead_bytes']} for s, v in status['stages'].items()}
    gates = shared_budget.evaluate(sums, {'reserve_free_bytes': status['reserve_free_bytes'], 'budgets': budgets},
                                   free_bytes(), dict(cfg['future_by_stage']), {'autobot_h5': reservation})
    step('budget_four_gates', result=gates)
    shared_budget.require(gates)
    last = {'outer': None}
    res = client.reserve(task_id=cfg['task_id'], stage='autobot_h5', component=cfg['component'],
                         output_root=str(output), bytes_requested=reservation)
    token = res['token']
    receipt['token'] = token
    step('reserve', result=res)
    try:
        step('authorize_write', result=client.authorize_write(token=token, actual_written_bytes=0,
                                                              next_write_bytes=reservation))
        output.mkdir(mode=0o755)
        step('mkdir', path=str(output))
        write_accepted = False
        for role in ('WRITE', 'VERIFY'):
            run = launcher(role)
            last['outer'] = run['outer']
            step('shell_' + role, returncode=run['returncode'], killed_by_parent=run['killed_by_parent'],
                 last_line=run['lines'][-1] if run['lines'] else None, stderr_tail=run['stderr'][-2000:])
            p = proof(run)
            step('exit_proof_' + role, result=p)
            if not p['ok']:
                raise D.Stop('exit proof failed after ' + role)
            if role == 'WRITE' and run['returncode'] != 0:
                accept = dev_write_accept(output, run, cfg)
                step('dev_write_accept', result=accept)
                if not accept['ok']:
                    raise D.Stop('WRITE shell returned %d' % run['returncode'])
                write_accepted = True
            elif run['returncode'] != 0:
                raise D.Stop(role + ' shell returned %d' % run['returncode'])
        checks = D.product_checks(output, reservation, cfg)
        acceptance = dev_product_acceptance(checks, write_accepted)
        step('product_checks', result=checks, dev_acceptance=acceptance)
        if not acceptance['ok']:
            raise D.Stop('product checks failed')

        def run_filter(scenes):
            frun = launcher('DEVFILTER', scenes)
            last['outer'] = frun['outer']
            step('shell_DEVFILTER', returncode=frun['returncode'], killed_by_parent=frun['killed_by_parent'],
                 scenes=len(scenes), stderr_tail=frun['stderr'][-2000:])
            fp = proof(frun)
            step('exit_proof_DEVFILTER', result=fp)
            return frun, fp, str(Path(frun['receipt_path']).parent)
        judgement = judge(output, run_filter)
        receipt['dev'] = judgement['report']
        step('dev_judgement', ok=judgement['ok'], problems=judgement['report']['problems'])
        if not judgement['ok']:
            raise D.Stop('dev judgement failed: %s' % judgement['report']['problems'][:5])
        first = tree_state(output)
        sleep(2.0)
        second = tree_state(output)
        step('two_snapshots', first=first, second=second)
        if first != second:
            raise D.Stop('product tree changed between snapshots')
        manifest = D.sha256_manifest(output)
        if second['actual_allocated_bytes'] > reservation:
            raise D.Stop('allocated bytes exceed reservation')
        commit = client.commit(token=token, actual_allocated_bytes=second['actual_allocated_bytes'],
                               artifact_path=str(output), sha256=manifest)
        after = tree_state(output)
        same = after == second and D.sha256_manifest(output) == manifest
        step('commit', result=commit, manifest_sha256=manifest, post_commit_tree_equal=same)
        receipt['status'] = 'COMMITTED' if same else 'COMMITTED_TREE_CHANGED_AFTER_COMMIT'
        return receipt
    except BaseException as exc:
        receipt['failure'] = '%s: %s' % (type(exc).__name__, exc)
        try:
            actual = tree_state(output)['actual_allocated_bytes'] if output.exists() else 0
            step('hold', result=client.hold(token=token, actual_written_bytes=actual, reason=receipt['failure'][:1000]))
            kwargs = {'token': token, 'expected_task_id': cfg['task_id'], 'expected_output_root': str(output)}
            if last['outer'] and last['outer'].get('start_ticks') is not None:
                kwargs.update(worker_pid=last['outer']['pid'], worker_start_ticks=last['outer']['start_ticks'])
            if output.exists():
                step('close_held', result=client.close_held(**kwargs))
                receipt['status'] = 'FAILED_HELD_CLOSED'
            else:
                receipt['status'] = 'FAILED_HELD_ROOT_MISSING'
        except BaseException as inner:
            receipt['status'] = 'FAILED_HOLD_OR_CLOSE_UNCONFIRMED'
            receipt['hold_error'] = '%s: %s' % (type(inner).__name__, inner)
        return receipt


def batch_receipts(control, batch_id):
    found = []
    for path in sorted((control / batch_id).glob('*/BATCH_RECEIPT.json')):
        doc = load_json(path)
        found.append((path, doc if isinstance(doc, dict) else {}))
    return found


def step_of(receipt, name):
    return next((s for s in receipt.get('steps', []) if s['step'] == name), None)


def start_problems(seq, idx0, control, status, D, C):
    """Explicit resume: each earlier batch has exactly one COMMITTED receipt, its token is COMMITTED in the ledger
    for the same task/output, and its product tree (metadata state and content manifest) equals that receipt.
    The start batch and every later batch must have no product dir and no COMMITTED receipt."""
    problems = []
    by_token = {r['token']: r for r in status['reservations']}
    for e in seq[:idx0]:
        bid, out = e['batch_id'], Path(e['output_root'])
        committed = [(p, r) for p, r in batch_receipts(control, bid) if r.get('status') == 'COMMITTED']
        if len(committed) != 1:
            problems.append('%s: %d COMMITTED receipts' % (bid, len(committed)))
            continue
        path, rx = committed[0]
        res = by_token.get(rx.get('token'))
        if not res or res['state'] != 'COMMITTED':
            problems.append('%s: ledger state %s' % (bid, res and res['state']))
        elif res['task_id'] != e['task_id'] or res['output_root'] != str(out.resolve()):
            problems.append('%s: ledger task/output differs from the config' % bid)
        snaps, commit = step_of(rx, 'two_snapshots'), step_of(rx, 'commit')
        if not out.is_dir() or out.is_symlink():
            problems.append('%s: product dir missing' % bid)
        elif not snaps or not commit or commit.get('post_commit_tree_equal') is not True:
            problems.append('%s: receipt lacks snapshot/commit evidence' % bid)
        elif C._tree_state(out) != snaps['second']:
            problems.append('%s: product tree state differs from its receipt' % bid)
        elif D.sha256_manifest(out) != commit['manifest_sha256']:
            problems.append('%s: product content manifest differs from its receipt' % bid)
    for e in seq[idx0:]:
        if os.path.lexists(e['output_root']):
            problems.append('%s: product dir already exists' % e['batch_id'])
        if any(r.get('status') == 'COMMITTED' for _, r in batch_receipts(control, e['batch_id'])):
            problems.append('%s: already has a COMMITTED receipt' % e['batch_id'])
    return problems


def run_entry(cfg, seq, idx, client, D, C, shared_budget, control, run_tag, extra_common):
    entry = seq[idx]
    bid = entry['batch_id']
    bdir = control / bid / run_tag
    bdir.mkdir(parents=True)
    t0 = time.monotonic()
    future = future_obligations(seq, idx, D)
    bcfg = batch_cfg(cfg, entry, future['total'])
    ext = cfg['external_inflight_bytes']
    plan_sha, runs, units, status_calls = {}, {}, [], []
    serial = {**extra_common, 'run_tag': run_tag, 'position': '%d/%d' % (idx + 1, len(seq)), 'kind': entry['kind'],
              'judgement': entry['judgement'], 'external_inflight_bytes': ext, 'future_obligations': future,
              'reservation_targets': bcfg['reservation_targets'], 'naming_trace': NAMING_TRACE,
              'plan_sha256': plan_sha, 'scope_units': units, 'runs': runs, 'status_calls': status_calls}

    def ledger_status():
        s = dict(client.status())
        status_calls.append({'production_inflight': s['inflight_unwritten_bytes'], 'external_inflight': ext,
                             'current_free_bytes': s.get('current_free_bytes')})
        s['inflight_unwritten_bytes'] = s['inflight_unwritten_bytes'] + ext
        return s

    def free_bytes():
        v = os.statvfs(cfg['project_root'])
        return v.f_bavail * v.f_frsize

    launcher = make_launcher(bcfg, bdir, D, plan_sha, runs, units)
    proof = make_proof(bcfg, entry, D, C)
    log(event='batch_start', batch_id=bid, run_tag=run_tag, future_autobot_h5_bytes=future['total'])
    try:
        tokens = commit_tokens(entry, client.status())
        serial['commit_tokens'] = tokens
        if not tokens['ok']:
            receipt = {'status': 'STOPPED_BEFORE_RESERVE', 'failure': 'commit token check failed: not_committed=%s '
                       'expected_ledger_mismatch=%s source_matches=%s' % (tokens['not_committed'],
                                                                          tokens['expected_ledger_mismatch'],
                                                                          tokens['source_matches'])}
        elif entry['kind'] == 'TRAIN':
            receipt = D.run_batch(bcfg, client, ledger_status, free_bytes, launcher, proof, C._tree_state, sleep=SLEEP)
        else:
            receipt = run_dev_batch(bcfg, client, ledger_status, free_bytes, launcher, proof, C._tree_state,
                                    make_dev_judge(bcfg), D, sleep=SLEEP)
    except Exception as exc:  # run_batch / run_dev_batch handle everything after reserve; this is before or at reserve
        receipt = {'status': 'STOPPED_BEFORE_RESERVE', 'failure': '%s: %s' % (type(exc).__name__, exc),
                   'budget_rejected': isinstance(exc, shared_budget.BudgetRejected)}
    output = Path(bcfg['output_root'])
    v = load_json(output / 'verification.json') if output.is_dir() else None
    if entry['sample'] is not None:
        sc = (v or {}).get('sample_comparison')
        sc = sc if isinstance(sc, dict) else {}
        receipt['section_1_1'] = {'registered_sample_targets': entry['sample']['targets'],
                                  'sample_records': sc.get('sample_records'), 'records_equal': sc.get('records_equal'),
                                  'full_records': ((v or {}).get('census') or {}).get('records'),
                                  'scope': '%s/%s' % (sc.get('sample_records'), ((v or {}).get('census') or {}).get('records')),
                                  'status': sc.get('status')}
    else:
        receipt['section_1_1'] = 'NOT_APPLICABLE'
        if entry['kind'] == 'DEV':
            receipt.setdefault('dev', None)
    measured = {}
    for role, name in (('WRITE', RECEIPT_NAME['WRITE']), ('VERIFY', RECEIPT_NAME['VERIFY'])):
        rx = load_json(output / name) if output.is_dir() else None
        if rx:
            final = rx.get('cgroup_final') or {}
            measured[role] = {'memory.peak': final.get('memory.peak'), 'worker_exit': rx.get('worker_exit'),
                              'wall_seconds': ((rx.get('worker_end_unix_ns') or 0) - (rx.get('worker_start_unix_ns') or 0)) / 1e9,
                              'receipt_schema': rx.get('schema'), 'worker_rusage': rx.get('worker_rusage'),  # supervisor v2
                              'other_reaped': rx.get('other_reaped')}
        if role in runs and runs[role].get('ended_unix_ns'):
            measured.setdefault(role, {})['shell_seconds'] = round(
                (runs[role]['ended_unix_ns'] - runs[role]['started_unix_ns']) / 1e9, 2)
    receipt['measured'] = measured
    census = (v or {}).get('census') or {}
    receipt['int_form_kalman'] = census.get('int_form_kalman')  # verify v2/v2.1: count and per-record list
    checks = step_of(receipt, 'product_checks')
    h5_bytes = ((checks or {}).get('result') or {}).get('sizes', {}).get('0.h5')
    receipt['summary'] = {'h5_bytes': h5_bytes, 'records': census.get('records'),
                          'int_form_kalman_count': (census.get('int_form_kalman') or {}).get('count'),
                          'write_shell_seconds': measured.get('WRITE', {}).get('shell_seconds'),
                          'verify_shell_seconds': measured.get('VERIFY', {}).get('shell_seconds'),
                          'write_ru_maxrss_kib': (measured.get('WRITE', {}).get('worker_rusage') or {}).get('ru_maxrss_kib'),
                          'verify_ru_maxrss_kib': (measured.get('VERIFY', {}).get('worker_rusage') or {}).get('ru_maxrss_kib'),
                          'verification_version': (v or {}).get('version')}
    receipt['driver_version'] = DRIVER_VERSION
    receipt['serial'] = serial
    receipt['elapsed_seconds'] = round(time.monotonic() - t0, 1)
    data = json.dumps(receipt, sort_keys=True, indent=1, default=str).encode('utf-8')
    path = bdir / 'BATCH_RECEIPT.json'
    with open(path, 'xb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    snaps, commit = step_of(receipt, 'two_snapshots'), step_of(receipt, 'commit')
    progress = {'kind': 'batch_end', 't_ns': time.time_ns(), 'batch_id': bid, 'run_tag': run_tag,
                'status': receipt.get('status'), 'failure': receipt.get('failure'), 'token': receipt.get('token'),
                'reservation_bytes': receipt.get('reservation_bytes'),
                'committed_bytes': commit and commit['result']['committed_bytes'],
                'manifest_sha256': commit and commit['manifest_sha256'],
                'tree_state_sha256': snaps and snaps['second']['tree_state_sha256'],
                'future_autobot_h5_bytes': future['total'], 'receipt_path': str(path),
                'receipt_sha256': hashlib.sha256(data).hexdigest(), **receipt['summary']}
    with open(control / 'progress.jsonl', 'ab') as handle:  # append-only progress for read-only polling
        handle.write((json.dumps(progress, sort_keys=True) + '\n').encode('utf-8'))
        handle.flush()
        os.fsync(handle.fileno())
    log(event='batch_end', batch_id=bid, status=receipt.get('status'), failure=receipt.get('failure'))
    return receipt


def run(argv):
    cfg = load_config(argv[2], argv[3])
    start = argv[4]
    through = argv[5] if len(argv) > 5 else ORDER[-1]
    check_code(cfg)
    if start not in ORDER or through not in ORDER or ORDER.index(through) < ORDER.index(start):
        raise SystemExit('start/through must be batch ids of the fixed order, start <= through')
    sys.path[:0] = [cfg['code_dir'], cfg['c_dir']]
    import cross_stage_ledger as C
    import d_parent as D
    import shared_budget
    from ledger_client import LedgerClient
    control = Path(cfg['control_dir'])
    if not control.is_dir():
        raise SystemExit('control dir missing (it holds the driver logs)')
    client = LedgerClient(cfg['endpoint'])
    run_tag = 'run-%d' % time.time_ns()
    common = {'driver_pid': os.getpid(), 'driver_ppid_at_start': os.getppid(),
              'driver_sid': os.getsid(0) if hasattr(os, 'getsid') else None, 'config_sha256': argv[3],
              'start': start, 'through': through, 'driver_version': DRIVER_VERSION}
    log(event='driver_start', run_tag=run_tag, **common)
    seq = cfg['sequence']
    idx0, idx_end = ORDER.index(start), ORDER.index(through)
    problems = start_problems(seq, idx0, control, client.status(), D, C)
    if problems:
        refusal = {'kind': 'start_refused', 't_ns': time.time_ns(), 'run_tag': run_tag, **common, 'problems': problems}
        with open(control / ('START_REFUSED_%s.json' % run_tag), 'xb') as handle:
            handle.write(json.dumps(refusal, sort_keys=True, indent=1).encode('utf-8'))
        log(event='start_refused', problems=problems)
        return 3
    for idx in range(idx0, idx_end + 1):
        receipt = run_entry(cfg, seq, idx, client, D, C, shared_budget, control, run_tag, common)
        if receipt.get('status') != 'COMMITTED':
            log(event='driver_stop', batch_id=seq[idx]['batch_id'], status=receipt.get('status'))
            return 1
    log(event='driver_end', through=through)
    return 0


def launch(argv):
    """Start `run` detached from the SSH session: new session, stdin /dev/null, logs in the control dir."""
    cfg = load_config(argv[2], argv[3])
    control = Path(cfg['control_dir'])
    if not control.is_dir():
        raise SystemExit('control dir missing')
    tag = 'driver-%s-%d' % (argv[4], time.time_ns())
    child_argv = [cfg['python'], '-B', '-I', str(Path(cfg['code_dir']) / 'serial_driver.py'), 'run'] + argv[2:]
    with open(control / (tag + '.stdout.log'), 'xb') as out, open(control / (tag + '.stderr.log'), 'xb') as err:
        child = subprocess.Popen(child_argv, stdin=subprocess.DEVNULL, stdout=out, stderr=err, cwd=str(control),
                                 start_new_session=True, close_fds=True)
    info = {'event': 'driver_launched', 'pid': child.pid, 'argv': child_argv, 'logs': tag}
    try:
        rest = Path('/proc/%d/stat' % child.pid).read_text()
        fields = rest[rest.rfind(')') + 2:].split()
        info.update(ppid=int(fields[1]), sid=int(fields[3]), own_session=int(fields[3]) == child.pid)
    except OSError:
        info['stat'] = 'unavailable'
    print(json.dumps(info, sort_keys=True), flush=True)
    return 0


def main(argv):
    if len(argv) < 5 or argv[1] not in ('run', 'launch'):
        raise SystemExit(__doc__)
    return run(argv) if argv[1] == 'run' else launch(argv)


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
