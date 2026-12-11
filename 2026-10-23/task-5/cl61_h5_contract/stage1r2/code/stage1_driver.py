#!/usr/bin/env python3
"""CL65 stage-1 r2 driver: the detached D parent for the train-s02-batch-0006 rerun (one run, no retry).
v2 over the CL62 driver: the VERIFY plan also carries the retained run-1 product binding (verify_full_h5 v2
compares every record with it), and the receipt adds each run's duration and worker ru_maxrss.

All lifecycle steps are the unchanged stage-0 d_parent.py (run_batch, build_plan, launch_shell, exit_proof,
shell_command, unit_name).  This file only adds what the stage-1 prompt requires:
  * in-flight for the budget gates = production ledger in-flight + isolation commitments 42,422,243,329 B;
  * future obligations = bound FUTURE_OBLIGATIONS.json (batches 7-20 by §3 + dev estimate);
  * the 24 recording commit tokens and the index token of batch 6 must be COMMITTED (ledger status, read-only);
  * the control dir already exists (it holds this process's logs), plans/receipts go there;
  * WRITE and VERIFY each <= 6 h, both together <= 10 h;
  * each shell's supervisor receipt must carry the SHA of the plan this driver wrote (checked before commit).
argv: <stage1_config.json> <sha256>"""
import hashlib
import json
import os
import sys
import time
from pathlib import Path

EXTERNAL_INFLIGHT = 42_422_243_329   # v0.60 raw total of isolation-ledger ACTIVE+HELD reservations (not deduplicated)
TOTAL_SECONDS = 10 * 3600
COMMIT_MARGIN_SECONDS = 900


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def log(**kw):
    print(json.dumps({'t_ns': time.time_ns(), **kw}, sort_keys=True, default=str), flush=True)


