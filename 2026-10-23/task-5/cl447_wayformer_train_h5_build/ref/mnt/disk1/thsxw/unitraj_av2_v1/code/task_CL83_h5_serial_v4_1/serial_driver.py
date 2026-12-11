#!/usr/bin/env python3
"""CL75 serial driver v4: train-s02 batches 7..20, dev, batches 2..5, batch 1 (CL v0.66 order), resumed at batch 9
(contract revision v0.74 修订版 12:00, SHA b1022060..., §2-§6, §10 (h)).

v3 behaviour kept: serial control (next batch only after COMMITTED; any other outcome ends the driver; no skip, no
retry), fresh four-gate budget per batch, one reserve / one authorize_write(0, R), hold -> close_held on failure,
dev cycle (run_dev_batch, reviewed semantics unchanged), §1.1 rules, append-only progress.jsonl, detached launch.

v4 additions:
  * train batches run run_train_batch (a step-for-step copy of d_parent.run_batch; d_parent itself unchanged):
      WRITE (unchanged writer path; its A-based checker may reject only by "checker exited 1", accepted when that
      is the sole failure) -> exit proof -> EXPECT shell (expected_set.py: S = E_stored and E_recalc over the whole
      scene manifest, S written and SHA-bound as checker inputs, then the bound checker with expectation = S) ->
      exit proof -> judgement (§3.4(i) membership, §3.4(ii)/(iii) fields -> PENDING_REVIEW, §3.2 H == S, order of
      S binding before the checker, §3.3 D = S △ A) -> VERIFY (verifier v2.2, unchanged checks) -> exit proof ->
      product checks -> two snapshots -> commit;
  * failure handling §3.2: stop, then hold -> close_held; a rejection by the ledger is recorded verbatim and the
    reservation stays ACTIVE/HELD (verification status and ledger state are recorded separately);
  * accept-residual (§4): read-only acceptance of a CLOSED_RESIDUAL product (three layers, shells with a read-only
    product dir, ACCEPTANCE record); no ledger write call at all;
  * resume (§10 (h)): start must be the registered batch 9; batches 6 and 7 COMMITTED; batch 8 by its ACCEPTANCE
    record, every field checked against the product and the ledger.

v4.1 (CL v0.83; user ruling 10/29 11:14 option 1, approval note 11:27) adds ONE NEW RESUME EXCEPTION:
  * the driver may build the independent train batches that follow a prior dev batch which was NOT accepted
    (dev-v1, ledger CLOSED_RESIDUAL), so that the dev residual awaiting a ruling stays isolated and kept and does not
    block them.  This is NOT treating CLOSED_RESIDUAL as another kind of ACCEPTED and does not change dev-v1's
    acceptance status; the residual and the old HELD 973eb53b stay billed; A5 and the training freeze gate are open.
  * the exception covers only the batch listed in resume.stopped_pending_ruling (only dev-v1 may be listed), bound
    in the config to batch_id, token, task_id, output_root, the residual tree_state, the failure receipt, the
    close_held receipt and the user ruling record (file + SHA).  It is checked BEFORE the ordinary prior-batch
    branch: a listed batch is never passed by the COMMITTED / ACCEPTED branch, and a listed batch whose state has
    changed (COMMITTED, HELD, missing, an ACCEPTANCE record) is refused.  The RPC status row has no residual
    tree_state: the tree_state recorded in the close_held receipt and the tree_state measured read-only on the
    residual now are separate values and both must equal the bound one.  Evidence files are read and SHA-checked
    in full, never only checked for presence.  Toward dev nothing is written, re-run or accepted; the ledger is used
    through RPC status only for it.  Every other prior batch is checked by the unchanged v4 rules.
  * resume.start comes from the config (a batch of the registered order) instead of the constant batch 9;
    `sequence` stays the full registered order; the new key `execution_list` is the only list executed
    (ORDER from resume.start to the end, no dev batch, no stopped batch); argv start must be its first element and
    through one of its elements.
  * code_sha256 also binds unitraj/datasets/common_utils.py, checked under unitraj_root (where the workers'
    stubbed `unitraj.datasets` package imports it from), not under code_dir.
  * schema cl75-serial-config-v4.1; a v4 config is refused (and v4 refuses a v4.1 config).
Nothing here deletes, renames, truncates or rewrites a product file.
argv: run|launch <config.json> <config-sha256> <start-batch-id> [<through-batch-id>]
      accept-residual|launch-accept <config.json> <config-sha256> <batch-id> <token> <output-root>
                      <expected-tree-state-sha256> <scene-manifest-sha256> [--ruling <ruling.json>]"""
import base64
import collections
import csv
import datetime
import gzip
import hashlib
import json
import os
import posixpath
import re
import subprocess
import sys
import time
from pathlib import Path

SCHEMA = 'cl75-serial-config-v4.1'
ORDER = (['train-s02-batch-%04d' % n for n in range(7, 21)] + ['dev-v1']
         + ['train-s02-batch-%04d' % n for n in range(2, 6)] + ['train-s02-batch-0001'])
# v4: RESUME_START = 'train-s02-batch-0009' (contract revision v0.74 §10 (h)); v4.1: config resume.start
EXCEPTION_BATCHES = ('dev-v1',)  # v4.1 resume exception (CL v0.83): the only batch resume.stopped_pending_ruling may list
EXCEPTION_FIELDS = ('batch_id', 'token', 'task_id', 'output_root', 'ledger_state', 'outcome', 'expected_tree_state_sha256',
                    'committed_residual_bytes', 'failure_receipt', 'close_held_receipt', 'ruling_record', 'ruling_sources')
EXCEPTION_RULING_SCHEMA = 'cl83-resume-exception-ruling-v1'
EXCEPTION_EFFECT = 'RESUME_PAST_STOPPED_BATCH_ONLY_NOT_ACCEPTANCE'
UNITRAJ_ROOT_FILES = ('unitraj/datasets/common_utils.py',)  # in code_sha256, checked under unitraj_root (v4.1)
NO_SAMPLE_ALLOWED = ('train-s02-batch-0001',)
PREFLIGHT = 'PREFLIGHT_REQUIRED'
CHECKER_SHA = 'dee552547910bbef51bc5eaf9fd0af4edcf87139862304a186fa20021a10d14f'
BASE_SHA = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
CHECKER_EXIT_1 = 'RuntimeError: checker exited 1'
NAMING_TRACE = "group names and dataset_name use W:414 batch_id + '_sample' (unchanged W)"
RECEIPT_NAME = {'WRITE': 'supervisor_receipt.json', 'VERIFY': 'supervisor_receipt_verify.json',
                'EXPECT': 'supervisor_receipt_expect.json', 'DEVFILTER': 'supervisor_receipt_devfilter.json',
                'ACCEPT_EXPECT': 'supervisor_receipt_accept_expect.json',
                'ACCEPT_VERIFY': 'supervisor_receipt_accept_verify.json'}
EXPECTED_CONFIG = {'past_len': 21, 'future_len': 60, 'trajectory_sample_interval': 1, 'only_train_on_ego': False,
                   'object_type': ['VEHICLE']}
CODE_FILES = ('d_parent.py', 'run_full_autobot_h5.py', 'base_dataset_provenance.py', 'shared_budget.py',
              'ledger_client.py', 'supervisor.py', 'verify_full_h5.py', 'serial_driver.py', 'dev_filter_confirm.py',
              'expected_set.py', 'v4_rules.py')
BATCH_COMMON = ('code_dir', 'c_dir', 'endpoint', 'project_root', 'python', 'e_dir', 'e_sha256', 'unitraj_root',
                'unitraj_source_sha256', 'provenance_base_dataset', 'read_config', 'tmpfs_bytes', 'rlimit_as_bytes',
                'wall_seconds', 'memory_max_bytes', 'checker_timeout_seconds', 'devfilter_rlimit_fsize_bytes',
                'code_sha256', 'metadrive_sha256', 'a_ego_exclusions')
BATCH_OWN = ('batch_id', 'task_id', 'component', 'output_root', 'a_targets', 'scene_manifest', 'conversion_binding',
             'start_tokens', 'dataset_mapping', 'scenario_root', 'targets')
SLEEP = time.sleep
DRIVER_VERSION = 'cl75-serial-v4.1'  # v3 cl63-serial-v3 (CL v0.72); v4 CL v0.75 (S / E_recalc / accept-residual / resume); v4.1 CL v0.83 (resume exception)
STATUS_ORDER = ('EXPECT_INVALID', 'ORDER_VIOLATION', 'MEMBERSHIP_MISMATCH', 'PENDING_REVIEW', 'S_NE_H', 'D_BLOCKED')
CST = datetime.timezone(datetime.timedelta(hours=8))


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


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


