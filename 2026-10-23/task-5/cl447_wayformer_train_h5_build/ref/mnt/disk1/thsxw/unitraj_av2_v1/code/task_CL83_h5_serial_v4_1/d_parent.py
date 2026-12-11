#!/usr/bin/env python3
"""CL61 D parent: runs outside the namespace and owns the ledger lifecycle of one batch.

budget four gates (shared_budget.evaluate, unchanged) -> reserve once -> authorize_write(actual=0,
next=reserved) once -> mkdir product -> shell run WRITE -> exit proof -> shell run VERIFY -> exit proof
-> product checks -> two stable snapshots -> commit(measured) -> post-commit snapshot equal.
Any failed step: hold(measured) -> close_held(worker identity = the shell's outer PID) -> stop.
No retry, no resume, nothing is deleted."""
import hashlib
import json
import os
import secrets
import selectors
import subprocess
import sys
import time
from pathlib import Path

UNIT_PER_TARGET = 684_254
SIDECAR_MARGIN = 512 * 1024 * 1024
MAX_FILES = 16


def batch_reservation(targets):
    """§3: ceil4K(targets x 684,254 x 1.25) + 512 MiB, integer arithmetic only."""
    if type(targets) is not int or targets <= 0:
        raise ValueError('targets must be a positive int')
    logical = (targets * UNIT_PER_TARGET * 5 + 3) // 4
    return ((logical + 4095) // 4096) * 4096 + SIDECAR_MARGIN


def sha256_manifest(root):
    """Same definition as native_h5_ledger_adapter.sha256_manifest (relative path + bytes, sorted)."""
    h = hashlib.sha256()
    for path in sorted(p for p in Path(root).rglob('*') if p.is_file()):
        h.update(path.relative_to(root).as_posix().encode('utf-8') + b'\0')
        with path.open('rb') as handle:
            for block in iter(lambda: handle.read(1 << 20), b''):
                h.update(block)
    return h.hexdigest()


def proc_start_ticks(pid):
    try:
        raw = Path('/proc/%d/stat' % pid).read_text()
        return int(raw[raw.rfind(')') + 2:].split()[19])
    except (OSError, ValueError, IndexError):
        return None


def unit_name(batch_id):
    return 'h5-%s-%s' % (batch_id, secrets.token_hex(4))


def shell_command(unit, memory_max, python, supervisor, plan_path):
    """The §2 command line, verbatim structure."""
    return ['systemd-run', '--user', '--scope', '--unit=' + unit, '-p', 'MemoryMax=%d' % memory_max,
            '-p', 'MemorySwapMax=0', '-p', 'TasksMax=64', '-p', 'CPUQuota=100%', '--',
            'unshare', '--user', '--map-root-user', '--mount', '--pid', '--fork', '--mount-proc', '--',
            python, '-B', '-I', supervisor, plan_path]


def scope_processes(unit):
    """Processes whose cgroup still names the scope (read-only /proc scan)."""
    found = []
    for entry in Path('/proc').iterdir():
        if entry.name.isdigit():
            try:
                if ('/' + unit + '.scope') in (entry / 'cgroup').read_text():
                    found.append(int(entry.name))
            except OSError:
                pass
    return found


def outer_children(pid):
    try:
        return [int(x) for x in Path('/proc/%d/task/%d/children' % (pid, pid)).read_text().split()]
    except OSError:
        found = []
        for entry in Path('/proc').iterdir():
            if entry.name.isdigit():
                try:
                    raw = (entry / 'stat').read_text()
                    if int(raw[raw.rfind(')') + 2:].split()[1]) == pid:
                        found.append(int(entry.name))
                except (OSError, ValueError, IndexError):
                    pass
        return found


def launch_shell(unit, command, wall_seconds, stderr_path, on_line=None, kill_after=None):
    """Run one shell; read heartbeats; SIGKILL the whole scope if the outer wall limit passes.
    kill_after (validation only): SIGKILL the supervisor's outer PID after that many seconds."""
    started, t0 = time.time_ns(), time.monotonic()
    with open(stderr_path, 'xb') as err:
        proc = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=err)
    outer = {'pid': proc.pid, 'start_ticks': proc_start_ticks(proc.pid)}
    lines, killed_by_parent = [], None
    sel = selectors.DefaultSelector()
    sel.register(proc.stdout, selectors.EVENT_READ)
    while True:
        now = time.monotonic()
        if kill_after is not None and now - t0 > kill_after and not killed_by_parent:
            children = outer_children(proc.pid)
            for child in children:
                os.kill(child, 9)
            killed_by_parent = 'validation_kill_supervisor:%s' % children
        if now - t0 > wall_seconds and not killed_by_parent:
            subprocess.run(['systemctl', '--user', 'kill', '--signal=SIGKILL', unit + '.scope'],
                           capture_output=True, timeout=30)
            killed_by_parent = 'outer_wall_timeout'
        if sel.select(timeout=1.0):
            line = proc.stdout.readline()
            if not line:
                break
            try:
                row = json.loads(line)
            except ValueError:
                row = {'raw': line.decode('utf-8', 'replace')[:2000]}
            lines.append(row)
            if on_line:
                on_line(row)
        elif proc.poll() is not None:
            break
    returncode = proc.wait()
    stderr = Path(stderr_path).read_bytes().decode('utf-8', 'replace')
    return {'unit': unit, 'command': command, 'returncode': returncode, 'outer': outer, 'lines': lines,
            'stderr': stderr[-20000:], 'started_unix_ns': started, 'ended_unix_ns': time.time_ns(),
            'killed_by_parent': killed_by_parent}


