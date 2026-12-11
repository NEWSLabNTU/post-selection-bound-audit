#!/usr/bin/env python3
"""CL v0.76.2 supplement for the COMMITTED batches 6 r2 and 7 (contract revision v0.74 修订版 12:00, SHA b1022060...,
§7): one read-only whole-batch S recomputation and H comparison per batch.  The product and the ledger are never
changed; the result is a registration attachment, not a release decision.

Per batch, in this order (PROMPT v0.76.2 §0 and stage A item 1):
  (a) files: ledger row (StatusOnly proxy, status() only) COMMITTED, token / task / output_root as configured, actual
      equal to the bound COMMITTED receipt; product tree_state and content manifest equal to that receipt (the same
      code as serial_driver v4 start_problems uses for batches 6 r2 / 7); identity_before = 0.h5 / provenance.jsonl
      SHA + tree_state.  Any problem: no shell, BLOCKED.
  (b) SUPP_EXPECT shell: the ACCEPT_EXPECT third-shell form and parameters (supervisor v2 PID 1, memory.max, swap 0,
      tmpfs, FSIZE = the batch reservation R), Landlock write domain only control/supplement/<token>/run-*, product
      read-only; worker = expected_set.py unchanged, checker dee55254 unchanged with expectation = S.
  (c) explicit checks (c1)-(c6), registered without any final result.
  (d) identity_after, must equal identity_before, tree_state unchanged: (c7).
  (e) only after (c7): mapping CONSISTENT / DIFFERENCES_REGISTERED / BLOCKED; record supplement/SUPPLEMENT_<token>.json
      (open 'xb'), printed to stdout for the local append-only register.  (c7) failing: no record, run report
      without a result field.  A BLOCKED batch 6 means batch 7 is not started.
judge_expected (serial_driver v4) is run for its status list only; the mapping reads (c1)-(c7) alone.
Nothing here deletes, renames, truncates or rewrites a product file; no ledger write interface is reachable.
B-0 (CL v0.81 P3, DRAFT_NOT_FROZEN; v0.76.2 stage A 待裁定 3): after layer (a) has passed and before any shell, the
product-reference check of serial_driver v4 accept_residual layer (b) (L1254, L1263-L1264, expression and problem text
unchanged); a hit refuses SUPP_EXPECT, records the run report without a result and exits EXIT_PRODUCT_REFERENCED (4),
distinct from BLOCKED (1).  Everything else is the v0.76.2 stage A tool (f7b0efb9) unchanged.
argv: run <config.json> <config-sha256>"""
import collections
import datetime
import gzip
import csv
import hashlib
import json
import os
import sys
import time
from pathlib import Path

SCHEMA = 'cl76-supplement-config-v1'
RECORD_SCHEMA = 'cl76-supplement-v1'
TOOL_VERSION = 'cl76-supplement-v1-b0'
EXIT_PRODUCT_REFERENCED = 4  # B-0: a process references the product dir; SUPP_EXPECT not started
PRODUCT_REFERENCED = 'BLOCKED_PRODUCT_REFERENCED'  # internal outcome of supplement_batch, never a record result
ROLE = 'SUPP_EXPECT'
RECEIPT = 'supervisor_receipt_supp_expect.json'
ORDER = ('train-s02-batch-0006', 'train-s02-batch-0007')  # §7: batch 6 r2 first; BLOCKED there stops batch 7
BATCH_KEYS = ('batch_id', 'token', 'task_id', 'component', 'output_root', 'receipt', 'committed_tree_state',
              'committed_actual_bytes', 'commit_manifest_sha256', 'reservation_bytes', 'targets', 'anchors',
              'scene_manifest', 'a_targets', 'conversion_binding', 'start_tokens', 'dataset_mapping', 'scenario_root')
RESULTS = ('CONSISTENT', 'DIFFERENCES_REGISTERED', 'BLOCKED')
STEP_ORDER = ('a_files', 'b_shell', 'c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7', 'map', 'write')
S_MOVING_DISTANCE_NOTE = ('not produced by the unchanged expected_set.py (it writes no per-track moving_distance); '
                          'left empty, see STAGE_A_REPORT')