def write_new(path, data):
    with open(path, 'xb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())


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
    if set(cfg['code_sha256']) != set(CODE_FILES + UNITRAJ_ROOT_FILES):
        raise SystemExit('code_sha256 must list exactly %s' % (CODE_FILES + UNITRAJ_ROOT_FILES,))
    if type(cfg['external_inflight_bytes']) is not int or cfg['external_inflight_bytes'] < 0:
        raise SystemExit('external_inflight_bytes must be a nonnegative int')
    import v4_rules as R
    if (cfg.get('approved_contract_sha256') != R.APPROVED_CONTRACT_SHA256 or cfg.get('rule_version') != R.RULE_VERSION
            or cfg.get('checker_sha256') != CHECKER_SHA):
        raise SystemExit('config is not bound to the approved contract revision / rule version / checker')
    check_resume_config(cfg)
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
        if e['kind'] == 'TRAIN' and ok:
            ok = bool(e.get('conversion_binding')) != bool(e.get('start_tokens'))  # exactly one identity binding
        if not ok:
            raise SystemExit('invalid sequence entry: ' + e['batch_id'])
    return cfg


def is_binding(node):
    return (isinstance(node, dict) and isinstance(node.get('path'), str) and bool(node['path'])
            and isinstance(node.get('sha256'), str) and re.fullmatch('[0-9a-f]{64}', node['sha256']) is not None)


def check_resume_config(cfg):
    """v4.1 static resume checks on the config alone (the ledger and evidence are checked in start_problems):
    resume.start is a batch of the registered order; resume.stopped_pending_ruling lists at most the resume exception
    (dev-v1 only), complete, equal to its sequence entry and before the start, and nowhere else in the config as
    COMMITTED / ACCEPTED / acceptance target; execution_list is exactly the registered order from resume.start to its
    end, with no batch repeated, left out, reordered or added, and no dev or stopped batch."""
    resume = cfg['resume']
    start = resume.get('start')
    if start not in ORDER:
        raise SystemExit('resume start must be a batch of the registered order, not %r' % (start,))
    stopped = resume.get('stopped_pending_ruling')
    if not isinstance(stopped, list) or len(stopped) > len(EXCEPTION_BATCHES):
        raise SystemExit('resume.stopped_pending_ruling must be a list of at most %d entries' % len(EXCEPTION_BATCHES))
    by_id = {e['batch_id']: e for e in cfg['sequence']}
    stopped_ids = []
    for s in stopped:
        if not isinstance(s, dict):
            raise SystemExit('resume exception entry is not an object')
        lacking = [k for k in EXCEPTION_FIELDS if s.get(k) in (None, '', [], {})]
        if lacking:
            raise SystemExit('resume exception entry lacks binding fields %s' % lacking)
        bid = s['batch_id']
        if bid not in EXCEPTION_BATCHES or bid in stopped_ids:
            raise SystemExit('the resume exception covers only %s (once), not %r' % (EXCEPTION_BATCHES, bid))
        e = by_id[bid]
        if e['kind'] != 'DEV' or s['task_id'] != e['task_id'] or s['output_root'] != e['output_root']:
            raise SystemExit('resume exception entry differs from its sequence entry: ' + bid)
        if s['ledger_state'] != 'CLOSED_RESIDUAL':
            raise SystemExit('resume exception entry must be bound to ledger state CLOSED_RESIDUAL: ' + bid)
        if type(s['committed_residual_bytes']) is not int or s['committed_residual_bytes'] <= 0:
            raise SystemExit('resume exception committed_residual_bytes must be a positive int: ' + bid)
        if not re.fullmatch('[0-9a-f]{64}', str(s['expected_tree_state_sha256'])) or not re.fullmatch('[0-9a-f]{32}', str(s['token'])):
            raise SystemExit('resume exception tree_state / token malformed: ' + bid)
        if not (all(is_binding(s[k]) for k in ('failure_receipt', 'close_held_receipt', 'ruling_record'))
                and isinstance(s['ruling_sources'], list) and all(is_binding(b) for b in s['ruling_sources'])):
            raise SystemExit('resume exception evidence must be file bindings {path, sha256}: ' + bid)
        if ORDER.index(bid) >= ORDER.index(start):
            raise SystemExit('a resume exception batch must precede resume.start: ' + bid)
        stopped_ids.append(bid)
    for key in ('prior_committed', 'accepted'):
        both = [p['batch_id'] for p in resume[key] if p['batch_id'] in stopped_ids]
        if both:
            raise SystemExit('resume exception batch also listed in resume.%s: %s' % (key, both))
    if any(a['batch_id'] in stopped_ids for a in cfg['acceptance']):
        raise SystemExit('a resume exception batch cannot be an acceptance target of v4.1')
    elist = cfg.get('execution_list')
    if not isinstance(elist, list) or not elist or not all(isinstance(b, str) for b in elist):
        raise SystemExit('execution_list must be a non-empty list of batch ids')
    if len(set(elist)) != len(elist):
        raise SystemExit('execution_list repeats a batch: %s' % elist)
    outside = [b for b in elist if b not in ORDER]
    if outside:
        raise SystemExit('execution_list has batches outside the registered order: %s' % outside)
    if [b for b in elist if b in stopped_ids]:
        raise SystemExit('execution_list contains a stopped (resume exception) batch: %s' % elist)
    if [b for b in elist if by_id[b]['kind'] != 'TRAIN']:
        raise SystemExit('execution_list contains a dev batch; v4.1 never enters dev: %s' % elist)
    if elist[0] != start:
        raise SystemExit('execution_list must begin at resume.start %s' % start)
    if elist != ORDER[ORDER.index(start):]:
        raise SystemExit('execution_list must be the registered order from resume.start to its end %s, not %s'
                         % (ORDER[ORDER.index(start):], elist))


def check_code(cfg):
    code = Path(cfg['code_dir'])
    if Path(__file__).resolve() != (code / 'serial_driver.py').resolve():
        raise SystemExit('driver must run from the bound code dir')
    for name, digest in cfg['code_sha256'].items():
        base = Path(cfg['unitraj_root']) if name in UNITRAJ_ROOT_FILES else code  # v4.1: where the workers import it
        if sha_file(base / name) != digest:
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
    out['identity_binding'] = entry.get('conversion_binding') or entry.get('start_tokens')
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


def shell_section(bcfg, fsize, write_dir, role):
    return {'tmpfs_bytes': bcfg['tmpfs_bytes'], 'shm_bytes': 64 * 1024 * 1024, 'rlimit_fsize_bytes': fsize,
            'rlimit_as_bytes': bcfg['rlimit_as_bytes'], 'wall_seconds': bcfg['wall_seconds'], 'heartbeat_seconds': 10,
            'max_files': 16, 'hash_limit_bytes': 256 * 1024 * 1024, 'writable_dirs': [str(write_dir)],
            'product_dir': str(write_dir), 'receipt_name': RECEIPT_NAME[role]}


def devfilter_plan(bcfg, scenes, devdir):
    shell = shell_section(bcfg, bcfg['devfilter_rlimit_fsize_bytes'], devdir, 'DEVFILTER')
    plan = {'schema': 'cl63-devfilter-plan-v1', 'batch_id': bcfg['batch_id'], 'role': 'DEVFILTER', 'shell': shell,
            'devfilter': {'batch_id': bcfg['batch_id'], 'python': bcfg['python'], 'e_dir': bcfg['e_dir'],
                          'writer_sha256': bcfg['e_sha256']['run_dynamic_autobot_sample.py'],
                          'unitraj_root': bcfg['unitraj_root'], 'unitraj_source_sha256': bcfg['unitraj_source_sha256'],
                          'scenario_root': bcfg['scenario_root'], 'scenes': scenes,
                          'output': str(devdir / 'dev_filter_result.json')}}
    return plan, [bcfg['python'], '-B', '-I', str(Path(bcfg['code_dir']) / 'dev_filter_confirm.py')]


def expect_plan(bcfg, role, write_dir, fsize):
    """EXPECT (regular: writes expected_set.json into the product dir, the VERIFY write domain) or ACCEPT_EXPECT
    (residual acceptance: write domain only the control-dir acceptance folder)."""
    shell = shell_section(bcfg, fsize, write_dir, role)
    plan = {'schema': 'cl75-expect-plan-v1', 'batch_id': bcfg['batch_id'], 'role': role, 'shell': shell,
            'expect': {'batch_id': bcfg['batch_id'], 'python': bcfg['python'], 'code_dir': bcfg['code_dir'],
                       'code_sha256': {n: bcfg['code_sha256'][n] for n in ('dev_filter_confirm.py', 'v4_rules.py', 'expected_set.py')},
                       'unitraj_root': bcfg['unitraj_root'], 'unitraj_source_sha256': bcfg['unitraj_source_sha256'],
                       'e_dir': bcfg['e_dir'], 'writer_sha256': bcfg['e_sha256']['run_dynamic_autobot_sample.py'],
                       'metadrive_sha256': bcfg['metadrive_sha256'], 'checker_sha256': CHECKER_SHA,
                       'checker_timeout_seconds': bcfg['checker_timeout_seconds'],
                       'scene_manifest': bcfg['scene_manifest'], 'dataset_mapping': bcfg['dataset_mapping'],
                       'a_targets': bcfg['a_targets'], 'identity_binding': bcfg['identity_binding'],
                       'scenario_root': bcfg['scenario_root'], 'product_dir': bcfg['output_root'],
                       'output': str(Path(write_dir) / 'expected_set.json')}}
    return plan, [bcfg['python'], '-B', '-I', str(Path(bcfg['code_dir']) / 'expected_set.py')]


def make_launcher(bcfg, bdir, D, plan_sha, runs, units, accdir=None):
    reservation = D.batch_reservation(bcfg['reservation_targets'])

    def launcher(role, scenes=None):
        if role == 'DEVFILTER':
            devdir = bdir / 'devfilter'
            devdir.mkdir()
            plan, worker = devfilter_plan(bcfg, scenes, devdir)
        elif role == 'EXPECT':
            plan, worker = expect_plan(bcfg, role, Path(bcfg['output_root']), reservation)
        elif role == 'ACCEPT_EXPECT':
            plan, worker = expect_plan(bcfg, role, accdir, reservation)
        elif role == 'ACCEPT_VERIFY':  # verifier v2.2: product read-only, report into the acceptance folder
            plan, worker = D.build_plan(bcfg, 'VERIFY', reservation)
            plan['role'] = role
            plan['shell'] = shell_section(bcfg, reservation, accdir, role)
            plan['verify']['report_path'] = str(Path(accdir) / 'verification.json')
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
                   receipt_path=str(Path(plan['shell']['product_dir']) / plan['shell']['receipt_name']),
                   report_dir=str(plan['shell']['product_dir']))
        runs[role] = compact_run(run)
        log(event='shell_end', batch_id=bcfg['batch_id'], role=role, returncode=run['returncode'],
            killed_by_parent=run['killed_by_parent'])
        return run
    return launcher