def main(argv):
    t0 = time.monotonic()
    raw = Path(argv[1]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != argv[2]:
        raise SystemExit('config SHA mismatch')
    cfg = json.loads(raw)
    for name, digest in cfg['code_sha256'].items():
        if sha_file(Path(cfg['code_dir']) / name) != digest:
            raise SystemExit('code SHA mismatch: ' + name)
    if sha_file(Path(cfg['c_dir']) / 'cross_stage_ledger.py') != cfg['cross_stage_ledger_sha256']:
        raise SystemExit('cross_stage_ledger SHA mismatch')
    sys.path[:0] = [cfg['code_dir'], cfg['c_dir']]
    import cross_stage_ledger as C
    import d_parent as D
    import shared_budget
    from ledger_client import LedgerClient
    control = Path(cfg['control_dir'])
    receipt_path = control / 'D_PARENT_RECEIPT.json'
    if not control.is_dir() or receipt_path.exists():
        raise SystemExit('control dir missing or receipt already present')
    client = LedgerClient(cfg['endpoint'])
    extra = {'driver_pid': os.getpid(), 'driver_ppid_at_start': os.getppid(), 'driver_sid': os.getsid(0),
             'config_sha256': argv[2], 'external_inflight_bytes': EXTERNAL_INFLIGHT}
    log(event='driver_start', **extra)

    # recording / index commit tokens (read-only status)
    rec_raw = Path(cfg['recovered_index']['path']).read_bytes()
    if hashlib.sha256(rec_raw).hexdigest() != cfg['recovered_index']['sha256']:
        raise SystemExit('recovered_index SHA mismatch')
    rec = json.loads(rec_raw)
    tokens = [r['token'] for r in rec['recordings']] + [r['token'] for r in rec['index_reservations']]
    status0 = client.status()
    states = {r['token']: r['state'] for r in status0['reservations']}
    extra['commit_tokens'] = {'recordings': len(rec['recordings']), 'index': len(rec['index_reservations']),
                              'states': {t: states.get(t) for t in tokens}}
    extra['old_held'] = [r for r in status0['reservations'] if r['token'].startswith('973eb53b')]
    extra['naming_trace'] = "group names and dataset_name use W:414 batch_id + '_sample' (unchanged W)"

    def ledger_status():
        s = dict(client.status())
        extra.setdefault('status_calls', []).append({'production_inflight': s['inflight_unwritten_bytes'],
                                                     'external_inflight': EXTERNAL_INFLIGHT})
        s['inflight_unwritten_bytes'] = s['inflight_unwritten_bytes'] + EXTERNAL_INFLIGHT
        return s

    def free_bytes():
        v = os.statvfs(cfg['project_root'])
        return v.f_bavail * v.f_frsize

    reservation = D.batch_reservation(cfg['targets'])
    plan_sha, runs = {}, {}

    def launcher(role):
        wall = cfg['wall_seconds']
        if role == 'VERIFY':
            left = TOTAL_SECONDS - (time.monotonic() - t0) - COMMIT_MARGIN_SECONDS
            wall = int(min(wall, left))
            if wall < 600:
                raise D.Stop('10-hour total exhausted before VERIFY')
        role_cfg = dict(cfg, wall_seconds=wall)
        plan, worker = D.build_plan(role_cfg, role, reservation)
        if role == 'VERIFY':
            plan['verify']['retained'] = cfg['retained']
        plan_path = control / ('plan_%s.json' % role.lower())
        plan['shell']['worker_argv'] = worker + [str(plan_path)]
        data = json.dumps(plan, sort_keys=True, indent=1).encode('utf-8')
        with open(plan_path, 'xb') as handle:
            handle.write(data)
        plan_sha[role] = hashlib.sha256(data).hexdigest()
        unit = D.unit_name(cfg['batch_id'])
        log(event='shell_start', role=role, unit=unit, plan_sha256=plan_sha[role], wall_seconds=wall)
        run = D.launch_shell(unit, D.shell_command(unit, cfg['memory_max_bytes'], cfg['python'],
                                                   str(Path(cfg['code_dir']) / 'supervisor.py'), str(plan_path)),
                             wall + 600, str(control / ('shell_%s.stderr' % role.lower())),
                             on_line=lambda row: log(event='supervisor_line', role=role, row=row))
        run['role'], run['plan_sha256'], run['wall_seconds'] = role, plan_sha[role], wall
        runs[role] = run
        log(event='shell_end', role=role, returncode=run['returncode'], killed_by_parent=run['killed_by_parent'])
        return run

    def proof(run):
        p = D.exit_proof(run['unit'], run['outer'], cfg['output_root'], C._processes_referencing)
        name = 'supervisor_receipt.json' if run['role'] == 'WRITE' else 'supervisor_receipt_verify.json'
        try:
            rx = json.loads((Path(cfg['output_root']) / name).read_text(encoding='utf-8'))
            p['receipt_plan_sha256_matches'] = rx.get('plan_sha256') == run['plan_sha256']
            p['swap_peak_zero'] = str((rx.get('cgroup_final') or {}).get('memory.swap.peak')) == '0'
        except (OSError, ValueError):
            p['receipt_plan_sha256_matches'] = p['swap_peak_zero'] = False
        p['ok'] = p['ok'] and p['receipt_plan_sha256_matches'] and p['swap_peak_zero']
        log(event='exit_proof', role=run['role'], ok=p['ok'])
        return p

    rb_cfg = dict(cfg, future_by_stage={'autobot_h5': cfg['future_autobot_h5_bytes']})
    bad_tokens = [t for t in tokens if states.get(t) != 'COMMITTED']
    if bad_tokens:
        receipt = {'status': 'STOPPED_BEFORE_RESERVE', 'failure': 'commit tokens not COMMITTED: %s' % bad_tokens}
    else:
        try:
            receipt = D.run_batch(rb_cfg, client, ledger_status, free_bytes, launcher, proof, C._tree_state)
        except Exception as exc:  # run_batch handles everything after reserve; anything escaping is before/at reserve
            receipt = {'status': 'STOPPED_BEFORE_RESERVE', 'failure': '%s: %s' % (type(exc).__name__, exc),
                       'budget_rejected': isinstance(exc, shared_budget.BudgetRejected)}
    receipt['stage1'] = extra
    receipt['plan_sha256'] = plan_sha
    receipt['runs'] = runs
    receipt['elapsed_seconds'] = round(time.monotonic() - t0, 1)
    metrics = {}
    for role, name in (('WRITE', 'supervisor_receipt.json'), ('VERIFY', 'supervisor_receipt_verify.json')):
        try:
            rx = json.loads((Path(cfg['output_root']) / name).read_text(encoding='utf-8'))
        except (OSError, ValueError):
            continue
        run = runs.get(role) or {}
        metrics[role] = {'shell_seconds': (run['ended_unix_ns'] - run['started_unix_ns']) / 1e9 if run else None,
                         'worker_seconds': ((rx['worker_end_unix_ns'] - rx['worker_start_unix_ns']) / 1e9
                                            if rx.get('worker_end_unix_ns') else None),
                         'worker_rusage': rx.get('worker_rusage'), 'other_reaped': rx.get('other_reaped'),
                         'memory_peak': (rx.get('cgroup_final') or {}).get('memory.peak'),
                         'receipt_schema': rx.get('schema')}
    receipt['run_metrics'] = metrics
    with open(receipt_path, 'xb') as handle:
        handle.write(json.dumps(receipt, sort_keys=True, indent=1, default=str).encode('utf-8'))
    log(event='driver_end', status=receipt.get('status'), failure=receipt.get('failure'))
    return 0 if receipt.get('status') == 'COMMITTED' else 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
