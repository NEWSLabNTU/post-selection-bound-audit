#!/usr/bin/env python3
"""CL61 namespace supervisor: PID 1 of the private PID namespace (stdlib only, Linux only).

Launched as  systemd-run --user --scope ... -- unshare --user --map-root-user --mount --pid --fork
--mount-proc -- <python> -B -I supervisor.py <batch-plan.json>.
It mounts tmpfs on /tmp and /dev/shm, points TMPDIR/MPLCONFIGDIR/XDG_CACHE_HOME/NUMBA_CACHE_DIR/HOME
under /tmp, restricts itself with Landlock (writable: /tmp, /dev/shm, the plan's writable dirs, /dev/null),
sets RLIMIT_FSIZE/RLIMIT_AS, runs one worker, reaps every process, and writes its receipt into the
product dir.  Any abnormal end is the end of PID 1: the kernel then kills the whole namespace."""
import ctypes
import hashlib
import json
import os
import posixpath
import resource
import signal
import stat
import subprocess
import sys
import time

MS_NOSUID, MS_NODEV = 2, 4
PR_SET_NO_NEW_PRIVS = 38
SYS_CREATE, SYS_ADD_RULE, SYS_RESTRICT = 444, 445, 446  # x86_64 / aarch64 landlock syscalls
LANDLOCK_CREATE_RULESET_VERSION = 1
LANDLOCK_RULE_PATH_BENEATH = 1
FS = {'EXECUTE': 1 << 0, 'WRITE_FILE': 1 << 1, 'READ_FILE': 1 << 2, 'READ_DIR': 1 << 3, 'REMOVE_DIR': 1 << 4,
      'REMOVE_FILE': 1 << 5, 'MAKE_CHAR': 1 << 6, 'MAKE_DIR': 1 << 7, 'MAKE_REG': 1 << 8, 'MAKE_SOCK': 1 << 9,
      'MAKE_FIFO': 1 << 10, 'MAKE_BLOCK': 1 << 11, 'MAKE_SYM': 1 << 12, 'REFER': 1 << 13, 'TRUNCATE': 1 << 14}
FILE_ONLY = FS['WRITE_FILE'] | FS['TRUNCATE']
WORK = '/tmp/work'
STOP = {'reason': None}


def write_rights(abi):
    """All write-class rights the running Landlock ABI knows (reads/execute stay unrestricted)."""
    rights = (FS['WRITE_FILE'] | FS['REMOVE_DIR'] | FS['REMOVE_FILE'] | FS['MAKE_CHAR'] | FS['MAKE_DIR']
              | FS['MAKE_REG'] | FS['MAKE_SOCK'] | FS['MAKE_FIFO'] | FS['MAKE_BLOCK'] | FS['MAKE_SYM'])
    if abi >= 2:
        rights |= FS['REFER']
    if abi >= 3:
        rights |= FS['TRUNCATE']
    return rights


def validate_shell(shell):
    need_int = ('tmpfs_bytes', 'shm_bytes', 'rlimit_fsize_bytes', 'rlimit_as_bytes', 'wall_seconds',
                'heartbeat_seconds', 'max_files', 'hash_limit_bytes')
    for key in need_int:
        if type(shell.get(key)) is not int or shell[key] < 0:
            raise ValueError('shell.%s must be a nonnegative int' % key)
    if not shell['worker_argv'] or not all(isinstance(x, str) for x in shell['worker_argv']):
        raise ValueError('worker_argv must be a nonempty string list')
    for path in shell['writable_dirs']:
        if not posixpath.isabs(path) or posixpath.normpath(path) != path or path in ('/', '/tmp', '/dev/shm'):
            raise ValueError('writable dir must be a normalized absolute product path: %r' % path)
    product = shell.get('product_dir')
    if product is not None and product not in shell['writable_dirs']:
        raise ValueError('product_dir must be one of writable_dirs')
    if '/' in shell['receipt_name'] or not shell['receipt_name'].endswith('.json'):
        raise ValueError('receipt_name must be a plain .json file name')
    return shell


def emit(row):
    """Heartbeat / status line to the parent pipe; a closed pipe means the parent is gone."""
    try:
        sys.stdout.write(json.dumps(row, sort_keys=True) + '\n')
        sys.stdout.flush()
    except (BrokenPipeError, OSError):
        STOP['reason'] = STOP['reason'] or 'parent_pipe_closed'