def make_proof(bcfg, entry, D, C):
    def proof(run):
        p = D.exit_proof(run['unit'], run['outer'], bcfg['output_root'], C._processes_referencing)
        rx = load_json(run['receipt_path'])
        p['receipt_plan_sha256_matches'] = bool(rx) and rx.get('plan_sha256') == run['plan_sha256']
        p['swap_peak_zero'] = bool(rx) and str((rx.get('cgroup_final') or {}).get('memory.swap.peak')) == '0'
        ok = p['ok'] and p['receipt_plan_sha256_matches'] and p['swap_peak_zero']
        if run['role'] in ('VERIFY', 'ACCEPT_VERIFY') and run['returncode'] == 0:
            v = load_json(Path(run['report_dir']) / 'verification.json') or {}
            sc = v.get('sample_comparison')
            if entry['sample'] is not None:
                sc = sc if isinstance(sc, dict) else {}
                want = entry['sample']['targets']
                p['section_1_1_scope'] = {'registered_sample_targets': want, 'sample_records': sc.get('sample_records'),
                                          'records_equal': sc.get('records_equal'),
                                          'full_records': (v.get('census') or {}).get('records')}
                p['section_1_1_scope_ok'] = sc.get('sample_records') == sc.get('records_equal') == want
            else:  # verify v2.1+/v2.2 with compare=false records §1.1 explicitly as NOT_APPLICABLE (never PASS)
                p['section_1_1_scope'] = 'NOT_APPLICABLE'
                p['section_1_1_scope_ok'] = sc == v.get('section_1_1') == 'NOT_APPLICABLE'
            ok = ok and p['section_1_1_scope_ok']
        p['ok'] = ok
        log(event='exit_proof', batch_id=bcfg['batch_id'], role=run['role'], ok=ok)
        return p
    return proof


def write_accept(output, run, bcfg, expected):
    """WRITE exit 1 is accepted only when the writer finished and its sole failure is the bound checker rejecting
    the product against its expectation (A for train batches, ego-only for dev): v4 judges the product against S."""
    rx, gate = load_json(output / RECEIPT_NAME['WRITE']) or {}, load_json(output / 'gate_report.json') or {}
    checker = load_json(output / 'checker.stdout.json') or {}
    n = bcfg['expected_scene_count']
    checks = {
        'returncode_1': run['returncode'] == 1,
        'not_killed_by_parent': run['killed_by_parent'] is None,
        'supervisor_worker_exit_1': rx.get('worker_exit') == 1,
        'supervisor_no_stop_reason': 'stop_reason' in rx and rx['stop_reason'] is None,
        'gate_failure_is_checker_exit_1': (gate.get('status') == 'FAIL' and gate.get('error') == CHECKER_EXIT_1
                                           and gate.get('checker_returncode') == 1 and 'gate_report_error' not in gate),
        'checker_code_sha256': (checker.get('checker_execution') or {}).get('code_sha256') == CHECKER_SHA,
        'provenance_pass': (gate.get('provenance') or {}).get('status') == 'PASS',
        'every_scene_guarded_read': gate.get('scene_reads_verified') == n,
        'writer_expectation_as_registered': expected(gate.get('expected') or {}),
    }
    return {'ok': all(checks.values()), 'checks': checks}


def dev_write_accept(output, run, bcfg):
    n = bcfg['expected_scene_count']
    return write_accept(output, run, bcfg, lambda e: e == {'anchor_count': n, 'target_count': n,
                                                           'expected_ego_training_targets': n})


def train_write_accept(output, run, bcfg):
    n = bcfg['expected_scene_count']
    return write_accept(output, run, bcfg, lambda e: e.get('anchor_count') == n and e.get('target_count') == bcfg['targets'])


def product_acceptance(checks, write_accepted, expect_rx=None):
    """d_parent.product_checks (unchanged) read with the accepted-WRITE deviation (receipt FAILED + gate FAIL only
    after write_accept passed); v4 train batches also need a clean EXPECT receipt."""
    write_pair = ((checks['write_receipt_status'] == 'WORKER_EXIT_0' and checks['gate_status'] == 'PASS')
                  or (write_accepted and checks['write_receipt_status'] == 'FAILED' and checks['gate_status'] == 'FAIL'))
    ok = (checks['file_count_ok'] and checks['non_regular_entries'] == 0 and checks['max_file_size_ok']
          and checks['verify_receipt_status'] == 'WORKER_EXIT_0' and checks['write_no_oom_no_swap']
          and checks['verify_no_oom_no_swap'] and checks['verification_status'] == 'PASS' and write_pair)
    out = {'ok': bool(ok), 'write_pair_ok': bool(write_pair)}
    if expect_rx is not None:
        out['expect_receipt_ok'] = expect_rx.get('status') == 'WORKER_EXIT_0' and receipt_clean(expect_rx)
        out['ok'] = out['ok'] and out['expect_receipt_ok']
    return out


dev_product_acceptance = product_acceptance


def make_dev_judge(bcfg):
    def judge(output, run_filter):
        manifest = json.loads(bound_bytes(bcfg['scene_manifest'], 'dev scene manifest'))
        scenes = {(s['recording_id'], int(s['actual_anchor_timestamp_us'])): s for s in manifest['scenes']}
        return dev_judgement(output, scenes, bcfg['expected_scene_count'], bcfg['scenario_root'], run_filter)
    return judge


def dev_judgement(output, scenes, n, scenario_root, run_filter):
    """Reviewed dev semantics (unchanged from v3): expected ego ⊆ actual; a missing ego only with a native-log-
    consistent category AND the frozen trajectory_filter (re-run in its own shell) dropping that ego; non-ego
    records counted and mapped."""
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


def dev_difference_report(report):
    """The dev result in the unified difference-report shape (semantics unchanged; dev has no S)."""
    by = (report or {}).get('ego_missing_by_category') or {}
    allowed = sum(v for k, v in by.items() if k in ('FILTER_CONFIRMED', 'NO_CENTER_OBJECTS_FILTER_CONFIRMED'))
    missing = (report or {}).get('ego_missing_count') or 0
    return {'expected_source': 'DEV_EGO (reviewed dev semantics: one ego per anchor)', 'S_count': None,
            'A_count': (report or {}).get('ego_expected'),
            'counts': {'ego_present': (report or {}).get('ego_records'), 'ego_missing_allowed': allowed,
                       'ego_missing_blocked': missing - allowed, 'non_ego_counted': (report or {}).get('non_ego_records')},
            'details': {'ego_missing': (report or {}).get('ego_missing') or []},
            'passed': bool(report) and not report.get('problems')}


def a_rows_for(bcfg, keys):
    rows = {}
    with gzip.open(bound_bytes_path(bcfg['a_targets'], 'A list'), 'rt', encoding='utf-8-sig', newline='') as handle:
        for r in csv.DictReader(handle):
            key = (r['recording_id'], int(r['actual_anchor_timestamp_us']))
            if key in keys:
                rows[key] = json.loads(r['eligible_vehicle_track_ids_json'])
    return rows


def bound_bytes_path(binding, label):
    bound_bytes(binding, label)
    return Path(binding['path'])


def ego_exclusion_map(binding):
    doc = json.loads(bound_bytes(binding, 'A ego exclusions'))
    return {(r['recording_id'], int(r['actual_anchor_timestamp_us'])): r['all_reasons'] for r in doc['rows']}