def code_files():
    import serial_driver as S
    return tuple(S.CODE_FILES) + ('supplement_committed.py',)


def load_config(path, digest):
    import serial_driver as S
    import v4_rules as R
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise SystemExit('config SHA mismatch')
    cfg = json.loads(raw)
    if cfg.get('schema') != SCHEMA:
        raise SystemExit('unsupported config schema')
    missing = S.unbound(cfg)
    if missing:
        raise SystemExit('unbound preflight items, refusing to start: %s' % missing)
    if set(cfg['code_sha256']) != set(code_files()):
        raise SystemExit('code_sha256 must list exactly %s' % (code_files(),))
    if (cfg.get('approved_contract_sha256') != R.APPROVED_CONTRACT_SHA256 or cfg.get('rule_version') != R.RULE_VERSION
            or cfg.get('checker_sha256') != S.CHECKER_SHA):
        raise SystemExit('config is not bound to the approved contract revision / rule version / checker')
    sup = cfg.get('supplement') or {}
    batches = sup.get('batches') or []
    if tuple(sup.get('order') or ()) != ORDER or [b.get('batch_id') for b in batches] != list(ORDER):
        raise SystemExit('supplement order must be exactly %s' % (ORDER,))
    prior = {p['batch_id']: p for p in cfg['resume']['prior_committed']}
    seq = {e['batch_id']: e for e in cfg['sequence']}
    for b in batches:
        lack = [k for k in BATCH_KEYS if k not in b]
        if lack:
            raise SystemExit('supplement batch %s lacks %s' % (b.get('batch_id'), lack))
        p = prior.get(b['batch_id'])
        if not p or any(p[k] != b[k] for k in ('token', 'task_id', 'output_root', 'receipt')):
            raise SystemExit('supplement batch %s differs from resume.prior_committed' % b['batch_id'])
        if bool(b['conversion_binding']) == bool(b['start_tokens']):
            raise SystemExit('supplement batch %s needs exactly one identity binding' % b['batch_id'])
        e = seq.get(b['batch_id'])
        if e is not None and any(e[k] != b[k] for k in ('task_id', 'component', 'output_root', 'a_targets', 'scene_manifest',
                                                        'conversion_binding', 'start_tokens', 'dataset_mapping',
                                                        'scenario_root', 'targets', 'anchors')):
            raise SystemExit('supplement batch %s differs from its sequence entry' % b['batch_id'])
    if len({b['token'] for b in batches}) != len(batches):
        raise SystemExit('supplement tokens must be distinct')
    return cfg


def check_code(cfg):
    import serial_driver as S
    code = Path(cfg['code_dir'])
    if Path(__file__).resolve() != (code / 'supplement_committed.py').resolve():
        raise SystemExit('supplement tool must run from the bound code dir')
    if Path(S.__file__).resolve() != (code / 'serial_driver.py').resolve():
        raise SystemExit('serial_driver must be imported from the bound code dir')
    for name, digest in cfg['code_sha256'].items():
        if S.sha_file(code / name) != digest:
            raise SystemExit('code SHA mismatch: ' + name)
    if S.sha_file(Path(cfg['c_dir']) / 'cross_stage_ledger.py') != cfg['cross_stage_ledger_sha256']:
        raise SystemExit('cross_stage_ledger SHA mismatch')


def committed_problems(p, by_token, D, C, bound_bytes, step_of):
    """serial_driver v4 start_problems, per-batch block of resume.prior_committed (L968-L990), unchanged except that
    the loop's `continue` is a return (the test compares the two texts line by line)."""
    problems = []
    bid, out = p['batch_id'], Path(p['output_root'])
    try:
        rx = json.loads(bound_bytes(p['receipt'], bid + ' receipt'))
    except (OSError, ValueError) as exc:
        problems.append('%s: receipt %s' % (bid, exc))
        return problems, None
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
    return problems, rx


