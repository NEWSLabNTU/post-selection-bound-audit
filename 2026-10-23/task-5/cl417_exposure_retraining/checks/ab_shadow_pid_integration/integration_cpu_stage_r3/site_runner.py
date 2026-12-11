"""Run one bounded CPU-only preparation and prove disposition in the same SSH."""

import hashlib
import json
import os
from pathlib import Path
import resource
import runpy
import socket
import stat
import subprocess
import sys
import threading
import time


ROOT = Path('/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-cpu-r3')
PYTHON = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
UID = 1000090
RUNTIME_FILE_CAP = 65536
GPU_FLAGS = {'CUDA_VISIBLE_DEVICES': '', 'NVIDIA_VISIBLE_DEVICES': 'void'}
RUNTIME_FILES = (
    'records/witness_origin.json', 'records/controller.stdout', 'records/controller_ready.json',
    'records/controller_terminal.json', 'records/witness.stdout', 'records/probe_result.json',
    'records/atomic_probe.json', 'records/transport_lost.json', 'control/launch_hold.json',
)


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def raw(relative):
    path = ROOT / relative
    mode = path.lstat()
    need(path.resolve(strict=True) == path and mode.st_uid == UID and stat.S_ISREG(mode.st_mode)
         and mode.st_nlink == 1 and mode.st_size <= RUNTIME_FILE_CAP, 'unbound receipt: ' + relative)
    return path.read_bytes()


def read(relative):
    return json.loads(raw(relative))


def emit(event, value):
    print(json.dumps({'event': event, 'value': value}, sort_keys=True), flush=True)


def supervisor(mode, prep_sha):
    need(mode in {'witness', 'request-stop'}, 'CPU-only supervisor mode')
    return [PYTHON, '-I', '-B', '-S', str(ROOT / 'control/supervise_private_scope.py'), mode, str(ROOT),
            '--preparation-sha256', prep_sha]


def own_scripts(table, self_sha):
    need(hashlib.sha256(raw('control/site_runner.py')).hexdigest() == self_sha, 'site runner digest differs')
    for entry in table['roles']:
        data = raw(entry['role'])
        need((len(data), hashlib.sha256(data).hexdigest()) == (entry['bytes'], entry['sha256']),
             'staged role differs: ' + entry['role'])
        emit('ROLE_SHA', [entry['role'], entry['bytes'], entry['sha256']])


def go_until(relative, deadline, witness):
    while time.monotonic() < deadline:
        if os.path.lexists(ROOT / relative):
            return read(relative)
        if witness.poll() is not None:
            break
        time.sleep(0.08)
    raise ValueError('missing receipt: ' + relative)


def socket_empty(path):
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as conn:
        conn.settimeout(3)
        conn.connect(str(path))
        conn.sendall(b'{"op":"hello"}')
        conn.shutdown(socket.SHUT_WR)
        try:
            return conn.recv(1) == b''
        except ConnectionResetError:
            return True


def socket_closed(path):
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as conn:
        conn.settimeout(2)
        try:
            conn.connect(str(path))
        except ConnectionRefusedError:
            return True
    return False


def boot_bind(ready, origin, broker, view, host_namespaces):
    pid1 = ready['pid1_birth']
    need(ready['attempt_id'] == ROOT.name and ready['pid1_inner'] == 1 and ready['host_pid_view'] == view['pid_view']
         and ready['boot_id'] == view['boot_id'] == pid1['boot_id'] and pid1['nspid'] == [pid1['pid'], 1]
         and ready['host_projection'] == 'LIMITED_PEERCRED_RPC' and ready['pid1_birth']['uid'] == UID,
         'unbound private scope ready receipt')
    for key in ('pid', 'mnt', 'net'):
        need(ready['live_namespaces'][key] != host_namespaces[key] and ready['live_namespaces'][key]
             == os.readlink('/proc/%d/ns/%s' % (pid1['pid'], key)), 'distinct live private namespace missing: ' + key)
    scope = broker['snapshot'](pid1['pid'], view['boot_id'], UID, owned=True)
    need(scope is not None and scope['ticks'] == pid1['ticks'] and scope['cgroup'] == ready['cgroup_record'],
         'private scope birth or cgroup differs')
    wrapper = broker['snapshot'](scope['parent'], view['boot_id'], UID)
    controller = broker['snapshot'](ready['host_witness_pid'], view['boot_id'], UID)
    need(wrapper is not None and controller is not None and wrapper['parent'] == controller['pid']
         and controller['ticks'] == ready['host_witness_ticks'] and wrapper['uids'][1] == UID
         and controller['uids'][1] == UID and origin['birth'][2] == view['boot_id'], 'host supervision chain differs')
    return {'private_pid1': pid1, 'namespace_wrapper': wrapper, 'controller': controller,
            'witness': {'pid': origin['birth'][0], 'ticks': origin['birth'][1], 'boot_id': origin['birth'][2]}}