def judge_expected(bcfg, es_path, plan_sha, R, ruling=None):
    """Driver-side judgement of one expected_set.json (§3.2-§3.4).  Returns verification_status and the report."""
    es = load_json(es_path)
    report = {'expected_set_sha256': sha_file(es_path) if Path(es_path).is_file() else None, 'problems': {}}
    statuses = []

    def fail(status, text):
        report['problems'].setdefault(status, []).append(text)
        if status not in statuses:
            statuses.append(status)
    if not isinstance(es, dict):
        fail('EXPECT_INVALID', 'expected_set.json missing or unreadable')
        return {'verification_status': 'EXPECT_INVALID', 'statuses': statuses, 'report': report}
    n = bcfg['expected_scene_count']
    inp = es.get('inputs') or {}
    for label, ok in (
            ('schema', es.get('schema') == 'cl75-expected-set-v1'), ('plan_sha256', es.get('plan_sha256') == plan_sha),
            ('batch_id', es.get('batch_id') == bcfg['batch_id']), ('rule_version', es.get('rule_version') == R.RULE_VERSION),
            ('approved_contract_sha256', es.get('approved_contract_sha256') == R.APPROVED_CONTRACT_SHA256),
            ('scene_manifest binding', inp.get('scene_manifest') == bcfg['scene_manifest']),
            ('a_targets binding', inp.get('a_targets') == bcfg['a_targets']),
            ('identity binding', inp.get('identity_binding') == bcfg['identity_binding']),
            ('base_dataset c190bd89', inp.get('base_dataset_sha256') == BASE_SHA),
            ('metadrive f4b440f4 binding', inp.get('metadrive_scenario_description_sha256') == bcfg['metadrive_sha256']),
            ('dev_filter_confirm SHA', inp.get('dev_filter_confirm_sha256') == bcfg['code_sha256']['dev_filter_confirm.py']),
            ('v4_rules SHA', inp.get('v4_rules_sha256') == bcfg['code_sha256']['v4_rules.py']),
            ('worker SHA', inp.get('worker_sha256') == bcfg['code_sha256']['expected_set.py']),
            ('filter config', inp.get('config') == EXPECTED_CONFIG),
            ('every manifest scene read and SHA-checked',
             (es.get('scenes') or {}).get('manifest') == (es.get('scenes') or {}).get('read') == n
             and not (es.get('scenes') or {}).get('failures')),
            ('stored summary untouched by E_recalc', (es.get('stored_summary_untouched') or {}).get('ok') is True),
            ('no preprocess error / filter always invoked',
             not (es.get('preprocess_errors') or {}).get('stored') and not (es.get('preprocess_errors') or {}).get('recalc'))):
        if not ok:
            fail('EXPECT_INVALID', label)
    anchors = es.get('anchors') or []
    s_triples = {(a['recording_id'], int(a['actual_anchor_timestamp_us']), t) for a in anchors for t in a['s_ids']}
    report['S_count'] = len(s_triples)

    # §3.4(i) membership: never released by any ruling
    mem = es.get('membership') or {}
    recount = [a for a in anchors if set(a['s_ids']) != set(a['erecalc_ids'])]
    if mem.get('mismatch_count') != len(recount):
        fail('EXPECT_INVALID', 'membership count differs from the anchor rows')
    if recount:
        fail('MEMBERSHIP_MISMATCH', '%d anchors: E_recalc != E_stored' % len(recount))
    report['membership_mismatches'] = mem.get('mismatches') or []

    # §3.4(ii)-(iv) fields
    num = es.get('numeric') or {}
    findings = list(num.get('out_of_rule') or [])
    findings += [{**t, 'track_id': None, 'field': '<track set>', 'kind': 'track_set_mismatch'}
                 for t in num.get('track_set_mismatches') or []]
    released, pending = R.apply_rulings(findings, ruling) if ruling else ([], findings)
    report['numeric'] = {'tracks_compared': num.get('tracks_compared'), 'fields_seen': sorted((num.get('fields_seen') or {})),
                         'within_tolerance': num.get('within_tolerance'), 'out_of_rule_count': len(findings),
                         'released_by_ruling': released, 'pending': pending,
                         'ruling_id': (ruling or {}).get('ruling_id')}
    if pending:
        fail('PENDING_REVIEW', '%d field findings outside the §3.4(ii) rule' % len(pending))

    # order: S written and bound before the checker started
    order = es.get('order') or {}
    if not (order.get('s_scan_done_unix_ns') or 0) <= (order.get('s_inputs_bound_unix_ns') or 0) <= (order.get('checker_started_unix_ns') or -1):
        fail('ORDER_VIOLATION', 'checker started before S was written and bound: %s' % order)

    # §3.2: checker with expectation = S; H == S
    chk = es.get('checker') or {}
    ins = chk.get('inputs') or {}
    out = chk.get('stdout_json') or {}
    try:
        targets_raw = base64.b64decode((ins.get('expected_targets') or {}).get('b64', ''))
        sample_raw = (ins.get('expected_sample') or {}).get('json', '').encode('utf-8')
        plan_raw = (ins.get('plan') or {}).get('json', '').encode('utf-8')
        cplan = json.loads(plan_raw)['batches'][0]
        sample = json.loads(sample_raw)
    except Exception as exc:
        fail('EXPECT_INVALID', 'checker inputs unreadable: %s' % exc)
        targets_raw, sample_raw, plan_raw, cplan, sample = b'', b'', b'', {}, {}
    binding_checks = {
        'targets SHA': sha_bytes(targets_raw) == (ins.get('expected_targets') or {}).get('sha256'),
        'sample SHA': sha_bytes(sample_raw) == (ins.get('expected_sample') or {}).get('sha256'),
        'plan SHA': sha_bytes(plan_raw) == (ins.get('plan') or {}).get('sha256'),
        'plan binds the S targets': (cplan.get('a_targets') or {}).get('sha256') == (ins.get('expected_targets') or {}).get('sha256'),
        'plan binds the S sample': (cplan.get('sample') or {}).get('sha256') == (ins.get('expected_sample') or {}).get('sha256'),
        'plan binds the manifest': cplan.get('scene_manifest') == bcfg['scene_manifest'],
        'sample carries S': {(r['recording_id'], int(r['actual_anchor_timestamp_us']), t)
                             for r in sample.get('anchors', []) for t in json.loads(r['eligible_vehicle_track_ids_json'])} == s_triples,
        'checker consumed this plan': (out.get('checker_execution') or {}).get('plan_sha256') == (ins.get('plan') or {}).get('sha256'),
        'checker consumed the S targets': out.get('a_sha256') == (ins.get('expected_targets') or {}).get('sha256'),
        'checker consumed the S sample': out.get('sample_sha256') == (ins.get('expected_sample') or {}).get('sha256'),
        'checker code dee55254': (out.get('checker_execution') or {}).get('code_sha256') == CHECKER_SHA,
    }
    for label, ok in binding_checks.items():
        if not ok:
            fail('S_NE_H', 'S binding: ' + label)
    sdc = {(e['identity'][0], int(e['identity'][1])): str(e['sdc_id']) for e in out.get('scene_sdc_evidence', [])}
    h = collections.Counter()
    for row in out.get('identity_count_table', []):
        if row.get('actual'):
            h[(row['identity'][0], int(row['identity'][1]), row['identity'][2])] += int(row['actual'])
    h_set = set(h)
    counts = {'missing': len(s_triples - h_set), 'extra': len(h_set - s_triples),
              'duplicates': sum(1 for v in h.values() if v > 1), 'unmapped': out.get('unmapped_count')}
    report['H_vs_S'] = {**counts, 'H_count': sum(h.values()), 'checker_status': out.get('status'),
                        'checker_returncode': chk.get('returncode'),
                        'missing_items': sorted(s_triples - h_set)[:50], 'extra_items': sorted(h_set - s_triples)[:50]}
    if not (chk.get('returncode') == 0 and out.get('status') == 'PASS' and counts['missing'] == counts['extra']
            == counts['duplicates'] == 0 and out.get('unmapped_count') == 0 and out.get('missing_count') == 0
            and out.get('unexpected_count') == 0 and out.get('duplicate_identity_count') == 0
            and out.get('targets_expected') == out.get('targets_actual') == len(s_triples)
            and out.get('scene_sdc_status') == 'PASS' and out.get('scene_sdc_mappings_expected') == n
            and out.get('scene_sdc_mappings_passed') == n and len(sdc) == n):
        fail('S_NE_H', 'checker (expectation = S): H != S or checker not PASS: %s' % counts)

    # §3.3 D = S △ A
    keys = {(a['recording_id'], int(a['actual_anchor_timestamp_us'])) for a in anchors}
    if bcfg['identity_binding']:
        doc = json.loads(bound_bytes(bcfg['identity_binding'], 'identity binding'))
        keys |= {(r['recording_id'], int(r['actual_anchor_timestamp_us'])) for r in doc['rows']}
    d = R.classify_d(anchors, a_rows_for(bcfg, keys), ego_exclusion_map(bcfg['a_ego_exclusions']))
    report['difference_report'] = {'expected_source': 'S (E_stored, contract revision v0.74 §2.1)', **d}
    if not d['passed']:
        fail('D_BLOCKED', 'class II %(class_II)d, reverse %(reverse)d, unclassified %(unclassified)d' % d['counts'])
    status = next((s for s in STATUS_ORDER if s in statuses), 'PASS')
    return {'verification_status': status, 'statuses': statuses, 'report': report}


def make_train_judge(bcfg, R):
    def judge(es_path, plan_sha, ruling=None):
        return judge_expected(bcfg, es_path, plan_sha, R, ruling=ruling)
    return judge