def layer_a(b, client, D, C):
    """(a) files.  Receipt field names used: steps[step=two_snapshots].second (tree_state), steps[step=commit].
    manifest_sha256 / .result.committed_bytes (actual) / .result.artifact_id."""
    import serial_driver as S
    status = client.status()
    by_token = {r['token']: r for r in status['reservations']}
    row = by_token.get(b['token'])
    problems, rx = committed_problems(b, by_token, D, C, S.bound_bytes, S.step_of)
    commit = S.step_of(rx or {}, 'commit') or {}
    snaps = S.step_of(rx or {}, 'two_snapshots') or {}
    receipt_actual = (commit.get('result') or {}).get('committed_bytes')
    receipt_tree = snaps.get('second')
    if rx is not None:
        if receipt_actual != b['committed_actual_bytes']:
            problems.append('receipt committed_bytes differs from the configured COMMITTED actual')
        if receipt_tree != b['committed_tree_state']:
            problems.append('receipt tree_state differs from the configured COMMITTED tree_state')
        if commit.get('manifest_sha256') != b['commit_manifest_sha256']:
            problems.append('receipt content manifest differs from the configured one')
        if rx.get('reservation_bytes') != b['reservation_bytes']:
            problems.append('receipt reservation differs from the configured R')
    if row is not None and row.get('actual_written_bytes') != receipt_actual:
        problems.append('ledger actual differs from the COMMITTED receipt (committed_bytes)')
    out = Path(b['output_root'])
    ident = S.product_identity(out, C) if out.is_dir() and not out.is_symlink() else None
    if ident and ident['tree_state'] != b['committed_tree_state']:
        problems.append('product tree_state differs from the configured COMMITTED tree_state')
    layer = {'ledger_row': row, 'receipt_sha256': b['receipt']['sha256'],
             'receipt_fields': {'tree_state': 'steps[two_snapshots].second', 'actual': 'steps[commit].result.committed_bytes',
                                'content_manifest': 'steps[commit].manifest_sha256'},
             'receipt_tree_state': receipt_tree, 'receipt_committed_bytes': receipt_actual,
             'receipt_artifact_id': (commit.get('result') or {}).get('artifact_id'),
             'identity_before': ident, 'problems': problems}
    return layer, problems, ident


def batch_cfg(cfg, b):
    import serial_driver as S
    out = {k: cfg[k] for k in S.BATCH_COMMON}
    out.update({k: b[k] for k in S.BATCH_OWN})
    out['expected_scene_count'] = b['anchors']
    out['reservation_targets'] = b['targets']
    out['identity_binding'] = b['conversion_binding'] or b['start_tokens']
    return out


def supp_plan(bcfg, rundir, fsize):
    """The ACCEPT_EXPECT plan of serial_driver v4 (same shell section and worker), role and receipt name renamed."""
    import serial_driver as S
    plan, worker = S.expect_plan(bcfg, 'ACCEPT_EXPECT', rundir, fsize)
    plan['role'] = ROLE
    plan['shell']['receipt_name'] = RECEIPT
    return plan, worker


def launch_supp(bcfg, rundir, fsize, D):
    """One SUPP_EXPECT shell; body of serial_driver v4 make_launcher for a single role."""
    import serial_driver as S
    plan, worker = supp_plan(bcfg, rundir, fsize)
    plan_path = rundir / 'plan_supp_expect.json'
    plan['shell']['worker_argv'] = worker + [str(plan_path)]
    data = json.dumps(plan, sort_keys=True, indent=1).encode('utf-8')
    with open(plan_path, 'xb') as handle:
        handle.write(data)
    plan_sha = hashlib.sha256(data).hexdigest()
    unit = D.unit_name(bcfg['batch_id'])
    wall = bcfg['wall_seconds']
    S.log(event='shell_start', batch_id=bcfg['batch_id'], role=ROLE, unit=unit, plan_sha256=plan_sha, wall_seconds=wall)
    seen = collections.Counter()

    def on_line(row):
        seen['n'] += 1
        if row.get('kind') != 'heartbeat' or seen['n'] % 30 == 1:
            S.log(event='supervisor_line', batch_id=bcfg['batch_id'], role=ROLE, row=row)
    run = D.launch_shell(unit, D.shell_command(unit, bcfg['memory_max_bytes'], bcfg['python'],
                                               str(Path(bcfg['code_dir']) / 'supervisor.py'), str(plan_path)),
                         wall + 600, str(rundir / 'shell_supp_expect.stderr'), on_line=on_line)
    run.update(role=ROLE, plan_sha256=plan_sha, wall_seconds=wall, receipt_path=str(rundir / RECEIPT),
               report_dir=str(rundir))
    S.log(event='shell_end', batch_id=bcfg['batch_id'], role=ROLE, returncode=run['returncode'],
          killed_by_parent=run['killed_by_parent'])
    return run, plan_sha