def on_signal(signum, frame):
    STOP['reason'] = STOP['reason'] or 'signal_%d' % signum


def libc():
    lib = ctypes.CDLL(None, use_errno=True)
    lib.syscall.restype = ctypes.c_long
    return lib


def check(ret, what):
    if ret < 0:
        err = ctypes.get_errno()
        raise OSError(err, '%s: %s' % (what, os.strerror(err)))
    return ret


def mount_tmpfs(lib, target, size):
    check(lib.mount(b'none', target.encode(), b'tmpfs', ctypes.c_ulong(MS_NOSUID | MS_NODEV),
                    ('size=%d,mode=1777' % size).encode()), 'mount ' + target)


class PathBeneath(ctypes.Structure):
    _pack_ = 1
    _fields_ = [('allowed_access', ctypes.c_uint64), ('parent_fd', ctypes.c_int32)]


def landlock(lib, writable_dirs, writable_files):
    abi = check(lib.syscall(ctypes.c_long(SYS_CREATE), ctypes.c_void_p(None), ctypes.c_size_t(0),
                            ctypes.c_uint32(LANDLOCK_CREATE_RULESET_VERSION)), 'landlock abi')
    handled = write_rights(abi)
    attr = ctypes.c_uint64(handled)
    fd = check(lib.syscall(ctypes.c_long(SYS_CREATE), ctypes.byref(attr), ctypes.c_size_t(8), ctypes.c_uint32(0)),
               'landlock_create_ruleset')
    rules = []
    for path, rights in [(p, handled) for p in writable_dirs] + [(p, handled & FILE_ONLY) for p in writable_files]:
        pfd = os.open(path, os.O_PATH | os.O_CLOEXEC)
        try:
            rule = PathBeneath(rights, pfd)
            check(lib.syscall(ctypes.c_long(SYS_ADD_RULE), ctypes.c_int(fd), ctypes.c_int(LANDLOCK_RULE_PATH_BENEATH),
                              ctypes.byref(rule), ctypes.c_uint32(0)), 'landlock_add_rule ' + path)
        finally:
            os.close(pfd)
        rules.append({'path': path, 'allowed_access': rights})
    check(lib.prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0), 'no_new_privs')
    check(lib.syscall(ctypes.c_long(SYS_RESTRICT), ctypes.c_int(fd), ctypes.c_uint32(0)), 'landlock_restrict_self')
    os.close(fd)
    return {'abi': abi, 'handled_access_fs': handled, 'rules': rules}


def cgroup_dir():
    for line in open('/proc/self/cgroup', encoding='utf-8').read().splitlines():
        if line.startswith('0::'):
            return '/sys/fs/cgroup' + line[3:]
    return None


def cgroup_read(base, names):
    out = {}
    for name in names:
        try:
            out[name] = open(os.path.join(base, name), encoding='utf-8').read().strip()
        except OSError as exc:
            out[name] = {'error': exc.strerror}
    return out


def as_int(text):
    try:
        return int(text)
    except (TypeError, ValueError):
        return None


def file_digest(path, limit):
    size = os.lstat(path).st_size
    if size > limit:
        return None
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def listing(root, hash_limit):
    rows = []
    for base, dirs, files in os.walk(root):
        dirs.sort()
        for name in sorted(dirs) + sorted(files):
            full = os.path.join(base, name)
            s = os.lstat(full)
            kind = 'dir' if stat.S_ISDIR(s.st_mode) else 'file' if stat.S_ISREG(s.st_mode) else 'other'
            rows.append({'rel': os.path.relpath(full, root), 'type': kind, 'size': s.st_size,
                         'allocated': s.st_blocks * 512, 'mtime_ns': s.st_mtime_ns,
                         'sha256': file_digest(full, hash_limit) if kind == 'file' else None})
    return rows


def tail(path, limit=1 << 20):
    try:
        raw = open(path, 'rb').read()
    except OSError:
        return None
    return {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(),
            'tail': raw[-limit:].decode('utf-8', 'replace')}


def kill_all():
    """As PID 1, -1 reaches every other process of this namespace."""
    try:
        os.kill(-1, signal.SIGKILL)
    except ProcessLookupError:
        pass