def ledger_settle(receipt, client, token, cfg, output, last, tree_state, step):
    """§3.2 (2)-(3): hold -> close_held; any ledger rejection recorded verbatim, nothing truncated or extended."""
    receipt['ledger_errors'] = []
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
        receipt['ledger_errors'].append({'type': type(inner).__name__, 'code': getattr(inner, 'code', None),
                                         'text': str(inner)})
    try:
        row = next((r for r in client.status()['reservations'] if r['token'] == token), None)
        receipt['ledger_state'] = row and row['state']
        receipt['ledger_actual_written_bytes'] = row and row['actual_written_bytes']
    except BaseException as exc:
        receipt['ledger_state'] = 'STATUS_UNAVAILABLE: %s' % exc
    receipt['ledger_unsettled'] = receipt.get('ledger_state') in ('ACTIVE', 'HELD')
    vs = receipt.get('verification_status') or 'FAILED'
    receipt['status_label'] = vs + (' + 未结清' if receipt['ledger_unsettled'] else ' + ' + str(receipt.get('ledger_state')))


def run_train_batch(cfg, client, ledger_status, free_bytes, launcher, proof, tree_state, judge, D, sleep=time.sleep):
    """d_parent.run_batch step for step, plus (§3, §6): accepted WRITE checker-only failure, EXPECT shell (S bound,
    then the checker with expectation = S), judgement, VERIFY v2.2, unified §3.2 failure handling."""
    receipt = {'schema': 'cl61-d-parent-receipt-v1', 'variant': 'cl75-train-v4', 'batch_id': cfg['batch_id'], 'steps': []}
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
        run = launcher('WRITE')
        last['outer'] = run['outer']
        step('shell_WRITE', returncode=run['returncode'], killed_by_parent=run['killed_by_parent'],
             last_line=run['lines'][-1] if run['lines'] else None, stderr_tail=run['stderr'][-2000:])
        p = proof(run)
        step('exit_proof_WRITE', result=p)
        if not p['ok']:
            raise D.Stop('exit proof failed after WRITE')
        write_accepted = False
        if run['returncode'] != 0:
            accept = train_write_accept(output, run, cfg)
            step('write_accept', result=accept)
            if not accept['ok']:
                raise D.Stop('WRITE shell returned %d' % run['returncode'])
            write_accepted = True
        erun = launcher('EXPECT')
        last['outer'] = erun['outer']
        step('shell_EXPECT', returncode=erun['returncode'], killed_by_parent=erun['killed_by_parent'],
             stderr_tail=erun['stderr'][-2000:])
        p = proof(erun)
        step('exit_proof_EXPECT', result=p)
        if not p['ok']:
            raise D.Stop('exit proof failed after EXPECT')
        if erun['returncode'] != 0:
            receipt['verification_status'] = 'EXPECT_INVALID'
            raise D.Stop('EXPECT shell returned %d' % erun['returncode'])
        judgement = judge(output / 'expected_set.json', erun['plan_sha256'])
        receipt['verification_status'] = judgement['verification_status']
        receipt['verification'] = judgement['report']
        step('expected_set_judgement', status=judgement['verification_status'], statuses=judgement['statuses'],
             problems=judgement['report']['problems'])
        if judgement['verification_status'] != 'PASS':
            raise D.Stop('verification %s' % judgement['verification_status'])
        vrun = launcher('VERIFY')
        last['outer'] = vrun['outer']
        step('shell_VERIFY', returncode=vrun['returncode'], killed_by_parent=vrun['killed_by_parent'],
             last_line=vrun['lines'][-1] if vrun['lines'] else None, stderr_tail=vrun['stderr'][-2000:])
        p = proof(vrun)
        step('exit_proof_VERIFY', result=p)
        if not p['ok']:
            receipt['verification_status'] = 'VERIFY_FAILED'
            raise D.Stop('exit proof failed after VERIFY')
        if vrun['returncode'] != 0:
            receipt['verification_status'] = 'VERIFY_FAILED'
            raise D.Stop('VERIFY shell returned %d' % vrun['returncode'])
        checks = D.product_checks(output, reservation, cfg)
        acceptance = product_acceptance(checks, write_accepted, load_json(output / RECEIPT_NAME['EXPECT']) or {})
        step('product_checks', result=checks, v4_acceptance=acceptance)
        if not acceptance['ok']:
            receipt['verification_status'] = 'PRODUCT_CHECKS_FAILED'
            raise D.Stop('product checks failed')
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
        receipt['ledger_state'] = 'COMMITTED'
        receipt['ledger_unsettled'] = False
        receipt['status_label'] = '%s + COMMITTED' % receipt.get('verification_status')
        return receipt
    except BaseException as exc:
        receipt['failure'] = '%s: %s' % (type(exc).__name__, exc)
        receipt.setdefault('verification_status', 'FAILED_BEFORE_JUDGEMENT')
        ledger_settle(receipt, client, token, cfg, output, last, tree_state, step)
        return receipt


def run_dev_batch(cfg, client, ledger_status, free_bytes, launcher, proof, tree_state, judge, D, sleep=time.sleep):
    """d_parent.run_batch, step for step, with the reviewed dev differences (dev_write_accept, dev product
    acceptance, dev_judgement).  Same four gates, single reserve/authorize, hold -> close_held, no retry/delete.
    Unchanged from v3 except the unified difference report and the recorded ledger state on failure."""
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
        receipt['verification'] = {'difference_report': dev_difference_report(judgement['report'])}
        step('dev_judgement', ok=judgement['ok'], problems=judgement['report']['problems'])
        if not judgement['ok']:
            receipt['verification_status'] = 'DEV_JUDGEMENT_FAILED'
            raise D.Stop('dev judgement failed: %s' % judgement['report']['problems'][:5])
        receipt['verification_status'] = 'PASS'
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
        receipt['ledger_state'] = 'COMMITTED'
        receipt['ledger_unsettled'] = False
        receipt['status_label'] = '%s + COMMITTED' % receipt.get('verification_status')
        return receipt
    except BaseException as exc:
        receipt['failure'] = '%s: %s' % (type(exc).__name__, exc)
        receipt.setdefault('verification_status', 'FAILED_BEFORE_JUDGEMENT')
        ledger_settle(receipt, client, token, cfg, output, last, tree_state, step)
        return receipt


def batch_receipts(control, batch_id):
    found = []
    for path in sorted((control / batch_id).glob('*/BATCH_RECEIPT.json')):
        doc = load_json(path)
        found.append((path, doc if isinstance(doc, dict) else {}))
    return found


def step_of(receipt, name):
    return next((s for s in receipt.get('steps', []) if s['step'] == name), None)


def product_identity(out, C):
    out = Path(out)
    return {'tree_state': C._tree_state(out), 'h5_sha256': sha_file(out / '0.h5'),
            'provenance_sha256': sha_file(out / 'provenance.jsonl')}


def read_bound_evidence(binding, label, problems, ev):
    """v4.1: read an evidence file in full and check its full SHA-256 (never presence only); None on any failure."""
    try:
        raw = Path(binding['path']).read_bytes()
    except OSError as exc:
        problems.append('%s unreadable: %s: %s' % (label, type(exc).__name__, exc))
        ev[label] = {'path': binding['path'], 'sha256_bound': binding['sha256'], 'sha256_read': None}
        return None
    ev[label] = {'path': binding['path'], 'sha256_bound': binding['sha256'], 'sha256_read': sha_bytes(raw), 'bytes': len(raw)}
    if ev[label]['sha256_read'] != binding['sha256']:
        problems.append('%s SHA %s differs from the bound %s' % (label, ev[label]['sha256_read'], binding['sha256']))
        return None
    return raw


def bound_json(binding, label, problems, ev):
    raw = read_bound_evidence(binding, label, problems, ev)
    try:
        doc = None if raw is None else json.loads(raw)
    except ValueError as exc:
        problems.append('%s is not JSON: %s' % (label, exc))
        return None
    if raw is not None and not isinstance(doc, dict):
        problems.append('%s is not a JSON object' % label)
        return None
    return doc