def s_binding_checks(bcfg, es):
    """judge_expected's binding checks (checker expectation = S), evaluated here as explicit (c1) items."""
    import base64
    import serial_driver as S
    chk = es.get('checker') or {}
    ins = chk.get('inputs') or {}
    out = chk.get('stdout_json') or {}
    anchors = es.get('anchors') or []
    s_triples = {(a['recording_id'], int(a['actual_anchor_timestamp_us']), t) for a in anchors for t in a['s_ids']}
    try:
        targets_raw = base64.b64decode((ins.get('expected_targets') or {}).get('b64', ''))
        sample_raw = (ins.get('expected_sample') or {}).get('json', '').encode('utf-8')
        plan_raw = (ins.get('plan') or {}).get('json', '').encode('utf-8')
        cplan = json.loads(plan_raw)['batches'][0]
        sample = json.loads(sample_raw)
        readable = True
    except Exception:
        targets_raw, sample_raw, plan_raw, cplan, sample, readable = b'', b'', b'', {}, {}, False
    return {
        'checker inputs readable': readable,
        'targets SHA': S.sha_bytes(targets_raw) == (ins.get('expected_targets') or {}).get('sha256'),
        'sample SHA': S.sha_bytes(sample_raw) == (ins.get('expected_sample') or {}).get('sha256'),
        'plan SHA': S.sha_bytes(plan_raw) == (ins.get('plan') or {}).get('sha256'),
        'plan binds the S targets': (cplan.get('a_targets') or {}).get('sha256') == (ins.get('expected_targets') or {}).get('sha256'),
        'plan binds the S sample': (cplan.get('sample') or {}).get('sha256') == (ins.get('expected_sample') or {}).get('sha256'),
        'plan binds the manifest': cplan.get('scene_manifest') == bcfg['scene_manifest'],
        'sample carries S': {(r['recording_id'], int(r['actual_anchor_timestamp_us']), t)
                             for r in sample.get('anchors', []) for t in json.loads(r['eligible_vehicle_track_ids_json'])} == s_triples,
        'checker consumed this plan': (out.get('checker_execution') or {}).get('plan_sha256') == (ins.get('plan') or {}).get('sha256'),
        'checker consumed the S targets': out.get('a_sha256') == (ins.get('expected_targets') or {}).get('sha256'),
        'checker consumed the S sample': out.get('sample_sha256') == (ins.get('expected_sample') or {}).get('sha256'),
        'checker code dee55254': (out.get('checker_execution') or {}).get('code_sha256') == S.CHECKER_SHA,
    }


def h_counter(es):
    out = ((es.get('checker') or {}).get('stdout_json')) or {}
    h = collections.Counter()
    for row in out.get('identity_count_table', []):
        if row.get('actual'):
            h[(row['identity'][0], int(row['identity'][1]), row['identity'][2])] += int(row['actual'])
    return h, out


def ego_exclusion_rows(binding):
    import serial_driver as S
    doc = json.loads(S.bound_bytes(binding, 'A ego exclusions'))
    return {(r['recording_id'], int(r['actual_anchor_timestamp_us'])): r for r in doc['rows']}