def _others_alive():
    try:
        os.kill(-1, 0)
        return True
    except ProcessLookupError:
        return False


def rusage_dict(ru):
    """wait4 rusage of one reaped child; on Linux ru_maxrss is KiB and covers the child and its waited-for descendants."""
    return {'ru_maxrss_kib': ru.ru_maxrss, 'ru_utime_s': ru.ru_utime, 'ru_stime_s': ru.ru_stime,
            'ru_minflt': ru.ru_minflt, 'ru_majflt': ru.ru_majflt, 'ru_inblock': ru.ru_inblock, 'ru_oublock': ru.ru_oublock}


def reap(worker_pid, state):
    while True:
        try:
            pid, status, ru = os.wait4(-1, os.WNOHANG)
        except ChildProcessError:
            return
        if pid == 0:
            return
        if pid == worker_pid:
            state['worker_status'] = status
            state['worker_exit'] = os.waitstatus_to_exitcode(status)
            state['worker_end_ns'] = time.time_ns()
            state['worker_rusage'] = rusage_dict(ru)
        else:
            others = state.setdefault('other_reaped', {'count': 0, 'max_ru_maxrss_kib': 0})
            others['count'] += 1
            others['max_ru_maxrss_kib'] = max(others['max_ru_maxrss_kib'], ru.ru_maxrss)


