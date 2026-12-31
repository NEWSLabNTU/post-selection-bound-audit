nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
ulimit -c 0
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'AB29K01_STOP'
import hashlib
import json
import os
from pathlib import Path
import pwd
import signal
import stat
import sys

ROOT = Path('/home/thsxw/cl436_womd_reader/p12_29j')
ATTEMPT = 'AB29K01'
ADMIN = ROOT / ('admin_' + ATTEMPT)
MARKS = ROOT / 'attempts' / ATTEMPT
LAUNCH = ROOT / '29k/launch_ab_29k.sh'
WORKER = ROOT / '29k/worker_ab_29k.py'
PYTHON = Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')
BIND = 'd52d2ae0e2594cd6225a851011697b6eb69f058a1b4b4bba1ab72fa0bf48c6ab'
WATCH = '6092a60c687b58ddcf7fb4a90026c15e18bc9ae60675d85f48668a7cd5619a7a'
START_NS = 1798513749380972203
UID = os.getuid()
phase = 'host-account'


def need(condition):
    if not condition:
        raise ValueError('original-attempt-identity')


def checked(path, directory=False):
    info = path.lstat()
    kind = stat.S_ISDIR if directory else stat.S_ISREG
    need(kind(info.st_mode) and info.st_uid == UID and not info.st_mode & 0o077
         and path.resolve(strict=True) == path)


def unique(items):
    out = dict(items)
    need(len(out) == len(items))
    return out


def record(path):
    checked(path)
    return json.loads(path.read_bytes(), object_pairs_hook=unique)


def original(name):
    data = record(ADMIN / (name + '.json'))
    need(data.pop('bind') == BIND)
    return data


def present(path):
    try:
        path.lstat()
    except FileNotFoundError:
        return False
    return True


def proc(pid):
    need(type(pid) is int and pid > 1)
    return Path('/proc', str(pid))


def identity(pid):
    row = (proc(pid) / 'stat').read_bytes().rsplit(b') ', 1)[1].split()
    return row[0], [int(row[i]) for i in (1, 3, 19)]


def children(pid):
    return tuple(int(p) for p in (proc(pid) / 'task' / str(pid) / 'children').read_text().split())


def owned(pid):
    rows = (proc(pid) / 'status').read_bytes().splitlines()
    uids = [row.split()[1:] for row in rows if row.startswith(b'Uid:')]
    need(uids == [[str(UID).encode()] * 4])


def worker_role(pid, *flags):
    owned(pid)
    folder = proc(pid)
    command = (folder / 'cmdline').read_bytes().rstrip(b'\0').split(b'\0')
    need(command[1:] == [os.fsencode(v) for v in ('-I', '-B', WORKER, *flags)])
    executable = PYTHON.resolve(strict=True)
    need((folder / 'exe').resolve(strict=True) == executable)
    if flags == ('--supervise',):
        # launch_ab_29k.sh invokes this outer interpreter by its exact path.
        need(command[0] == os.fsencode(PYTHON))
    else:
        # The supervisor invokes the child through sys.executable. The bound
        # worker checks that spelling by resolving it to the approved executable.
        invoked = Path(os.fsdecode(command[0]))
        need(invoked.is_absolute() and invoked.resolve(strict=True) == executable)


def pidfd_api():
    global phase
    open_native = getattr(os, 'pidfd_open', None)
    signal_native = getattr(signal, 'pidfd_send_signal', None)
    if callable(open_native) and callable(signal_native):
        return open_native, signal_native

    import ctypes as ct
    lib = ct.CDLL(None, use_errno=True)

    def checked_rc(rc):
        if rc < 0:
            raise OSError(ct.get_errno(), 'pidfd')
        return rc

    i, u, p = ct.c_int, ct.c_uint, ct.c_void_p
    if hasattr(lib, 'pidfd_open') and hasattr(lib, 'pidfd_send_signal'):
        lib.pidfd_open.argtypes = (i, u)
        lib.pidfd_open.restype = i
        lib.pidfd_send_signal.argtypes = (i, i, p, u)
        lib.pidfd_send_signal.restype = i
        return (lambda pid: checked_rc(lib.pidfd_open(pid, 0)),
                lambda fd, sig: checked_rc(lib.pidfd_send_signal(fd, sig, None, 0)))

    # Same Linux x86_64 LP64 pidfd entry already used by WF #12923.
    phase = 'pidfd-abi'
    need(os.uname().machine == 'x86_64' and ct.sizeof(ct.c_long) == ct.sizeof(p) == 8)
    call = lib.syscall
    call.restype = ct.c_long
    call.argtypes = (ct.c_long,)
    return (lambda pid: checked_rc(call(434, i(pid), u(0))),
            lambda fd, sig: checked_rc(call(424, i(fd), i(sig), p(None), u(0))))