def checks_c1_c6(bcfg, b, es_path, plan_sha, run, proof, steps):
    """(c1)-(c6), each a dict with 'ok'; no result is formed here."""
    import serial_driver as S
    import v4_rules as R
    c = {}
    es = S.load_json(es_path)
    rx = S.load_json(run['receipt_path'])
    shell = {'worker_returncode_0': run['returncode'] == 0, 'exit_proof_ok': bool(proof.get('ok')),
             'receipt_clean_no_oom_no_swap': S.receipt_clean(rx), 'expected_set_readable': isinstance(es, dict)}
    try:
        judge = S.judge_expected(bcfg, es_path, plan_sha, R) if isinstance(es, dict) else None
    except Exception as exc:  # reported, and (c1) fails
        judge = {'verification_status': 'EXPECT_INVALID', 'statuses': ['EXPECT_INVALID'],
                 'report': {'problems': {'EXPECT_INVALID': ['judge_expected raised %s: %s' % (type(exc).__name__, exc)]}}}
    if not isinstance(es, dict):
        c['c1'] = {'ok': False, 'shell': shell, 'expect_invalid': ['expected_set.json missing or unreadable'],
                   'order': None, 's_binding': None}
        steps.append('c1')
        for k in ('c2', 'c3', 'c4', 'c5', 'c6'):
            c[k] = {'ok': False, 'not_computed': 'expected_set.json missing or unreadable'}
            steps.append(k)
        return c, judge, None
    order = es.get('order') or {}
    t = [order.get(k) for k in ('s_scan_done_unix_ns', 's_inputs_bound_unix_ns', 'checker_started_unix_ns',
                                'checker_ended_unix_ns')]
    order_ok = all(isinstance(x, int) for x in t) and t[0] <= t[1] <= t[2] <= t[3]
    expect_invalid = list(((judge or {}).get('report') or {}).get('problems', {}).get('EXPECT_INVALID', []))
    binding = s_binding_checks(bcfg, es)
    c['c1'] = {'ok': all(shell.values()) and not expect_invalid and order_ok and all(binding.values()),
               'shell': shell, 'expect_invalid': expect_invalid, 'order': {'time_points': order, 'ok': order_ok},
               's_binding': binding}
    steps.append('c1')

    anchors = es.get('anchors') or []
    recount = [a for a in anchors if set(a['s_ids']) != set(a['erecalc_ids'])]
    mem = es.get('membership') or {}
    c['c2'] = {'ok': not recount and mem.get('mismatch_count') == 0, 'mismatch_count_recomputed': len(recount),
               'mismatch_count_reported': mem.get('mismatch_count'),
               'mismatches': [{k: a[k] for k in ('recording_id', 'actual_anchor_timestamp_us', 'scenario_id')} for a in recount]}
    steps.append('c2')

    num = es.get('numeric') or {}
    findings = list(num.get('out_of_rule') or []) + [dict(t, kind='track_set_mismatch') for t in num.get('track_set_mismatches') or []]
    c['c3'] = {'ok': not findings and num.get('out_of_rule_count') == 0, 'out_of_rule_count': len(findings),
               'out_of_rule': findings[:200], 'within_tolerance_registered': num.get('within_tolerance'),
               'tracks_compared': num.get('tracks_compared')}
    steps.append('c3')

    s_triples = {(a['recording_id'], int(a['actual_anchor_timestamp_us']), t) for a in anchors for t in a['s_ids']}
    keys = {(a['recording_id'], int(a['actual_anchor_timestamp_us'])) for a in anchors}
    if bcfg['identity_binding']:
        doc = json.loads(S.bound_bytes(bcfg['identity_binding'], 'identity binding'))
        keys |= {(r['recording_id'], int(r['actual_anchor_timestamp_us'])) for r in doc['rows']}
    a_rows = S.a_rows_for(bcfg, keys)  # the configured A file, SHA-checked (the file the v3 checker consumed)
    a_triples = {(k[0], k[1], t) for k, ids in a_rows.items() for t in ids}
    h, out = h_counter(es)
    h_set = set(h)
    product_plan = S.load_json(Path(b['output_root']) / 'checker_plan.json') or {}
    v3_a = (((product_plan.get('batches') or [{}])[0]).get('a_targets') or {}).get('sha256')
    checker_ran = bool(out)
    hva = {'H_minus_A': len(h_set - a_triples), 'A_minus_H': len(a_triples - h_set),
           'duplicates': sum(1 for v in h.values() if v > 1), 'unmapped': out.get('unmapped_count')}
    c['c4'] = {'ok': checker_ran and hva['H_minus_A'] == hva['A_minus_H'] == hva['duplicates'] == 0 and hva['unmapped'] == 0
               and v3_a == b['a_targets']['sha256'],
               **hva, 'A_count': len(a_triples), 'H_count': sum(h.values()), 'checker_output_present': checker_ran,
               'a_file_sha256': b['a_targets']['sha256'], 'v3_checker_plan_a_sha256': v3_a,
               'H_minus_A_items': sorted(h_set - a_triples)[:200], 'A_minus_H_items': sorted(a_triples - h_set)[:200]}
    steps.append('c4')

    hvs = {'missing': len(s_triples - h_set), 'extra': len(h_set - s_triples), 'duplicates': hva['duplicates'],
           'unmapped': out.get('unmapped_count')}
    c['c5'] = {'ok': checker_ran, **hvs, 'S_count': len(s_triples), 'checker_status': out.get('status'),
               'checker_returncode': (es.get('checker') or {}).get('returncode'),
               'missing_items': sorted(s_triples - h_set), 'extra_items': sorted(h_set - s_triples)}
    steps.append('c5')

    d = R.classify_d(anchors, a_rows, S.ego_exclusion_map(bcfg['a_ego_exclusions']))
    c['c6'] = {'ok': True, 'counts': d['counts'], 'S_count': d['S_count'], 'A_count': d['A_count'], 'details': d['details']}
    steps.append('c6')
    return c, judge, es