def exit_proof(unit, outer, output_root, refs, settle_seconds=15.0):
    """Namespace really gone: scope inactive/unknown, no process in its cgroup, outer PID gone, nobody
    references the product.  Polls up to settle_seconds for systemd to retire the scope; never signals."""
    deadline = time.monotonic() + settle_seconds
    attempts = 0
    while True:
        attempts += 1
        show = subprocess.run(['systemctl', '--user', 'show', unit + '.scope', '-p', 'ActiveState', '-p', 'LoadState'],
                              capture_output=True, text=True, timeout=30)
        members = scope_processes(unit)
        outer_alive = proc_start_ticks(outer['pid']) == outer['start_ticks']
        references = refs(Path(output_root), {os.getpid()}) if output_root else []
        ok = ('ActiveState=active' not in show.stdout and not members and not outer_alive and not references)
        if ok or time.monotonic() > deadline:
            return {'ok': ok, 'attempts': attempts, 'systemctl_show': show.stdout.strip(), 'scope_members': members,
                    'outer_pid_alive': outer_alive, 'product_references': references}
        time.sleep(0.5)


class Stop(RuntimeError):
    pass


def run_batch(cfg, client, ledger_status, free_bytes, launcher, proof, tree_state, sleep=time.sleep, log=print):
    """cfg: batch/output/plan paths, targets, future obligations. Returns the receipt; never retries."""
    receipt = {'schema': 'cl61-d-parent-receipt-v1', 'batch_id': cfg['batch_id'], 'steps': []}
    step = lambda name, **kw: receipt['steps'].append({'step': name, 't_ns': time.time_ns(), **kw})
    output = Path(cfg['output_root'])
    reservation = batch_reservation(cfg['targets'])
    receipt['reservation_bytes'] = reservation
    if output.exists() or output.is_symlink():
        raise Stop('product dir already exists; no overwrite/resume')
    if not output.parent.is_dir():
        raise Stop('product parent dir missing')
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
    last_outer = None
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
        for role in ('WRITE', 'VERIFY'):
            run = launcher(role)
            last_outer = run['outer']
            step('shell_' + role, returncode=run['returncode'], killed_by_parent=run['killed_by_parent'],
                 last_line=run['lines'][-1] if run['lines'] else None, stderr_tail=run['stderr'][-2000:])
            p = proof(run)
            step('exit_proof_' + role, result=p)
            if not p['ok']:
                raise Stop('exit proof failed after ' + role)
            if run['returncode'] != 0:
                raise Stop(role + ' shell returned %d' % run['returncode'])
        checks = product_checks(output, reservation, cfg)
        step('product_checks', result=checks)
        if not checks['ok']:
            raise Stop('product checks failed')
        first = tree_state(output)
        sleep(2.0)
        second = tree_state(output)
        step('two_snapshots', first=first, second=second)
        if first != second:
            raise Stop('product tree changed between snapshots')
        manifest = sha256_manifest(output)
        if second['actual_allocated_bytes'] > reservation:
            raise Stop('allocated bytes exceed reservation')
        commit = client.commit(token=token, actual_allocated_bytes=second['actual_allocated_bytes'],
                               artifact_path=str(output), sha256=manifest)
        after = tree_state(output)
        same = after == second and sha256_manifest(output) == manifest
        step('commit', result=commit, manifest_sha256=manifest, post_commit_tree_equal=same)
        receipt['status'] = 'COMMITTED' if same else 'COMMITTED_TREE_CHANGED_AFTER_COMMIT'
        return receipt
    except BaseException as exc:
        receipt['failure'] = '%s: %s' % (type(exc).__name__, exc)
        try:
            actual = tree_state(output)['actual_allocated_bytes'] if output.exists() else 0
            step('hold', result=client.hold(token=token, actual_written_bytes=actual, reason=receipt['failure'][:1000]))
            kwargs = {'token': token, 'expected_task_id': cfg['task_id'], 'expected_output_root': str(output)}
            if last_outer and last_outer.get('start_ticks') is not None:
                kwargs.update(worker_pid=last_outer['pid'], worker_start_ticks=last_outer['start_ticks'])
            if output.exists():
                step('close_held', result=client.close_held(**kwargs))
                receipt['status'] = 'FAILED_HELD_CLOSED'
            else:
                receipt['status'] = 'FAILED_HELD_ROOT_MISSING'
        except BaseException as inner:
            receipt['status'] = 'FAILED_HOLD_OR_CLOSE_UNCONFIRMED'
            receipt['hold_error'] = '%s: %s' % (type(inner).__name__, inner)
        return receipt