def stop():
    global phase
    need(UID == os.geteuid() != 0 and pwd.getpwuid(UID).pw_name == 'thsxw'
         and os.uname().nodename.split('.')[0] == 'newslab-server-241')
    phase = 'attempt-record'
    checked(ADMIN, True)
    if present(ADMIN / 'end.json'):
        original('end')
        return 'NO-TERM-TERMINAL'
    need(not present(ADMIN / 'hold.json') and original('tmux') == {'rc': 0}
         and original('issued')['watch_sha'] == WATCH)
    phase = 'installed-program'
    for path, digest in (
        (LAUNCH, 'b71639f37ea9a65fe81e020a7c1f6f1616a041bb63259198ea6bfe8ba1fdd89b'),
        (WORKER, '513545139d439a27785d9e62c109e9c4c700d6c68fd09c0d467a220d65438b1a'),
    ):
        checked(path)
        need(hashlib.sha256(path.read_bytes()).hexdigest() == digest)
    phase = 'supervisor-generation'
    reserved, began = original('reserved'), original('began')
    need(began['start_ns'] == START_NS and reserved['at'] <= START_NS)
    supervisor, outer = reserved['supervisor'], began['pid']
    owned(supervisor)
    need(identity(supervisor)[1] == reserved['identity']
         and identity(outer)[1] == began['identity'] and began['identity'][0] == supervisor)
    phase = 'outer-role'
    worker_role(outer, '--supervise')
    phase = 'child-generation'
    child = children(outer)
    need(len(child) == 1)
    child = child[0]
    state, generation = identity(child)
    need(state not in (b'Z', b'X', b'x', b'T', b't')
         and generation[0] == outer and generation[1] == began['identity'][1]
         and generation[2] >= began['identity'][2])
    phase = 'worker-marker'
    checked(MARKS, True)
    marker = record(MARKS / 'START.json')
    need(marker.get('cell') == 'AutoBot' and marker.get('pid') == child
         and marker.get('status') == 'reading-not-yet-entered'
         and not present(MARKS / 'OWNER_RETURN.json'))
    phase = 'worker-role'
    worker_role(child, '--p12-meter-worker', 'AutoBot')

    phase = 'pidfd-api'
    open_fd, send = pidfd_api()
    phase = 'pidfd-open'
    try:
        fd = open_fd(child)
    except ProcessLookupError:
        return 'NO-TERM-CHILD-EXITED'
    try:
        phase = 'generation-recheck'
        if present(ADMIN / 'end.json'):
            original('end')
            return 'NO-TERM-TERMINAL'
        if present(MARKS / 'OWNER_RETURN.json'):
            return 'NO-TERM-OWNER-RETURNED'
        try:
            state, again = identity(child)
            need(again == generation and children(outer) == (child,)
                 and identity(outer)[1] == began['identity']
                 and identity(supervisor)[1] == reserved['identity']
                 and state not in (b'Z', b'X', b'x', b'T', b't'))
            worker_role(child, '--p12-meter-worker', 'AutoBot')
            if present(ADMIN / 'end.json') or present(MARKS / 'OWNER_RETURN.json'):
                return 'NO-TERM-OWNER-FINISHING'
            phase = 'pidfd-term'
            send(fd, signal.SIGTERM)
        except (FileNotFoundError, ProcessLookupError):
            return 'NO-TERM-PROCESS-UNOBSERVED'
        return 'TERM-SENT'
    finally:
        os.close(fd)


try:
    result = stop()
except (AttributeError, KeyError, NotImplementedError, OSError, TypeError, ValueError):
    result = 'HOLD-NO-TERM ' + phase
print(ATTEMPT, result, flush=True)
sys.exit(int(result.startswith('HOLD-NO-TERM')))
AB29K01_STOP