def probe(ready, bindings):
    path = ROOT / 'control/identity.sock'
    need(socket_empty(path), 'host peer was unexpectedly admitted')
    pid = bindings['private_pid1']['pid']
    env = {'PATH': '/usr/bin:/bin', 'LC_ALL': 'C', 'HOME': str(ROOT), **GPU_FLAGS,
           'CL417_HOST_PID_VIEW': ready['host_pid_view'], 'CL417_HOST_WITNESS_PID': str(ready['host_witness_pid']),
           'CL417_HOST_WITNESS_TICKS': str(ready['host_witness_ticks'])}
    argv = ['/usr/bin/nsenter', '--target', str(pid), '--user', '--mount', '--net', '--pid', '--preserve-credentials',
            PYTHON, '-I', '-B', '-S', str(ROOT / 'control/cpu_client.py'), str(ROOT)]
    done = subprocess.run(argv, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=15, check=False)
    emit('NAMESPACE_CPU_CLIENT', {'argv': argv, 'rc': done.returncode, 'stdout': done.stdout, 'stderr': done.stderr})
    need(done.returncode == 0, 'CPU client could not prove the live namespace or RPC')
    data = json.loads(done.stdout)
    need(data['status'] == 'PASS' and data['pre_hold_gate'] == 'ENTERED', 'private entry gate did not enter')
    need(data['uid'] == UID and data['namespaces'] == ready['live_namespaces'], 'client landed on a different scope')
    lock = (ROOT / 'control/launch_gate.lock').stat()
    need(data['lock_device_inode'] == [lock.st_dev, lock.st_ino], 'private and host launch locks are different files')
    bindings['cpu_client'] = data['identity']
    emit('GPU_ROWS_DISABLED_AND_HOST_PEER_REFUSED', {'host_peer': 'REFUSED', 'private_rows': data['gpu_rows_during_cpu_prepare']})


def atomic_ops(sup):
    target = 'records/atomic_probe.json'
    wanted = sup['publish'](ROOT, target, {'fixture': 'cpu-only', 'first': True})
    try:
        sup['publish'](ROOT, target, {'fixture': 'cpu-only', 'first': False})
    except FileExistsError:
        refused = True
    else:
        refused = False
    need(refused and hashlib.sha256(raw(target)).hexdigest() == wanted, 'atomic no-overwrite or one-link rule failed')
    emit('ATOMIC_PUBLISH', {'existing_refused': refused, 'one_link_sha256': wanted})


def stop_and_wait(prep_sha, started, prep_seconds, witness, thread, client):
    errors = []
    if os.path.lexists(ROOT / 'control/launch_gate.lock'):
        stop = subprocess.run(supervisor('request-stop', prep_sha), stdin=subprocess.DEVNULL, capture_output=True,
                              text=True, timeout=6, check=False)
        emit('REQUEST_STOP', {'rc': stop.returncode, 'stdout': stop.stdout, 'stderr': stop.stderr})
        if stop.returncode != 0:
            errors.append('request-stop did not return zero')
        try:
            with client['launch_gate'](ROOT):
                errors.append('test body entered the held launch lock')
        except ValueError as exc:
            if 'hold latched' not in str(exc):
                errors.append('wrong launch gate refusal: ' + str(exc))
            emit('POST_HOLD_GATE', 'REFUSED: ' + str(exc))
    else:
        errors.append('the exact launch lock was never created')
    try:
        rc = witness.wait(timeout=max(1.0, started + prep_seconds + 25 - time.monotonic()))
        thread.join(timeout=3)
        emit('WITNESS_EXIT', {'rc': rc, 'drain_complete': not thread.is_alive()})
        if rc != 0 or thread.is_alive():
            errors.append('witness exit or original output is incomplete')
    except subprocess.TimeoutExpired:
        errors.append('witness disposition not yet confirmed')
    return errors


def audit_exit(exit_tool, view, scope, host):
    out = {}
    for name, row in scope.items():
        record = {'pid': row['pid'], 'ticks': row['ticks'], 'boot_id': row.get('boot_id', row.get('boot'))}
        out[name] = exit_tool['inspect_exit'](record, view)
    emit('INDEPENDENT_HOST_VIEW_EXIT', out)
    mode = socket_closed(ROOT / 'control/identity.sock')
    emit('BROKER_DISPOSITION', 'CONNECTION_REFUSED' if mode else 'UNKNOWN')
    need(mode and all(row['state'] == 'gone' for row in out.values()), 'one or more exact original births are not confirmed gone')
    need(host['scope_wrapper_rc'] == 0 and host['attempt_handoff'] is False
         and host['observer_rc'] is None, 'controller terminal does not close CPU-only preparation')