def main(argv):
    started = time.time_ns()
    if os.getpid() != 1:
        print(json.dumps({'kind': 'supervisor_refused', 'reason': 'not PID 1 of a new PID namespace'}), flush=True)
        return 90
    plan_path = argv[1]
    raw = open(plan_path, 'rb').read()
    plan = json.loads(raw)
    shell = validate_shell(plan['shell'])
    if shell['worker_argv'][-1] != plan_path:
        raise ValueError('worker_argv must end with this plan path')
    for sig in (signal.SIGHUP, signal.SIGTERM, signal.SIGINT):
        signal.signal(sig, on_signal)
    lib = libc()
    receipt = {'schema': 'cl61-supervisor-receipt-v2', 'plan_path': plan_path,
               'plan_sha256': hashlib.sha256(raw).hexdigest(), 'batch_id': plan.get('batch_id'),
               'role': plan.get('role'), 'started_unix_ns': started}
    mount_tmpfs(lib, '/tmp', shell['tmpfs_bytes'])
    mount_tmpfs(lib, '/dev/shm', shell['shm_bytes'])
    receipt['mounts'] = [l for l in open('/proc/self/mountinfo', encoding='utf-8').read().splitlines()
                         if ' /tmp ' in l or ' /dev/shm ' in l]
    for sub in ('home', 'work', 'work/tmp', 'work/mpl', 'work/cache', 'work/numba'):
        os.mkdir('/tmp/' + sub, 0o700)
    env = {'PATH': '/usr/bin:/bin', 'LANG': 'C.UTF-8', 'HOME': '/tmp/home', 'TMPDIR': WORK + '/tmp',
           'TMP': WORK + '/tmp', 'TEMP': WORK + '/tmp', 'MPLCONFIGDIR': WORK + '/mpl',
           'XDG_CACHE_HOME': WORK + '/cache', 'NUMBA_CACHE_DIR': WORK + '/numba', 'CL61_WORK': WORK,
           'CUDA_VISIBLE_DEVICES': '', 'OMP_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1',
           'OPENBLAS_NUM_THREADS': '1', 'NUMEXPR_NUM_THREADS': '1', 'VECLIB_MAXIMUM_THREADS': '1',
           'PYTHONDONTWRITEBYTECODE': '1', 'CL61_PLAN_SHA256': receipt['plan_sha256']}
    env.update(shell.get('worker_env', {}))
    receipt['landlock'] = landlock(lib, ['/tmp', '/dev/shm'] + list(shell['writable_dirs']), ['/dev/null'])
    resource.setrlimit(resource.RLIMIT_FSIZE, (shell['rlimit_fsize_bytes'], shell['rlimit_fsize_bytes']))
    resource.setrlimit(resource.RLIMIT_AS, (shell['rlimit_as_bytes'], shell['rlimit_as_bytes']))
    cg = cgroup_dir()
    receipt['cgroup'] = cg
    receipt['cgroup_limits'] = cgroup_read(cg, ('memory.max', 'memory.swap.max', 'pids.max')) if cg else None
    out_path, err_path = WORK + '/worker.stdout', WORK + '/worker.stderr'
    with open(out_path, 'xb') as out, open(err_path, 'xb') as err:
        proc = subprocess.Popen(shell['worker_argv'], cwd=WORK, env=env, stdin=subprocess.DEVNULL, stdout=out,
                                stderr=err, start_new_session=True, close_fds=True)
    state = {'worker_pid': proc.pid, 'worker_exit': None, 'worker_start_ns': time.time_ns()}
    emit({'kind': 'worker_started', 'worker_pid_in_namespace': proc.pid, 'landlock_abi': receipt['landlock']['abi']})
    peak = {'memory.current_max': 0, 'memory.swap.current_max': 0, 'samples': 0}
    deadline = time.monotonic() + shell['wall_seconds']
    next_beat = 0.0
    while state['worker_exit'] is None:
        reap(proc.pid, state)
        if cg:
            sample = cgroup_read(cg, ('memory.current', 'memory.swap.current'))
            peak['samples'] += 1
            for key in ('memory.current', 'memory.swap.current'):
                value = as_int(sample[key])
                if value is not None:
                    peak[key + '_max'] = max(peak[key + '_max'], value)
        now = time.monotonic()
        if now >= next_beat:
            emit({'kind': 'heartbeat', 't_ns': time.time_ns(), 'memory_current_max': peak['memory.current_max'],
                  'swap_current_max': peak['memory.swap.current_max']})
            next_beat = now + max(1, shell['heartbeat_seconds'])
        if now > deadline:
            STOP['reason'] = STOP['reason'] or 'wall_timeout'
        if STOP['reason'] and state['worker_exit'] is None:
            break
        if state['worker_exit'] is None:
            time.sleep(0.5)
    proc.returncode = state['worker_exit']  # reaped here; keep Popen from waiting again
    receipt['stop_reason'] = STOP['reason']
    kill_all()  # stopped worker, or orphans left by a finished worker
    deadline_reap = time.monotonic() + 10
    while time.monotonic() < deadline_reap:
        reap(proc.pid, state)
        try:
            os.kill(-1, 0)  # any process left in this namespace?
        except ProcessLookupError:
            break
        time.sleep(0.05)
    reap(proc.pid, state)
    receipt['namespace_empty_before_receipt'] = not _others_alive()
    receipt.update(worker_argv=shell['worker_argv'], worker_exit=state['worker_exit'],
                   worker_start_unix_ns=state['worker_start_ns'], worker_end_unix_ns=state.get('worker_end_ns'),
                   worker_stdout=tail(out_path), worker_stderr=tail(err_path), sampled=peak,
                   worker_rusage=state.get('worker_rusage'), other_reaped=state.get('other_reaped'))
    if cg:
        receipt['cgroup_final'] = cgroup_read(cg, ('memory.peak', 'memory.events', 'memory.swap.current',
                                                   'memory.swap.peak', 'memory.swap.events', 'pids.peak',
                                                   'pids.events', 'memory.current'))
    product = shell.get('product_dir')
    if product:
        receipt['product_listing'] = listing(product, shell['hash_limit_bytes'])
        files = [r for r in receipt['product_listing'] if r['type'] == 'file']
        receipt['product_file_count_before_receipt'] = len(files)
    receipt['finished_unix_ns'] = time.time_ns()
    ok = state['worker_exit'] == 0 and STOP['reason'] is None
    receipt['status'] = 'WORKER_EXIT_0' if ok else 'FAILED'
    data = (json.dumps(receipt, sort_keys=True, indent=1) + '\n').encode('utf-8')
    if product:
        with open(os.path.join(product, shell['receipt_name']), 'xb') as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
    emit({'kind': 'supervisor_exit', 'status': receipt['status'], 'stop_reason': STOP['reason'],
          'worker_exit': state['worker_exit'], 'receipt_sha256': hashlib.sha256(data).hexdigest(),
          'receipt': receipt if not product else None})
    return 0 if ok else 1


if __name__ == '__main__':
    try:
        code = main(sys.argv)
    except BaseException as exc:  # fail closed: report, then PID 1 exits and the namespace dies
        emit({'kind': 'supervisor_error', 'error': '%s: %s' % (type(exc).__name__, exc)})
        code = 2
    raise SystemExit(code)