def product_checks(output, reservation, cfg):
    files = [p for p in output.rglob('*') if p.is_file()]
    others = [p for p in output.rglob('*') if not p.is_file() and not p.is_dir()]
    sizes = {p.relative_to(output).as_posix(): p.stat().st_size for p in files}
    def load(name):
        try:
            return json.loads((output / name).read_text(encoding='utf-8'))
        except (OSError, ValueError):
            return None
    write_rx, verify_rx = load('supervisor_receipt.json'), load('supervisor_receipt_verify.json')
    gate, verification = load('gate_report.json'), load('verification.json')
    def no_oom_no_swap(rx):
        if not rx:
            return False
        events = dict(line.split() for line in str(rx.get('cgroup_final', {}).get('memory.events', '')).splitlines() if line)
        return (events.get('oom', '1') == '0' and events.get('oom_kill', '1') == '0'
                and rx['sampled']['memory.swap.current_max'] == 0
                and str(rx.get('cgroup_final', {}).get('memory.swap.current')) == '0')
    result = {
        'file_count': len(files), 'file_count_ok': len(files) <= MAX_FILES, 'non_regular_entries': len(others),
        'max_file_size_ok': all(v <= reservation for v in sizes.values()), 'sizes': sizes,
        'write_receipt_status': write_rx and write_rx.get('status'),
        'verify_receipt_status': verify_rx and verify_rx.get('status'),
        'write_no_oom_no_swap': no_oom_no_swap(write_rx), 'verify_no_oom_no_swap': no_oom_no_swap(verify_rx),
        'gate_status': gate and gate.get('status'), 'verification_status': verification and verification.get('status'),
    }
    result['ok'] = (result['file_count_ok'] and not others and result['max_file_size_ok']
                    and result['write_receipt_status'] == result['verify_receipt_status'] == 'WORKER_EXIT_0'
                    and result['write_no_oom_no_swap'] and result['verify_no_oom_no_swap']
                    and result['gate_status'] == 'PASS' and result['verification_status'] == 'PASS')
    return result


