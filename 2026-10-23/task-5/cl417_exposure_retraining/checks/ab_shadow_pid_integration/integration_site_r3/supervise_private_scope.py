"""Detached host controller and pipe-owned PID 1 for a separately approved shadow."""

import argparse
from contextlib import contextmanager
import ctypes
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import select
import signal
import socket
import stat
import subprocess
import sys
import tempfile
import time


HERE = Path(__file__).resolve().parent
PREFIX = Path('/home/thsxw/cl417_exposure/ab_shadow')
PYTHON = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
SCRIPT = 'control/supervise_private_scope.py'
HOST = 'newslab-server-241'
UID = 1000090
SHA = re.compile(r'[a-f0-9]{64}\Z')
ATTEMPT = re.compile(r'cl417-ab-rehearsal-[a-z0-9-]+\Z')
CPU_LIMIT, ACTION_LIMIT, EXIT_LIMIT = 900, 2580, 120
COMMON_SHA = 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a'
LINKS_SHA = '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f'
EXIT_SHA = '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4'
PROC = Path('/proc')


def exact_file(root, relative, *, limit=1024 * 1024):
    path = root / relative
    if path.resolve(strict=True) != path or root not in path.parents or not path.is_file():
        raise ValueError('unbound file: ' + relative)
    with path.open('rb') as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError('bounded read exceeded: ' + relative)
    return data


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def checked(root, relative, expected):
    raw = exact_file(root, relative)
    if not isinstance(expected, str) or not SHA.fullmatch(expected) or sha(raw) != expected:
        raise ValueError('unexpected bytes for ' + relative)
    return raw


def existing(root, relative):
    try:
        return json.loads(exact_file(root, relative))
    except FileNotFoundError:
        return None