def resume_exception_problems(cfg, s, by_token, control, C):
    """v4.1 resume exception for one listed batch (dev-v1), every bound value re-read now, read-only: the RPC status
    row (no residual tree_state in it), the failure receipt, the close_held receipt, the ruling record and its user
    sources (each read in full, full SHA, identity and content against the binding), the residual's tree_state
    measured by stat only (no file opened), and the absence of an ACCEPTANCE record.  The batch is never written,
    re-run or accepted.  Returns (problems, evidence); the evidence keeps recorded and measured values apart."""
    problems = []
    token, out = s['token'], Path(s['output_root'])
    ev = {'batch_id': s['batch_id'], 'token': token, 'output_root': s['output_root'],
          'bound_tree_state_sha256': s['expected_tree_state_sha256'],
          'bound_committed_residual_bytes': s['committed_residual_bytes']}

    # ledger: RPC status only
    row = by_token.get(token)
    ev['ledger_row'] = row
    ev['ledger_tree_state_sha256'] = 'NOT_IN_RPC_STATUS (the status row has no tree_state; not filled from the config)'
    if not row:
        problems.append('listed, but the ledger has no reservation for token %s' % token)
    else:
        if row['state'] != s['ledger_state']:
            problems.append('ledger state %s, bound %s: state changed' % (row['state'], s['ledger_state']))
        for key, want in (('task_id', s['task_id']), ('output_root', s['output_root']), ('stage', 'autobot_h5'),
                          ('actual_written_bytes', s['committed_residual_bytes'])):
            if row.get(key) != want:
                problems.append('ledger %s %r differs from the bound %r' % (key, row.get(key), want))
    if str(out.resolve()) != s['output_root']:
        problems.append('bound output_root is not the resolved path %s' % out.resolve())

    # failure receipt
    rx = bound_json(s['failure_receipt'], 'failure_receipt', problems, ev)
    if rx is not None:
        want = {'schema': 'cl61-d-parent-receipt-v1', 'variant': 'cl63-dev', 'batch_id': s['batch_id'], 'token': token,
                'status': 'FAILED_HELD_CLOSED', 'status_label': s['outcome'], 'ledger_state': s['ledger_state'],
                'ledger_actual_written_bytes': s['committed_residual_bytes'], 'ledger_unsettled': False}
        bad = {k: rx.get(k) for k, v in want.items() if rx.get(k) != v}
        if bad:
            problems.append('failure receipt content differs from the binding: %s' % bad)
        if step_of(rx, 'commit') is not None or rx.get('verification_status') == 'PASS':
            problems.append('failure receipt records a commit / PASS')

    # close_held receipt (v4: the close_held step of the batch receipt, as for acceptance[].close_receipt)
    crx = bound_json(s['close_held_receipt'], 'close_held_receipt', problems, ev)
    recorded = None
    if crx is not None:
        close = (step_of(crx, 'close_held') or {}).get('result') or {}
        hold = (step_of(crx, 'hold') or {}).get('result') or {}
        recorded = close.get('residual') if isinstance(close.get('residual'), dict) else None
        ev['recorded_residual'] = recorded
        ev['recorded_tree_state_sha256'] = (recorded or {}).get('tree_state_sha256')
        checks = {'receipt batch_id / token': crx.get('batch_id') == s['batch_id'] and crx.get('token') == token,
                  'hold step of this token': hold.get('token') == token and hold.get('state') == 'HELD',
                  'close_held token': close.get('token') == token,
                  'close_held state CLOSED_RESIDUAL': close.get('state') == 'CLOSED_RESIDUAL',
                  'files_modified_or_deleted false': close.get('files_modified_or_deleted') is False,
                  'committed_residual_bytes': close.get('committed_residual_bytes') == s['committed_residual_bytes'],
                  'residual allocated = committed residual': (recorded or {}).get('actual_allocated_bytes') == s['committed_residual_bytes'],
                  'recorded residual tree_state = bound': ev['recorded_tree_state_sha256'] == s['expected_tree_state_sha256'],
                  'worker exit proof PID_START_IDENTITY_EXITED': (close.get('worker_exit_proof') or {}).get('mode') == 'PID_START_IDENTITY_EXITED'}
        bad = [k for k, ok in checks.items() if not ok]
        if bad:
            problems.append('close_held receipt differs from the binding: %s (recorded tree_state %s)'
                            % (bad, ev['recorded_tree_state_sha256']))

    # ruling record + the user text it rests on
    rec = bound_json(s['ruling_record'], 'ruling_record', problems, ev)
    texts = []
    for i, b in enumerate(s['ruling_sources']):
        raw = read_bound_evidence(b, 'ruling_source_%d' % i, problems, ev)
        texts.append(None if raw is None else raw.decode('utf-8', errors='replace'))
    if rec is not None:
        want = {'schema': EXCEPTION_RULING_SCHEMA, 'effect': EXCEPTION_EFFECT, 'acceptance_status': 'NOT_ACCEPTED',
                'batch_id': s['batch_id'], 'token': token, 'task_id': s['task_id'], 'output_root': s['output_root'],
                'ledger_state': s['ledger_state'], 'expected_tree_state_sha256': s['expected_tree_state_sha256'],
                'committed_residual_bytes': s['committed_residual_bytes'],
                'failure_receipt_sha256': s['failure_receipt']['sha256'],
                'close_held_receipt_sha256': s['close_held_receipt']['sha256'], 'execution_list': cfg['execution_list']}
        bad = {k: rec.get(k) for k, v in want.items() if rec.get(k) != v}
        if bad:
            problems.append('ruling record content differs from the binding: %s' % sorted(bad))
        ev['ruling_id'] = rec.get('ruling_id')
        srcs = rec.get('user_sources') if isinstance(rec.get('user_sources'), list) else []
        if [(x.get('name'), x.get('sha256')) for x in srcs if isinstance(x, dict)] != [
                (Path(b['path']).name, b['sha256']) for b in s['ruling_sources']]:
            problems.append('ruling record user_sources differ from the bound ruling_sources')
        else:
            for x, text in zip(srcs, texts):
                need = x.get('must_contain')
                if not isinstance(need, list) or not need:
                    problems.append('ruling record names no text to find in %s' % x.get('name'))
                elif text is not None:
                    gone = [n for n in need if not isinstance(n, str) or n not in text]
                    if gone:
                        problems.append('user source %s does not contain %s' % (x.get('name'), gone))

    # residual now: measured read-only (stat walk), compared with the bound and the recorded values separately
    if not out.is_dir() or out.is_symlink():
        problems.append('residual dir missing: the measured tree_state is not available')
        ev['measured_residual'] = ev['measured_tree_state_sha256'] = None
    else:
        try:
            measured = C._tree_state(out)
        except Exception as exc:
            measured = None
            problems.append('residual tree_state not measurable: %s: %s' % (type(exc).__name__, exc))
        ev['measured_residual'] = measured
        ev['measured_tree_state_sha256'] = (measured or {}).get('tree_state_sha256')
        if measured and measured['tree_state_sha256'] != s['expected_tree_state_sha256']:
            problems.append('measured residual tree_state %s differs from the bound %s'
                            % (measured['tree_state_sha256'], s['expected_tree_state_sha256']))
        if measured and recorded is not None and measured != {k: recorded.get(k) for k in measured}:
            problems.append('measured residual differs from the close_held record (recorded tree_state %s, measured %s)'
                            % (ev.get('recorded_tree_state_sha256'), measured['tree_state_sha256']))
    acc = control / 'acceptance' / ('ACCEPTANCE_%s.json' % token)
    ev['acceptance_record_present'] = os.path.lexists(acc)
    if ev['acceptance_record_present']:
        problems.append('an ACCEPTANCE record exists for this token (%s): state changed, the exception covers a '
                        'not-accepted batch only' % acc.name)
    return problems, ev


def start_problems(cfg, seq, idx0, control, status, D, C, evidence=None):
    """§10 (h) resume: batch 6 and 7 COMMITTED (ledger + product equal to their receipts), batch 8 by its ACCEPTANCE
    record (every field against the product and the ledger); the start batch and every later batch untouched.
    v4.1: the listed resume exception (dev-v1) is checked FIRST (resume_exception_problems; `evidence` collects what was
    read); a listed batch never enters the ordinary COMMITTED / ACCEPTED branch below."""
    import v4_rules as R
    problems = []
    by_token = {r['token']: r for r in status['reservations']}
    if seq[idx0]['batch_id'] != cfg['resume']['start']:
        problems.append('start %s is not the registered resume start %s' % (seq[idx0]['batch_id'], cfg['resume']['start']))
    stopped = {s['batch_id']: s for s in cfg['resume']['stopped_pending_ruling']}
    for bid, s in stopped.items():
        found, ev = resume_exception_problems(cfg, s, by_token, control, C)
        problems += ['%s: resume exception: %s' % (bid, p) for p in found]
        if evidence is not None:
            evidence[bid] = ev
    covered = set(stopped)
    for p in cfg['resume']['prior_committed']:
        bid, out = p['batch_id'], Path(p['output_root'])
        if bid in stopped:
            problems.append('%s: listed as a resume exception; the COMMITTED branch does not apply' % bid)
            continue
        covered.add(bid)
        try:
            rx = json.loads(bound_bytes(p['receipt'], bid + ' receipt'))
        except (OSError, ValueError) as exc:
            problems.append('%s: receipt %s' % (bid, exc))
            continue
        res = by_token.get(p['token'])
        if rx.get('status') != 'COMMITTED' or rx.get('token') != p['token']:
            problems.append('%s: receipt is not the COMMITTED receipt of token %s' % (bid, p['token']))
        if not res or res['state'] != 'COMMITTED':
            problems.append('%s: ledger state %s' % (bid, res and res['state']))
        elif res['task_id'] != p['task_id'] or res['output_root'] != str(out.resolve()):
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
    for a in cfg['resume']['accepted']:
        bid, out = a['batch_id'], Path(a['output_root'])
        if bid in stopped:
            problems.append('%s: listed as a resume exception; the ACCEPTED branch does not apply' % bid)
            continue
        covered.add(bid)
        rec = load_json(a['acceptance_record'])
        if not isinstance(rec, dict):
            problems.append('%s: ACCEPTANCE record missing or unreadable' % bid)
            continue
        res = by_token.get(a['token'])
        want = {'schema': 'cl75-acceptance-v1', 'result': 'PASS', 'token': a['token'], 'batch_id': bid,
                'output_root': str(out), 'rule_version': R.RULE_VERSION,
                'approved_contract_sha256': R.APPROVED_CONTRACT_SHA256}
        for k, v in want.items():
            if rec.get(k) != v:
                problems.append('%s: ACCEPTANCE %s=%r, want %r' % (bid, k, rec.get(k), v))
        if not out.is_dir() or out.is_symlink():
            problems.append('%s: product dir missing' % bid)
        else:
            ident = product_identity(out, C)
            if ident['tree_state']['tree_state_sha256'] != rec.get('tree_state_sha256'):
                problems.append('%s: product tree_state differs from the ACCEPTANCE record' % bid)
            if ident['h5_sha256'] != rec.get('h5_sha256') or ident['provenance_sha256'] != rec.get('provenance_sha256'):
                problems.append('%s: 0.h5/provenance.jsonl SHA differs from the ACCEPTANCE record' % bid)
        if not res or res['state'] != 'CLOSED_RESIDUAL':
            problems.append('%s: ledger state %s, want CLOSED_RESIDUAL' % (bid, res and res['state']))
        elif res['actual_written_bytes'] != (rec.get('close_held') or {}).get('committed_residual_bytes'):
            problems.append('%s: ledger actual differs from the ACCEPTANCE record' % bid)
        elif res['task_id'] != rec.get('task_id') or res['output_root'] != str(out.resolve()):
            problems.append('%s: ledger task/output differs from the ACCEPTANCE record' % bid)
    for e in seq[:idx0]:
        if e['batch_id'] not in covered:
            problems.append('%s: earlier batch neither COMMITTED-checked nor ACCEPTED in the config' % e['batch_id'])
    for e in seq[idx0:]:
        if os.path.lexists(e['output_root']):
            problems.append('%s: product dir already exists' % e['batch_id'])
        if any(r.get('status') == 'COMMITTED' for _, r in batch_receipts(control, e['batch_id'])):
            problems.append('%s: already has a COMMITTED receipt' % e['batch_id'])
    return problems