def build_plan(cfg, role, reservation):
    """One batch-plan.json per shell run. WRITE: product writable; VERIFY: same, writes verification.json only."""
    shell = {'tmpfs_bytes': cfg['tmpfs_bytes'], 'shm_bytes': 64 * 1024 * 1024, 'rlimit_fsize_bytes': reservation,
             'rlimit_as_bytes': cfg['rlimit_as_bytes'], 'wall_seconds': cfg['wall_seconds'], 'heartbeat_seconds': 10,
             'max_files': MAX_FILES, 'hash_limit_bytes': 256 * 1024 * 1024,
             'writable_dirs': [cfg['output_root']], 'product_dir': cfg['output_root'],
             'receipt_name': 'supervisor_receipt.json' if role == 'WRITE' else 'supervisor_receipt_verify.json'}
    entry = 'run_full_autobot_h5.py' if role == 'WRITE' else 'verify_full_h5.py'
    plan = {'schema': 'cl61-batch-plan-v1', 'batch_id': cfg['batch_id'], 'role': role, 'shell': shell}
    common = {'batch_id': cfg['batch_id'], 'output_root': cfg['output_root'], 'e_dir': cfg['e_dir'],
              'unitraj_root': cfg['unitraj_root']}
    if role == 'WRITE':
        plan['writer'] = {**common, 'python': cfg['python'], 'e_sha256': cfg['e_sha256'],
                          'unitraj_source_sha256': cfg['unitraj_source_sha256'],
                          'provenance_base_dataset': cfg['provenance_base_dataset'], 'read_config': cfg['read_config'],
                          'a_targets': cfg['a_targets'], 'scene_manifest': cfg['scene_manifest'],
                          'conversion_binding': cfg.get('conversion_binding'), 'start_tokens': cfg.get('start_tokens'),
                          'dataset_mapping': cfg['dataset_mapping'], 'scenario_root': cfg['scenario_root'],
                          'expected_scene_count': cfg['expected_scene_count'], 'reservation_bytes': reservation,
                          'checker_mode': 'READ_ONLY_PRODUCTION', 'checker_timeout_seconds': cfg['checker_timeout_seconds']}
    else:
        plan['verify'] = {**common, 'writer_sha256': cfg['e_sha256']['run_dynamic_autobot_sample.py'],
                          'sample': cfg.get('sample')}
    return plan, [cfg['python'], '-B', '-I', str(Path(cfg['code_dir']) / entry)]


def main(argv):
    """Stage-1 entry (not run in stage 0): python -B d_parent.py <stage1-config.json> <config-sha256>."""
    raw = Path(argv[1]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != argv[2]:
        raise SystemExit('config SHA mismatch')
    cfg = json.loads(raw)
    sys.path[:0] = [cfg['code_dir'], cfg['c_dir']]
    import cross_stage_ledger as C
    from ledger_client import LedgerClient
    client = LedgerClient(cfg['endpoint'])
    reservation = batch_reservation(cfg['targets'])
    runtime = Path(cfg['runtime_dir'])
    runtime.mkdir(parents=False, exist_ok=False)
    runs, plan_sha = {}, {}

    def launcher(role):
        plan, worker = build_plan(cfg, role, reservation)
        plan_path = runtime / ('plan_%s.json' % role.lower())
        plan['shell']['worker_argv'] = worker + [str(plan_path)]
        plan_bytes = json.dumps(plan, sort_keys=True, indent=1).encode('utf-8')
        with open(plan_path, 'xb') as handle:
            handle.write(plan_bytes)
        plan_sha[role] = hashlib.sha256(plan_bytes).hexdigest()
        unit = unit_name(cfg['batch_id'])
        run = launch_shell(unit, shell_command(unit, cfg['memory_max_bytes'], cfg['python'],
                                               str(Path(cfg['code_dir']) / 'supervisor.py'), str(plan_path)),
                           cfg['wall_seconds'] + 600, str(runtime / ('shell_%s.stderr' % role.lower())))
        runs[role] = run
        return run

    def proof(run):
        return exit_proof(run['unit'], run['outer'], cfg['output_root'], C._processes_referencing)

    receipt = run_batch(cfg, client, client.status, lambda: os.statvfs(cfg['project_root']).f_bavail
                        * os.statvfs(cfg['project_root']).f_frsize, launcher, proof, C._tree_state)
    receipt['runs'] = runs
    with open(runtime / 'D_PARENT_RECEIPT.json', 'xb') as handle:
        handle.write(json.dumps(receipt, sort_keys=True, indent=1, default=str).encode('utf-8'))
    print(json.dumps({'status': receipt.get('status'), 'failure': receipt.get('failure')}), flush=True)
    return 0 if receipt.get('status') == 'COMMITTED' else 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