def map_result(c):
    """§0, after (c7) only.  Returns (result, reasons)."""
    base = [k for k in ('c1', 'c2', 'c3', 'c4', 'c7') if not c[k]['ok']]
    if base:
        return 'BLOCKED', ['%s not passed' % k for k in base]
    c5, counts = c['c5'], c['c6']['counts']
    if not c5['ok']:
        return 'BLOCKED', ['c5 not computed']
    d_empty = all(counts[k] == 0 for k in ('class_I', 'class_II', 'reverse', 'unclassified'))
    if c5['extra'] == 0 and c5['missing'] == 0 and d_empty:
        return 'CONSISTENT', []
    class_i = {(x['recording_id'], int(x['actual_anchor_timestamp_us']), x['track_id']) for x in c['c6']['details']['class_I']}
    s_minus_h = {tuple(x) for x in c5['missing_items']}
    if (c5['extra'] == 0 and s_minus_h and s_minus_h == class_i
            and counts['class_II'] == counts['reverse'] == counts['unclassified'] == 0):
        return 'DIFFERENCES_REGISTERED', []
    reasons = []
    if c5['extra']:
        reasons.append('H \\ S not empty (%d)' % c5['extra'])
    if s_minus_h != class_i:
        reasons.append('S \\ H differs from the class I set')
    for k in ('class_II', 'reverse', 'unclassified'):
        if counts[k]:
            reasons.append('%s %d' % (k, counts[k]))
    if not s_minus_h and not d_empty:
        reasons.append('H = S but D not empty')
    return 'BLOCKED', reasons


def s_minus_h_details(c, es, egos):
    sid = {(a['recording_id'], int(a['actual_anchor_timestamp_us'])): a.get('scenario_id') for a in (es or {}).get('anchors') or []}
    out = []
    for rid, ts, t in sorted(tuple(x) for x in c['c5']['missing_items']):
        row = egos.get((rid, ts)) or {}
        out.append({'recording_id': rid, 'actual_anchor_timestamp_us': ts, 'scenario_id': sid.get((rid, ts)),
                    'track_id': t, 'a_exclusion_reasons': row.get('all_reasons'),
                    'a_moving_distance_m': row.get('moving_distance_m'),
                    's_moving_distance': None, 's_moving_distance_note': S_MOVING_DISTANCE_NOTE})
    return out