def run_entry(cfg, seq, idx, client, D, C, shared_budget, control, run_tag, extra_common):
    import v4_rules as R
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
            receipt = run_train_batch(bcfg, client, ledger_status, free_bytes, launcher, proof, C._tree_state,
                                      make_train_judge(bcfg, R), D, sleep=SLEEP)
        else:
            receipt = run_dev_batch(bcfg, client, ledger_status, free_bytes, launcher, proof, C._tree_state,
                                    make_dev_judge(bcfg), D, sleep=SLEEP)
    except Exception as exc:  # run_*_batch handle everything after reserve; this is before or at reserve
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
    for role in ('WRITE', 'EXPECT', 'VERIFY'):
        rx = load_json(output / RECEIPT_NAME[role]) if output.is_dir() else None
        if rx:
            final = rx.get('cgroup_final') or {}
            measured[role] = {'memory.peak': final.get('memory.peak'), 'worker_exit': rx.get('worker_exit'),
                              'wall_seconds': ((rx.get('worker_end_unix_ns') or 0) - (rx.get('worker_start_unix_ns') or 0)) / 1e9,
                              'receipt_schema': rx.get('schema'), 'worker_rusage': rx.get('worker_rusage'),
                              'other_reaped': rx.get('other_reaped')}
        if role in runs and runs[role].get('ended_unix_ns'):
            measured.setdefault(role, {})['shell_seconds'] = round(
                (runs[role]['ended_unix_ns'] - runs[role]['started_unix_ns']) / 1e9, 2)
    receipt['measured'] = measured
    census = (v or {}).get('census') or {}
    receipt['int_form_kalman'] = census.get('int_form_kalman')
    checks = step_of(receipt, 'product_checks')
    h5_bytes = ((checks or {}).get('result') or {}).get('sizes', {}).get('0.h5')
    dr = (receipt.get('verification') or {}).get('difference_report') or {}
    receipt['summary'] = {'h5_bytes': h5_bytes, 'records': census.get('records'),
                          'int_form_kalman_count': (census.get('int_form_kalman') or {}).get('count'),
                          'S_count': dr.get('S_count'), 'A_count': dr.get('A_count'),
                          'class_I_count': (dr.get('counts') or {}).get('class_I'),
                          'verification_status': receipt.get('verification_status'),
                          'ledger_state': receipt.get('ledger_state'), 'status_label': receipt.get('status_label'),
                          'write_shell_seconds': measured.get('WRITE', {}).get('shell_seconds'),
                          'expect_shell_seconds': measured.get('EXPECT', {}).get('shell_seconds'),
                          'verify_shell_seconds': measured.get('VERIFY', {}).get('shell_seconds'),
                          'write_ru_maxrss_kib': (measured.get('WRITE', {}).get('worker_rusage') or {}).get('ru_maxrss_kib'),
                          'expect_ru_maxrss_kib': (measured.get('EXPECT', {}).get('worker_rusage') or {}).get('ru_maxrss_kib'),
                          'verify_ru_maxrss_kib': (measured.get('VERIFY', {}).get('worker_rusage') or {}).get('ru_maxrss_kib'),
                          'verification_version': (v or {}).get('version')}
    receipt['driver_version'] = DRIVER_VERSION
    receipt['serial'] = serial
    receipt['elapsed_seconds'] = round(time.monotonic() - t0, 1)
    data = json.dumps(receipt, sort_keys=True, indent=1, default=str).encode('utf-8')
    path = bdir / 'BATCH_RECEIPT.json'
    write_new(path, data)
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
    log(event='batch_end', batch_id=bid, status=receipt.get('status'), failure=receipt.get('failure'),
        verification_status=receipt.get('verification_status'), ledger_state=receipt.get('ledger_state'))
    return receipt


def imports(cfg):
    sys.path[:0] = [cfg['code_dir'], cfg['c_dir']]
    import cross_stage_ledger as C
    import d_parent as D
    import shared_budget
    from ledger_client import LedgerClient
    return C, D, shared_budget, LedgerClient


def run(argv):
    cfg = load_config(argv[2], argv[3])
    elist = cfg['execution_list']
    start = argv[4]
    through = argv[5] if len(argv) > 5 else elist[-1]
    check_code(cfg)
    if start != elist[0] or through not in elist:  # v4.1: only the execution_list, from its first batch
        raise SystemExit('start must be the first batch of execution_list %s and through one of its batches' % elist)
    C, D, shared_budget, LedgerClient = imports(cfg)
    control = Path(cfg['control_dir'])
    if not control.is_dir():
        raise SystemExit('control dir missing (it holds the driver logs)')
    client = LedgerClient(cfg['endpoint'])
    run_tag = 'run-%d' % time.time_ns()
    common = {'driver_pid': os.getpid(), 'driver_ppid_at_start': os.getppid(),
              'driver_sid': os.getsid(0) if hasattr(os, 'getsid') else None, 'config_sha256': argv[3],
              'start': start, 'through': through, 'driver_version': DRIVER_VERSION, 'execution_list': elist}
    log(event='driver_start', run_tag=run_tag, **common)
    seq = cfg['sequence']
    idx0 = ORDER.index(start)
    evidence = {}
    problems = start_problems(cfg, seq, idx0, control, client.status(), D, C, evidence=evidence)
    common['resume_exception'] = evidence
    log(event='resume_exception_checked', evidence=evidence)
    if problems:
        refusal = {'kind': 'start_refused', 't_ns': time.time_ns(), 'run_tag': run_tag, **common, 'problems': problems}
        write_new(control / ('START_REFUSED_%s.json' % run_tag), json.dumps(refusal, sort_keys=True, indent=1).encode('utf-8'))
        log(event='start_refused', problems=problems)
        return 3
    for idx in [ORDER.index(b) for b in elist[:elist.index(through) + 1]]:  # v4.1: exactly the execution_list
        receipt = run_entry(cfg, seq, idx, client, D, C, shared_budget, control, run_tag, common)
        if receipt.get('status') != 'COMMITTED':
            log(event='driver_stop', batch_id=seq[idx]['batch_id'], status=receipt.get('status'),
                verification_status=receipt.get('verification_status'), ledger_state=receipt.get('ledger_state'))
            return 1
    log(event='driver_end', through=through)
    return 0


class StatusOnly:
    """accept-residual talks to the ledger through this proxy: status() only, no write interface exists."""

    def __init__(self, client):
        self._status = client.status

    def status(self):
        return self._status()