def publish(root, relative, value):
    """Exclusive atomic publication, including the native stop file's one-link rule."""
    target = root / relative
    if target.parent not in (root / 'records', root / 'control') or target.parent.resolve(strict=True) != target.parent:
        raise ValueError('unbound output parent')
    raw = (json.dumps(value, sort_keys=True, separators=(',', ':')) + '\n').encode()
    fd, temporary = tempfile.mkstemp(prefix='.cl417-', dir=target.parent)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        rename = ctypes.CDLL(None, use_errno=True).renameat2
        rename.argtypes = (ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_uint)
        rename.restype = ctypes.c_int
        if rename(-100, os.fsencode(temporary), -100, os.fsencode(target), 1):
            error = ctypes.get_errno()
            raise OSError(error, os.strerror(error), str(target))
        directory = os.open(target.parent, os.O_DIRECTORY | os.O_RDONLY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    finally:
        if os.path.lexists(temporary):
            os.unlink(temporary)
    return sha(raw)


@contextmanager
def gate(root):
    fd = os.open(root / 'control/launch_gate.lock', os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
    try:
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode) or st.st_uid != os.getuid() or st.st_nlink != 1:
            raise ValueError('unbound launch lock')
        expires = time.monotonic() + 2
        while True:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= expires:
                    raise TimeoutError('shadow launch gate did not settle')
                time.sleep(0.01)
        yield
    finally:
        os.close(fd)


def handoff(gate_call, expected, read_live, stopped, send):
    """The same lock serializes identity verification, hold, and the handoff."""
    with gate_call():
        if stopped():
            return 'HELD'
        live = read_live()
        if expected is None or live is None or live != expected:
            return 'UNKNOWN'
        if stopped():
            return 'HELD'
        send()
        return 'HANDED_OFF'


def root_check(root):
    if (root.parent != PREFIX or not ATTEMPT.fullmatch(root.name) or root.resolve(strict=True) != root
            or Path(__file__).resolve() != root / SCRIPT or os.getuid() != UID):
        raise ValueError('expected exact shadow root, program and account')


def preparation(args):
    root_check(args.root)
    data = json.loads(checked(args.root, 'control/prepare_scope.json', args.preparation_sha256))
    if (data['schema'], data['action'], data['attempt_id'], data['root']) != (
            'cl417-scope-prepare-v1', 'PREPARE_CPU_SCOPE', args.root.name, str(args.root)):
        raise ValueError('private scope preparation is not separately bound')
    if type(data['prepare_seconds']) is not int or not 0 < data['prepare_seconds'] <= CPU_LIMIT:
        raise ValueError('preparation exceeds the existing CPU budget')
    for role in (SCRIPT, 'control/identity_broker.py', 'control/shadow_proc.py', 'control/shadow_proc_base.py'):
        checked(args.root, role, data['role_sha256'][role])
    return data


def own_incarnation(broker, pid, boot):
    row = broker['snapshot'](pid, boot, UID, owned=True)
    return None if row is None else (row['pid'], row['ticks'], row['boot'], row['namespace'], row['nspid'])


def children(pid):
    return [int(token) for token in (PROC / str(pid) / 'task' / str(pid) / 'children').read_text().split()]


def transport(value):
    if len(value.split()) != 4 or not all(re.fullmatch(r'[A-Za-z0-9.:]+', token) for token in value.split()):
        raise ValueError('unbound SSH four-tuple')
    return value


def hold(root, reason):
    if not os.path.lexists(root / 'control/launch_hold.json'):
        try:
            publish(root, 'control/launch_hold.json', {'attempt_id': root.name, 'reason': reason,
                                                       'monotonic_ns': time.monotonic_ns()})
        except FileExistsError:
            pass
    # Once latched, even a queued spawner refuses. Wait for any earlier critical section to drain.
    with gate(root):
        pass


def held(root):
    return os.path.lexists(root / 'control/launch_hold.json') or os.path.lexists(root / 'records/transport_lost.json')


def python_argv(root, mode, *flags):
    return [PYTHON, '-I', '-B', '-S', str(root / SCRIPT), mode, str(root), *flags]


def scope_environment(root):
    return {'PATH': '/usr/bin:/bin', 'LC_ALL': 'C', 'HOME': str(root)}


def witness(args):
    settings = preparation(args)
    if socket.gethostname().split('.')[0] != HOST or not os.readlink('/proc/self/fd/1').startswith(('pipe:[', 'socket:[')):
        raise ValueError('a dedicated, non-TTY host transport is required')
    first = transport(os.environ['SSH_CONNECTION'])
    boot = (PROC / 'sys/kernel/random/boot_id').read_text().strip()
    loader = runpy.run_path(str(args.root / 'control/identity_broker.py'))
    birth = own_incarnation(loader, os.getpid(), boot)
    if birth is None:
        raise ValueError('no witness birth identity')
    witness_tag = sha(json.dumps([*birth, first], sort_keys=True).encode())
    signal.signal(signal.SIGHUP, signal.SIG_IGN)
    signal.signal(signal.SIGPIPE, signal.SIG_IGN)
    # An exclusive durable claim makes a second witness unable to create a second scope.
    publish(args.root, 'records/witness_origin.json', {'signature': witness_tag, 'birth': list(birth), 'transport': first})
    with (args.root / 'records/controller.stdout').open('xb') as stream:
        child = subprocess.Popen(python_argv(args.root, 'controller', '--preparation-sha256', args.preparation_sha256,
                                              '--witness-tag', witness_tag), stdin=subprocess.DEVNULL,
                                 stdout=stream, stderr=subprocess.STDOUT, start_new_session=True,
                                 env=scope_environment(args.root))
    deadline = time.monotonic() + settings['prepare_seconds'] + ACTION_LIMIT + EXIT_LIMIT
    while child.poll() is None and time.monotonic() < deadline:
        try:
            os.write(1, b'CL417_SHADOW_HEARTBEAT\n')
        except BrokenPipeError:
            broken_at = time.monotonic_ns()
            try:
                hold(args.root, 'bound SSH stdout EPIPE')
            finally:
                publish(args.root, 'records/transport_lost.json', {'signature': witness_tag, 'transport': first,
                                                                  'event': 'EPIPE', 'monotonic_ns': broken_at})
            return
        time.sleep(0.2)


def read_approval(root, request, common):
    if set(request) != {'ready_sha256', 'lock_sha256', 'approval_sha256'}:
        raise ValueError('ambiguous launch handoff')
    lock = common['approved_lock'](root, request['lock_sha256'], request['approval_sha256'])
    ready = lock['shadow_pid_integration_r3']['controller_ready_sha256']
    if request['ready_sha256'] != ready:
        raise ValueError('launch request uses a different controller-ready receipt')
    checked(root, 'records/controller_ready.json', ready)
    return lock


def request_launch(args):
    preparation(args)
    request = dict(ready_sha256=args.ready_sha256, lock_sha256=args.lock_sha256, approval_sha256=args.approval_sha256)
    common = bound_module(args.root, 'control/shared_common.py', COMMON_SHA)
    with gate(args.root):
        if held(args.root):
            raise ValueError('shadow launch is held')
        read_approval(args.root, request, common)
        ready = json.loads(checked(args.root, 'records/controller_ready.json', args.ready_sha256))
        if time.monotonic_ns() >= ready['prepare_deadline_monotonic_ns']:
            raise ValueError('prepared scope expired before requested handoff')
        publish(args.root, 'records/launch_handoff.json', request)


def bound_module(root, relative, expected):
    checked(root, relative, expected)
    return runpy.run_path(str(root / relative))


def pipe_line(channel, doc):
    data = (json.dumps(doc, separators=(',', ':')) + '\n').encode()
    if len(data) >= 4096 or channel.write(data) != len(data):
        raise ValueError('private PID 1 control frame did not write whole')
    channel.flush()


def pid1(args):
    if os.getpid() != 1 or not sys.stdin.buffer.readable() or args.absolute_deadline <= time.monotonic():
        raise ValueError('not the bound private init')
    preparation(args)
    common = bound_module(args.root, 'control/shared_common.py', COMMON_SHA)
    wrapper = None
    pending = b''
    while time.monotonic() < args.absolute_deadline:
        while True:
            try:
                pid, status = os.waitpid(-1, os.WNOHANG)
            except ChildProcessError:
                break
            if pid == 0:
                break
            if wrapper is not None and pid == wrapper.pid:
                wrapper.returncode = os.waitstatus_to_exitcode(status)
        if b'\n' not in pending:
            timeout = min(0.2, max(0, args.absolute_deadline - time.monotonic()))
            if not select.select([0], [], [], timeout)[0]:
                continue
            fragment = os.read(0, 4096)
            if not fragment:
                return
            pending += fragment
            if b'\n' not in pending and len(pending) >= 4096:
                raise ValueError('oversized private init control frame')
            if b'\n' not in pending:
                continue
        line, _, pending = pending.partition(b'\n')
        if line == b'{"exit":true}':
            return
        if wrapper is not None:
            raise ValueError('duplicate request to private PID 1')
        request = json.loads(line)
        lock = read_approval(args.root, request, common)
        ready = json.loads(checked(args.root, 'records/controller_ready.json', request['ready_sha256']))
        bridge_path = 'control/start_shadow_r3.py'
        checked(args.root, bridge_path, lock['shadow_pid_integration_r3']['role_sha256'][bridge_path])
        def spawn():
            nonlocal wrapper
            wrapper = subprocess.Popen([PYTHON, '-B', str(args.root / bridge_path), str(args.root),
                                        '--lock-sha256', request['lock_sha256'], '--approval-sha256', request['approval_sha256']],
                                       stdin=subprocess.DEVNULL, env=lock['execution_environment'])

        if handoff(lambda: gate(args.root), ready['private_pid_view'], lambda: os.readlink('/proc/self/ns/pid'),
                   lambda: held(args.root), spawn) != 'HANDED_OFF':
            return


def own_tree(broker, scope, boot):
    roster, pending = {}, [scope['pid']]
    while pending:
        pid = pending.pop()
        if pid in roster:
            continue
        row = broker['snapshot'](pid, boot, UID, owned=True)
        if not broker['eligible_member'](row, scope, UID):
            continue
        try:
            raw = (PROC / str(pid) / 'cmdline').read_bytes()
            kids = children(pid)
        except FileNotFoundError:
            continue
        if broker['snapshot'](pid, boot, UID, owned=True) != row:
            continue
        roster[pid] = {**row, 'argv': [os.fsdecode(x) for x in raw.split(b'\0') if x]}
        pending.extend(kids)
        if len(roster) > 384:
            raise ValueError('private roster exceeds bound')
    return roster


def native_entry(root, roster):
    code = root / 'mx_shadow/code'
    jobs = [row for row in roster.values() if str(code / 'job_formal_local.py') in row['argv']]
    if len(jobs) != 1:
        return None
    job = jobs[0]
    entries = [row for row in roster.values() if row['parent'] == job['pid'] and str(code / 'train_entry.py') in row['argv']]
    if len(entries) != 1:
        return None
    entry = entries[0]
    prefix = f'mx_shadow/runtime/{root.name}'
    try:
        rows = [json.loads(line) for line in exact_file(root, prefix + '/RUN_LINEAGE.jsonl', limit=16 * 1024 * 1024).splitlines()]
        starts = [row['run_id'] for row in rows if row.get('kind') == 'run_start']
        if len(starts) != 1 or not re.fullmatch(r'[a-f0-9]{32}', starts[0]):
            return None
        relative = prefix + '/runs/' + starts[0]
        record = json.loads(exact_file(root, relative + '/run_record.json'))
        config = 'mx_shadow/code/configs/' + root.name + '.json'
        argv = entry['argv']
        config_sha = argv[argv.index('--config-sha256') + 1]
        if (argv[argv.index('--config') + 1] != str(root / config) or record['config_file_sha256'] != config_sha
                or record['run_identity'] != root.name or record['run_id'] != starts[0]):
            return None
        data = checked(root, config, config_sha)
        return job, entry, relative, record, config_sha, data
    except (FileNotFoundError, KeyError, ValueError, IndexError):
        return None


def observed_identity(row):
    return dict(pid=row['pid'], nspid=row['nspid'], start_ticks=row['ticks'], pid_namespace=row['namespace'])


def exit_identity(row):
    return dict(pid=row['pid'], ticks=row['ticks'], boot_id=row['boot'], uid=row['uids'][1],
                pidns=row['namespace'], nspid=row['nspid'], sid=row['sid'])


def controller(args):
    settings = preparation(args)
    root = args.root
    origin = existing(root, 'records/witness_origin.json')
    if origin is None or origin['signature'] != args.witness_tag or os.getsid(0) != os.getpid():
        raise ValueError('detached controller must be bound to the witness')
    first = transport(origin['transport'])
    common = bound_module(root, 'control/shared_common.py', COMMON_SHA)
    links = bound_module(root, 'control/shadow_links.py', LINKS_SHA)
    exit_tool = bound_module(root, 'control/exit_identity_r2.py', EXIT_SHA)
    view = exit_tool['host_view']()
    if socket.gethostname().split('.')[0] != HOST or view['unfiltered_proc'] is not True:
        raise ValueError('a verified unfiltered host view is required by the controller alone')
    boot = view['boot_id']
    broker_code = runpy.run_path(str(root / 'control/identity_broker.py'))
    host = broker_code['snapshot'](os.getpid(), boot, UID, owned=True)
    asserted = origin['birth']
    expected_witness = (*asserted[:-1], tuple(asserted[-1]))
    actual = own_incarnation(broker_code, asserted[0], boot)
    if actual != expected_witness or host is None or host['namespace'] != view['pid_view']:
        raise ValueError('host controller or SSH witness identity missing or changed')
    ctypes.CDLL(None).renameat2  # required guard/stop publication primitive
    with (root / 'control/launch_gate.lock').open('xb'):
        pass
    prepared_end = time.monotonic() + settings['prepare_seconds']
    absolute = prepared_end + ACTION_LIMIT + EXIT_LIMIT
    proc = subprocess.Popen(['/usr/bin/unshare', '--user', '--map-current-user', '--pid', '--fork', '--mount', '--mount-proc',
                             '--net', *python_argv(root, 'pid1', '--preparation-sha256', args.preparation_sha256,
                                                   '--absolute-deadline', str(absolute))], stdin=subprocess.PIPE,
                            env=scope_environment(root))
    server, observer, scope, request, stopped_at = None, None, None, None, None
    roster_log = {}
    try:
        while time.monotonic() < min(prepared_end, absolute) and proc.poll() is None and not held(root):
            kids = children(proc.pid)
            if len(kids) == 1:
                row = broker_code['snapshot'](kids[0], boot, UID, owned=True)
                if row and row['nspid'] == (kids[0], 1) and row['namespace'] != host['namespace']:
                    scope = row
                    break
            time.sleep(0.1)
        if scope is None:
            hold(root, 'private PID 1 or transport missing')
            return
        server = broker_code['Broker'](root, host, scope, UID)
        expected = own_incarnation(broker_code, scope['pid'], boot)
        roster_log[scope['pid']] = scope
        ready = {'attempt_id': root.name, 'private_pid_view': scope['namespace'], 'host_pid_view': host['namespace'],
                 'supervisor_sha256': settings['role_sha256'][SCRIPT], 'pid1_inner': 1,
                 'host_projection': 'LIMITED_PEERCRED_RPC', 'launch_interlock': 'READY', 'transport_watch': 'READY',
                 'host_witness_pid': host['pid'], 'host_witness_ticks': host['ticks'], 'pid1_birth': exit_identity(scope),
                 'live_namespaces': {name: os.readlink(PROC / str(scope['pid']) / 'ns' / name) for name in ('pid', 'mnt', 'net')},
                 'cgroup_record': scope['cgroup'], 'boot_id': boot,
                 'prepare_deadline_monotonic_ns': int(prepared_end * 1e9)}
        ready_sha = publish(root, 'records/controller_ready.json', ready)
        while time.monotonic() < prepared_end and proc.poll() is None and not held(root):
            claimed = existing(root, 'records/launch_handoff.json')
            if claimed is not None:
                lock = read_approval(root, claimed, common)
                limit = lock['run_limit_seconds']
                grace = lock['shadow_pid_integration_r3']['exit_grace_seconds']
                if not (claimed['ready_sha256'] == ready_sha and type(limit) is int and 0 < limit <= ACTION_LIMIT
                        and type(grace) is int and 0 < grace < EXIT_LIMIT):
                    raise ValueError('unbound run deadline or controller receipt')
                server.enabled.set()
                result = handoff(lambda: gate(root), (expected, expected_witness),
                                 lambda: (own_incarnation(broker_code, scope['pid'], boot),
                                          own_incarnation(broker_code, asserted[0], boot)),
                                 lambda: held(root) or time.monotonic() >= prepared_end, lambda: pipe_line(proc.stdin, claimed))
                if result == 'HANDED_OFF':
                    request = claimed
                    cutoff = time.monotonic() + limit
                else:
                    hold(root, 'private start handoff ' + result)
                break
            time.sleep(0.1)
        if request is None:
            hold(root, 'prepared scope ended without a bound handoff')
            return
        stop_sent, observed = False, False
        while proc.poll() is None:
            now = time.monotonic()
            live_scope = own_incarnation(broker_code, scope['pid'], boot) == expected
            if not live_scope:
                hold(root, 'private PID 1 birth is no longer verified')
                break
            roster = own_tree(broker_code, scope, boot)
            for pid, row in roster.items():
                old = roster_log.setdefault(pid, row)
                if old['ticks'] != row['ticks']:
                    raise ValueError('PID reuse within this watched roster')
            entry = native_entry(root, roster)
            if stopped_at is None and (held(root) or now >= cutoff
                                       or own_incarnation(broker_code, asserted[0], boot) != expected_witness):
                stopped_at = now
                hold(root, 'transport, stop or deadline')
            if stopped_at is not None:
                if entry is not None and not stop_sent:
                    job, active, _, record, config_sha, config = entry
                    target, doc = links['stop_document'](root, config, config_sha, record, root.name + '-bounded-stop')
                    with gate(root):
                        if own_incarnation(broker_code, active['pid'], boot) == (active['pid'], active['ticks'], boot, active['namespace'], active['nspid']):
                            publish(root, target.relative_to(root).as_posix(), doc)
                            stop_sent = True
                if now >= min(stopped_at + grace, cutoff + EXIT_LIMIT - 1):
                    break
            elif not observed and entry and (root / 'records/sequence_result.json').is_file():
                job, active, relative, record, _, _ = entry
                if all((root / relative / name).is_file() for name in ('initial_state_record.json', 'initial_state_first_forward.json', 'step_log_rank0.jsonl')):
                    observed = True
                    host_receipt = {**request, 'attempt_id': root.name, 'boot_id': boot, 'job': observed_identity(job),
                                    'entry': observed_identity(active), 'native_run_id': record['run_id']}
                    receipt_sha = publish(root, 'records/host_entry.json', host_receipt)
                    path = 'control/host_evidence.py'
                    checked(root, path, lock['shadow_pid_integration_r3']['role_sha256'][path])
                    with (root / 'records/r2_observer.stdout').open('xb') as stream:
                        observer = subprocess.Popen([PYTHON, '-B', str(root / path), 'observe', str(root),
                                                     '--lock-sha256', request['lock_sha256'], '--approval-sha256', request['approval_sha256'],
                                                     '--receipt-sha256', receipt_sha, '--query-seconds', str(min(30, grace))],
                                                    stdin=subprocess.DEVNULL, stdout=stream, stderr=subprocess.STDOUT)
            if (root / 'records/sequence_result.json').is_file() and len(roster) == 1:
                hold(root, 'sequence finished and private descendants no longer visible')
                break
            time.sleep(0.2)
    finally:
        if server:
            server.close()
        # The privately inherited pipe names the exact owned PID 1, without signalling any numeric PID.
        try:
            pipe_line(proc.stdin, {'exit': True})
        except (BrokenPipeError, OSError):
            pass
        proc.stdin.close()
        try:
            rc = proc.wait(timeout=min(10, max(0.1, absolute - time.monotonic())))
        except subprocess.TimeoutExpired:
            rc = None
        if request and scope and rc == 0:
            births = {'namespace_init': exit_identity(scope)}
            for pid, row in roster_log.items():
                if pid == scope['pid']:
                    continue
                argv = row.get('argv', [])
                role = next((name for name, path in (('watcher', 'control/watcher/watch_shared.py'),
                                                      ('job', 'mx_shadow/code/job_formal_local.py'),
                                                      ('entry', 'mx_shadow/code/train_entry.py')) if str(root / path) in argv), None)
                births[role if role and role not in births else f'worker_{pid}'] = exit_identity(row)
            publish(root, 'records/exit_births.json', {**request, 'attempt_id': root.name, 'first_transport': first,
                                                      'host_view': view, 'births': births})
        publish(root, 'records/controller_terminal.json', {'attempt_id': root.name, 'scope_wrapper_rc': rc,
                                                           'attempt_handoff': request is not None,
                                                           'observer_rc': observer.poll() if observer else None,
                                                           'disposition': 'INDEPENDENT_READBACK_REQUIRED' if rc == 0 else 'UNKNOWN'})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=('witness', 'controller', 'pid1', 'request-launch', 'request-stop'))
    parser.add_argument('root', type=Path)
    parser.add_argument('--preparation-sha256', required=True)
    for flag in ('witness-tag', 'ready-sha256', 'lock-sha256', 'approval-sha256'):
        parser.add_argument('--' + flag)
    parser.add_argument('--absolute-deadline', type=float)
    args = parser.parse_args()
    actions = {'witness': witness, 'controller': controller, 'pid1': pid1, 'request-launch': request_launch}
    try:
        if args.mode == 'request-stop':
            preparation(args)
            hold(args.root, 'operator stop request')
        else:
            actions[args.mode](args)
    except (AttributeError, KeyError, OSError, TypeError, ValueError, subprocess.SubprocessError) as exc:
        print(json.dumps({'status': 'UNKNOWN', 'reason': str(exc)}), file=sys.stderr, flush=True)
        raise SystemExit(2)


if __name__ == '__main__':
    main()