def main():
    started = time.monotonic()
    prep_sha, table_sha, self_sha = sys.argv[1:4]
    need(Path(__file__).resolve() == ROOT / 'control/site_runner.py' and os.geteuid() == UID, 'unbound CPU runner')
    resource.setrlimit(resource.RLIMIT_FSIZE, (RUNTIME_FILE_CAP, RUNTIME_FILE_CAP))
    table_raw = raw('control/cpu_stage_roles.json')
    need(hashlib.sha256(table_raw).hexdigest() == table_sha, 'CPU role table differs')
    table = json.loads(table_raw)
    own_scripts(table, self_sha)
    prep = read('control/prepare_scope.json')
    need(hashlib.sha256(raw('control/prepare_scope.json')).hexdigest() == prep_sha, 'CPU preparation differs')
    sup = runpy.run_path(str(ROOT / 'control/supervise_private_scope.py'))
    exit_tool = runpy.run_path(str(ROOT / 'control/exit_identity_r2.py'))
    broker = runpy.run_path(str(ROOT / 'control/identity_broker.py'))
    client = runpy.run_path(str(ROOT / 'control/shadow_proc.py'))
    view = exit_tool['host_view']()
    need(view['unfiltered_proc'] is True, 'host view is filtered')
    names = {name: os.readlink('/proc/self/ns/' + name) for name in ('pid', 'mnt', 'net')}
    fs = os.statvfs(ROOT)
    mount = subprocess.run(['/usr/bin/findmnt', '-n', '-o', 'TARGET,FSTYPE,OPTIONS', '-T', str(ROOT)],
                           stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=4, check=False)
    need(mount.returncode == 0 and bool(mount.stdout.strip()), 'could not identify actual CPU root mount')
    emit('ACTUAL_CPU_ROOT', {'root': str(ROOT), 'mount': mount.stdout.strip(), 'device': ROOT.stat().st_dev,
                            'available_bytes': fs.f_bavail * fs.f_frsize, 'host_namespaces': names,
                            'boot_id': view['boot_id'], 'uid': os.getuid()})
    bindings, errors = {}, []
    origin = None
    witness = subprocess.Popen(supervisor('witness', prep_sha), stdin=subprocess.DEVNULL,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)

    def drain():
        with (ROOT / 'records/witness.stdout').open('xb') as stream:
            for chunk in iter(lambda: witness.stdout.read(4096), b''):
                stream.write(chunk)

    thread = threading.Thread(target=drain, daemon=True)
    thread.start()
    try:
        ready = go_until('records/controller_ready.json', started + 25, witness)
        origin = read('records/witness_origin.json')
        emit('CONTROLLER_READY', ready)
        bindings.update(boot_bind(ready, origin, broker, view, names))
        atomic_ops(sup)
        probe(ready, bindings)
    except (OSError, ValueError, KeyError, IndexError, TypeError, subprocess.SubprocessError) as exc:
        errors.append(repr(exc))
        emit('FIRST_FAILURE', errors[0])
    finally:
        try:
            errors.extend(stop_and_wait(prep_sha, started, prep['prepare_seconds'], witness, thread, client))
        except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
            errors.append('bounded cleanup: ' + repr(exc))
            try:
                witness.wait(timeout=max(1.0, started + prep['prepare_seconds'] + 25 - time.monotonic()))
                thread.join(timeout=3)
            except subprocess.TimeoutExpired:
                errors.append('witness disposition still unknown after its natural preparation deadline')
    terminal = None
    try:
        terminal = read('records/controller_terminal.json')
        emit('CONTROLLER_TERMINAL', terminal)
        need(bindings, 'no PID scope accepted for exit readback')
        audit_exit(exit_tool, view, bindings, terminal)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append('exit disposition: ' + repr(exc))
    for name in ('records/attempt_started.json', 'records/launch_handoff.json', 'control/approval.json',
                 'control/site_lock.json', 'control/watcher', 'mx_shadow'):
        if os.path.lexists(ROOT / name):
            errors.append('unexpected CPU-scope pathname ' + name)
    for name in ('records/controller.stdout', 'records/witness.stdout'):
        if os.path.lexists(ROOT / name):
            data = raw(name)
            emit('RAW_SCOPE_LOG', {'file': name, 'bytes': len(data), 'text': data.decode(errors='replace')})
    present = {name: len(raw(name)) for name in RUNTIME_FILES if name != 'records/probe_result.json' and os.path.lexists(ROOT / name)}
    summary = {'result': 'PASS' if not errors else 'UNKNOWN', 'errors': errors, 'elapsed_s': time.monotonic() - started,
               'controller_terminal': terminal, 'staged_regular_bytes': table['staged_regular_bytes'], 'runtime_regular_files': present,
               'prepared_root': str(ROOT), 'site_receipt_not_reusable_as_gpu_lock': True}
    sup['publish'](ROOT, 'records/probe_result.json', summary)
    emit('CPU_STAGE_DISPOSITION', summary)
    raise SystemExit(0 if not errors else 2)


if __name__ == '__main__':
    main()