def supplement_batch(cfg, b, client, D, C, control, cfg_sha):
    import serial_driver as S
    import v4_rules as R
    out = Path(b['output_root'])
    tag = 'run-%d' % time.time_ns()
    suproot = control / 'supplement'
    suproot.mkdir(exist_ok=True)
    rundir = suproot / b['token'] / tag
    rundir.mkdir(parents=True)
    steps = []
    report = {'schema': 'cl76-supplement-run-report-v1', 'batch_id': b['batch_id'], 'token': b['token'],
              'output_root': b['output_root'], 'run_tag': tag, 'config_sha256': cfg_sha, 'tool_version': TOOL_VERSION,
              'steps': steps}

    def finish(name):
        raw = json.dumps(report, sort_keys=True, indent=1, default=str).encode('utf-8')
        S.write_new(rundir / name, raw)
        return S.sha_bytes(raw)

    layer, problems, ident = layer_a(b, client, D, C)
    steps.append('a_files')
    report['layer_a'] = layer
    if problems:
        report['outcome'] = 'REFUSED_BEFORE_SHELL (BLOCKED)'
        finish('SUPPLEMENT_RUN_REPORT.json')
        S.log(event='supplement_refused_layer_a', batch_id=b['batch_id'], token=b['token'], problems=problems)
        return 'BLOCKED'
    # B-0: serial_driver v4 accept_residual layer (b) product-reference check, before any shell (L1254, L1263-L1264)
    layer_b = {'product_references': C._processes_referencing(out, {os.getpid()}) if out.is_dir() else None}
    if layer_b['product_references']:
        problems.append('a process references the product dir')
    layer['product_references'] = layer_b['product_references']
    if problems:
        report['outcome'] = 'REFUSED_BEFORE_SHELL_PRODUCT_REFERENCED (BLOCKED)'
        layer['problems'] = problems
        finish('SUPPLEMENT_RUN_REPORT.json')
        S.log(event='supplement_refused_product_referenced', batch_id=b['batch_id'], token=b['token'],
              references=layer_b['product_references'])
        return PRODUCT_REFERENCED

    bcfg = batch_cfg(cfg, b)
    run, plan_sha = launch_supp(bcfg, rundir, b['reservation_bytes'], D)
    proof = S.make_proof(bcfg, {'sample': None}, D, C)(run)
    steps.append('b_shell')
    report['shell'] = {'run': S.compact_run(run), 'proof': proof, 'plan_sha256': plan_sha}

    c, judge, es = checks_c1_c6(bcfg, b, rundir / 'expected_set.json', plan_sha, run, proof, steps)
    report['checks'] = c
    report['judge_expected_statuses'] = (judge or {}).get('statuses')

    after = S.product_identity(out, C) if out.is_dir() and not out.is_symlink() else None
    c['c7'] = {'ok': after is not None and after == ident and after['tree_state'] == b['committed_tree_state'],
               'identity_before': ident, 'identity_after': after}
    steps.append('c7')
    if not c['c7']['ok']:
        report['record_status'] = 'INVALID'  # no result field anywhere: the mapping never ran
        finish('SUPPLEMENT_RUN_REPORT.json')
        S.log(event='supplement_invalid_c7', batch_id=b['batch_id'], token=b['token'])
        return 'BLOCKED'

    result, reasons = map_result(c)
    steps.append('map')
    egos = ego_exclusion_rows(bcfg['a_ego_exclusions'])
    es_sha = S.sha_file(rundir / 'expected_set.json') if (rundir / 'expected_set.json').is_file() else None
    record = {
        'schema': RECORD_SCHEMA, 'result': result, 'result_reasons': reasons, 'token': b['token'],
        'batch_id': b['batch_id'], 'task_id': b['task_id'], 'output_root': b['output_root'],
        'artifact_id': layer['receipt_artifact_id'], 'committed_receipt': {**b['receipt'], 'fields': layer['receipt_fields']},
        'h5_sha256': ident['h5_sha256'], 'provenance_sha256': ident['provenance_sha256'],
        'tree_state_sha256': ident['tree_state']['tree_state_sha256'], 'identity_before': ident, 'identity_after': after,
        'expected_set_sha256': es_sha, 'verification_report_sha256': None, 'verification_version': None,
        'counts': {'S': c['c6']['S_count'], 'A': c['c6']['A_count'], 'H': c['c4'].get('H_count'),
                   **c['c6']['counts'], 'membership_mismatch': c['c2'].get('mismatch_count_recomputed'),
                   'numeric_out_of_rule': c['c3'].get('out_of_rule_count')},
        'checks': {k: {'ok': c[k]['ok']} for k in ('c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7')},
        'c1': {k: c['c1'][k] for k in ('shell', 'expect_invalid', 'order', 's_binding')},
        'H_vs_A': {k: c['c4'].get(k) for k in ('H_minus_A', 'A_minus_H', 'duplicates', 'unmapped')},
        'H_vs_S': {k: c['c5'].get(k) for k in ('missing', 'extra', 'duplicates', 'unmapped')},
        'S_minus_H': s_minus_h_details(c, es, egos), 'D_details': c['c6'].get('details'),
        'within_tolerance': c['c3'].get('within_tolerance_registered'),
        'time_points': c['c1']['order']['time_points'] if c['c1'].get('order') else None,
        'verification_status': (judge or {}).get('verification_status'), 'statuses': (judge or {}).get('statuses'),
        'step_order': list(steps) + ['write'], 'ruling_id': None,
        'decided_at': datetime.datetime.now(S.CST).isoformat(timespec='seconds') + ' (server clock, CST)',
        'rule_version': R.RULE_VERSION, 'approved_contract': R.APPROVED_CONTRACT,
        'approved_contract_label': R.APPROVED_CONTRACT_LABEL, 'approved_contract_sha256': R.APPROVED_CONTRACT_SHA256,
        'driver_version': TOOL_VERSION, 'config_sha256': cfg_sha, 'ledger_row_at_supplement': layer['ledger_row'],
        'shell': {'plan_sha256': plan_sha, 'returncode': run['returncode'], 'receipt_path': run['receipt_path']}}
    steps.append('write')
    raw = json.dumps(record, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    S.write_new(suproot / ('SUPPLEMENT_%s.json' % b['token']), raw)
    report['result'] = result
    report['record_sha256'] = S.sha_bytes(raw)
    finish('SUPPLEMENT_RUN_REPORT.json')
    print(json.dumps({'event': 'supplement_written', 'record': record, 'sha256': S.sha_bytes(raw)}, sort_keys=True,
                     ensure_ascii=False), flush=True)
    return result


def run(argv):
    import serial_driver as S
    cfg = load_config(argv[2], argv[3])
    check_code(cfg)
    C, D, _, LedgerClient = S.imports(cfg)
    control = Path(cfg['control_dir'])
    if not control.is_dir():
        raise SystemExit('control dir missing')
    for b in cfg['supplement']['batches']:
        if b['reservation_bytes'] != D.batch_reservation(b['targets']):
            raise SystemExit('configured R of %s differs from d_parent.batch_reservation' % b['batch_id'])
    client = S.StatusOnly(LedgerClient(cfg['endpoint']))
    S.log(event='supplement_start', config_sha256=argv[3], tool_version=TOOL_VERSION, pid=os.getpid())
    results = {}
    for b in cfg['supplement']['batches']:
        results[b['batch_id']] = supplement_batch(cfg, b, client, D, C, control, argv[3])
        if results[b['batch_id']] == PRODUCT_REFERENCED:
            S.log(event='supplement_stop', batch_id=b['batch_id'], results=results)
            return EXIT_PRODUCT_REFERENCED
        if results[b['batch_id']] == 'BLOCKED':
            S.log(event='supplement_stop', batch_id=b['batch_id'], results=results)
            return 1
    S.log(event='supplement_end', results=results)
    return 0


def main(argv):
    sys.path.insert(0, str(Path(__file__).resolve().parent))  # serial_driver / v4_rules beside this file
    if len(argv) == 4 and argv[1] == 'run':
        return run(argv)
    raise SystemExit(__doc__)


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