def accept_residual(argv):
    """§4: three layers, all read-only toward the product and the ledger; ACCEPTANCE record only when all pass."""
    import v4_rules as R
    cfg = load_config(argv[2], argv[3])
    bid, token, out_arg, want_tree, manifest_sha = argv[4:9]
    rest = argv[9:]
    ruling_path = rest[1] if rest[:1] == ['--ruling'] and len(rest) == 2 else None
    if rest and ruling_path is None:
        raise SystemExit('only --ruling <file> may follow the positional arguments')
    check_code(cfg)
    C, D, shared_budget, LedgerClient = imports(cfg)
    target = next((a for a in cfg['acceptance'] if a['batch_id'] == bid), None)
    entry = next((e for e in cfg['sequence'] if e['batch_id'] == bid), None)
    if (not target or not entry or target['token'] != token or target['output_root'] != out_arg
            or target['expected_tree_state_sha256'] != want_tree or entry['output_root'] != out_arg
            or entry['scene_manifest']['sha256'] != manifest_sha):
        raise SystemExit('arguments differ from the configured acceptance target')
    control = Path(cfg['control_dir'])
    client = StatusOnly(LedgerClient(cfg['endpoint']))
    out = Path(out_arg)
    tag = 'run-%d' % time.time_ns()
    accroot = control / 'acceptance'
    accroot.mkdir(exist_ok=True)
    accdir = accroot / token / tag
    accdir.mkdir(parents=True)
    report = {'schema': 'cl75-accept-residual-report-v1', 'batch_id': bid, 'token': token, 'output_root': out_arg,
              'expected_tree_state_sha256': want_tree, 'run_tag': tag, 'config_sha256': argv[3],
              'driver_version': DRIVER_VERSION, 'layers': {}, 'problems': []}
    problems = report['problems']
    close_rx = json.loads(bound_bytes(target['close_receipt'], 'close_held receipt'))
    close = (step_of(close_rx, 'close_held') or {}).get('result') or {}

    # (a) files complete
    if not out.is_dir() or out.is_symlink():
        problems.append('product dir missing')
        ident = None
    else:
        ident = product_identity(out, C)
    layer_a = {'close_held': close, 'identity_before': ident,
               'listing': sorted((p.name, p.stat().st_size) for p in out.iterdir()) if out.is_dir() else None}
    if close.get('token') != token or close.get('state') != 'CLOSED_RESIDUAL':
        problems.append('close_held record is not the CLOSED_RESIDUAL record of this token')
    if close.get('files_modified_or_deleted') is not False:
        problems.append('close_held files_modified_or_deleted is not false')
    if (close.get('residual') or {}).get('tree_state_sha256') != want_tree:
        problems.append('close_held residual tree_state differs from the expected tree_state')
    if ident and ident['tree_state'] != {k: (close.get('residual') or {}).get(k) for k in ident['tree_state']}:
        problems.append('product tree_state differs from the close_held residual (files changed)')
    report['layers']['a_files'] = layer_a

    # (b) billing and exit
    status = client.status()
    row = next((r for r in status['reservations'] if r['token'] == token), None)
    layer_b = {'ledger_row': row, 'worker_exit_proof': close.get('worker_exit_proof'),
               'product_references': C._processes_referencing(out, {os.getpid()}) if out.is_dir() else None}
    if not row or row['state'] != 'CLOSED_RESIDUAL':
        problems.append('ledger state %s, want CLOSED_RESIDUAL' % (row and row['state']))
    elif row['actual_written_bytes'] != close.get('committed_residual_bytes'):
        problems.append('ledger actual differs from the billed residual')
    elif row['task_id'] != entry['task_id'] or row['output_root'] != str(out.resolve()):
        problems.append('ledger task/output differs from the configured batch')
    if (close.get('worker_exit_proof') or {}).get('mode') != 'PID_START_IDENTITY_EXITED':
        problems.append('close_held worker exit proof is not PID_START_IDENTITY_EXITED')
    if layer_b['product_references']:
        problems.append('a process references the product dir')
    report['layers']['b_billing_exit'] = layer_b
    ruling = None
    if ruling_path:
        ruling = json.loads(Path(ruling_path).read_text(encoding='utf-8'))
        binding = {'token': token, 'h5_sha256': (ident or {}).get('h5_sha256'),
                   'provenance_sha256': (ident or {}).get('provenance_sha256'), 'tree_state_sha256': want_tree,
                   'scene_manifest_sha256': manifest_sha}
        rp = R.validate_ruling(ruling, binding)
        report['ruling'] = {'path': ruling_path, 'sha256': sha_file(ruling_path), 'ruling_id': ruling.get('ruling_id'),
                            'problems': rp}
        if rp:
            problems.extend('ruling: ' + p for p in rp)

    # (c) revised rules, product read-only
    if not problems:
        bcfg = batch_cfg(cfg, entry, 0)
        plan_sha, runs, units = {}, {}, []
        launcher = make_launcher(bcfg, accdir, D, plan_sha, runs, units, accdir=accdir)
        proof = make_proof(bcfg, entry, D, C)
        erun = launcher('ACCEPT_EXPECT')
        ep = proof(erun)
        judgement = judge_expected(bcfg, accdir / 'expected_set.json', erun['plan_sha256'], R, ruling=ruling) \
            if erun['returncode'] == 0 and ep['ok'] else {'verification_status': 'EXPECT_INVALID', 'statuses': ['EXPECT_INVALID'],
                                                         'report': {'shell': compact_run(erun), 'proof': ep}}
        vrun = launcher('ACCEPT_VERIFY')
        vp = proof(vrun)
        vreport = accdir / 'verification.json'
        v = load_json(vreport) or {}
        layer_c = {'expect': {'returncode': erun['returncode'], 'proof': ep, 'receipt_clean': receipt_clean(load_json(erun['receipt_path']))},
                   'judgement': judgement, 'verify': {'returncode': vrun['returncode'], 'proof': vp,
                                                      'status': v.get('status'), 'version': v.get('version')},
                   'runs': runs}
        if judgement['verification_status'] != 'PASS':
            problems.append('verification %s' % judgement['verification_status'])
        if not layer_c['expect']['receipt_clean']:
            problems.append('EXPECT receipt not clean')
        if not (vrun['returncode'] == 0 and vp['ok'] and v.get('status') == 'PASS' and v.get('version') == 'v2.2'):
            problems.append('verifier v2.2 full VERIFY did not pass')
        report['layers']['c_rules'] = layer_c
        # (d) product unchanged by the acceptance shells
        after = product_identity(out, C)
        report['identity_after'] = after
        if after != ident or after['tree_state']['tree_state_sha256'] != want_tree:
            problems.append('product identity changed during acceptance (tree_state/SHA)')
    report['result'] = 'PASS' if not problems else 'REFUSED'
    report_raw = json.dumps(report, sort_keys=True, indent=1, default=str).encode('utf-8')
    write_new(accdir / 'ACCEPT_RESIDUAL_REPORT.json', report_raw)
    if problems:
        log(event='accept_residual_refused', batch_id=bid, token=token, problems=problems)
        return 1
    j = report['layers']['c_rules']['judgement']['report']
    d = j['difference_report']
    record = {'schema': 'cl75-acceptance-v1', 'result': 'PASS', 'token': token, 'batch_id': bid, 'task_id': entry['task_id'],
              'output_root': out_arg, 'artifact_id': close.get('artifact_id'), 'close_held': close,
              'h5_sha256': ident['h5_sha256'], 'provenance_sha256': ident['provenance_sha256'],
              'tree_state_sha256': want_tree, 'expected_set_sha256': j['expected_set_sha256'],
              'verification_report_sha256': sha_file(vreport), 'verification_version': 'v2.2',
              'counts': {'S': d['S_count'], 'A': d['A_count'], **d['counts'],
                         'membership_mismatch': len(j['membership_mismatches']),
                         'numeric_out_of_rule': j['numeric']['out_of_rule_count'],
                         'numeric_released_by_ruling': len(j['numeric']['released_by_ruling'])},
              'ruling_id': (ruling or {}).get('ruling_id'),
              'decided_at': datetime.datetime.now(CST).isoformat(timespec='seconds') + ' (server clock, CST)',
              'rule_version': R.RULE_VERSION, 'approved_contract': R.APPROVED_CONTRACT,
              'approved_contract_label': R.APPROVED_CONTRACT_LABEL, 'approved_contract_sha256': R.APPROVED_CONTRACT_SHA256,
              'driver_version': DRIVER_VERSION, 'config_sha256': argv[3], 'report_sha256': sha_bytes(report_raw),
              'ledger_row_at_acceptance': row}
    raw = json.dumps(record, sort_keys=True, indent=1).encode('utf-8')
    write_new(accroot / ('ACCEPTANCE_%s.json' % token), raw)
    print(json.dumps({'event': 'acceptance_written', 'record': record, 'sha256': sha_bytes(raw)}, sort_keys=True), flush=True)
    return 0


def detach(cfg, child_args, tag):
    control = Path(cfg['control_dir'])
    if not control.is_dir():
        raise SystemExit('control dir missing')
    child_argv = [cfg['python'], '-B', '-I', str(Path(cfg['code_dir']) / 'serial_driver.py')] + child_args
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


def launch(argv):
    """Start `run` (or `accept-residual`) detached from the SSH session: new session, stdin /dev/null, logs in the
    control dir."""
    cfg = load_config(argv[2], argv[3])
    sub = 'run' if argv[1] == 'launch' else 'accept-residual'
    return detach(cfg, [sub] + argv[2:], 'driver-%s-%s-%d' % (sub, argv[4], time.time_ns()))


def main(argv):
    sys.path.insert(0, str(Path(__file__).resolve().parent))  # v4_rules beside this file (the bound code dir)
    if len(argv) >= 5 and argv[1] in ('run', 'launch'):
        return run(argv) if argv[1] == 'run' else launch(argv)
    if len(argv) >= 9 and argv[1] in ('accept-residual', 'launch-accept'):
        return accept_residual(argv) if argv[1] == 'accept-residual' else launch(argv)
    raise SystemExit(__doc__)


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
