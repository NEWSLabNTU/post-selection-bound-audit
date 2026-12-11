"""Linux-only candidate primitives. No calls on import. Tests inject syscall mocks."""
import ctypes
import errno
import hashlib
import json
import os
from pathlib import Path
import selectors
import signal
import stat
import sys
import time

from contract import TMP_SIZE, SHM_SIZE, THREAD_ENV, check_affinity, profile
from protocol import ALLOWED, FILE_LIMIT, LINE_LIMIT, frames, encode, failure_files, DIAGNOSTIC_SCHEMA

# x86_64 only, checked before these numbers are used. Read/execute are not handled.
WRITE_MASK = sum(1 << n for n in (1,4,5,6,7,8,9,10,11,12,13,14))
REFER = 1 << 13
TRUNCATE = 1 << 14
WRITE_FILE = 1 << 1


def error_record(exc, stage):
    """Bounded diagnostics only: no locals, source lines, environment or data dump."""
    def bounded(value, size):
        raw = str(value).encode('utf-8', errors='replace')
        return raw[:size].decode('utf-8', errors='ignore'), len(raw) > size
    message, message_cut = bounded(repr(exc), 4096)
    # Walk only the last 32 frames; do not load source or capture local variables.
    rows = []; tb = exc.__traceback__; count = 0
    while tb is not None:
        rows.append({'file': tb.tb_frame.f_code.co_filename,
                     'line': tb.tb_lineno, 'function': tb.tb_frame.f_code.co_name})
        if len(rows) > 32: rows.pop(0)
        count += 1; tb = tb.tb_next
    trace, trace_cut = bounded(json.dumps(rows, ensure_ascii=True), 16384)
    result = {'status': 'ERROR', 'stage': getattr(exc, '_cl52_stage', stage),
              'stage_chain': getattr(exc, '_cl52_stages', [stage]),
              'error_type': type(exc).__name__, 'error': message,
              'traceback': trace, 'traceback_frames_seen': count,
              'diagnostic_truncated': message_cut or trace_cut or count > 32,
              'locals_captured': False}
    if isinstance(exc, OSError):
        result['errno'] = exc.errno
        for name in ('filename', 'filename2'):
            value = getattr(exc, name, None)
            if value is not None:
                result[name], cut = bounded(value, 2048)
                result['diagnostic_truncated'] |= cut
    return result


def stage_call(stage, function, *args, **kwargs):
    try:
        return function(*args, **kwargs)
    except BaseException as exc:
        if not hasattr(exc, '_cl52_stage'): exc._cl52_stage = stage
        exc._cl52_stages = (getattr(exc, '_cl52_stages', []) + [stage])[-8:]
        raise


class Ruleset(ctypes.Structure):
    _fields_ = [('handled_access_fs', ctypes.c_uint64)]


class PathRule(ctypes.Structure):
    _pack_ = 1
    _fields_ = [('allowed_access', ctypes.c_uint64), ('parent_fd', ctypes.c_int32)]


def landlock(paths, api=None):
    if os.uname().machine != 'x86_64': raise RuntimeError('bound syscall architecture differs')
    api = api or ctypes.CDLL(None, use_errno=True)
    api.syscall.restype = ctypes.c_long
    abi = api.syscall(444, ctypes.c_void_p(0), 0, 1)
    if abi < 3: raise RuntimeError('Landlock ABI >=3 including REFER/TRUNCATE required')
    attr = Ruleset(WRITE_MASK)
    fd = api.syscall(444, ctypes.byref(attr), ctypes.sizeof(attr), 0)
    if fd < 0: raise OSError(ctypes.get_errno(), 'landlock_create_ruleset')
    try:
        for path in paths:
            pfd = os.open(path, os.O_PATH | os.O_CLOEXEC | os.O_NOFOLLOW)
            try:
                rule = PathRule(WRITE_MASK, pfd)
                if api.syscall(445, fd, 1, ctypes.byref(rule), 0) != 0:
                    raise OSError(ctypes.get_errno(), 'landlock_add_rule')
            finally: os.close(pfd)
        # Fixed leaf only. The same opened fd supplies identity and the rule.
        pfd = os.open('/dev/null', os.O_PATH | os.O_NOFOLLOW | os.O_CLOEXEC)
        try:
            info = os.fstat(pfd)
            if not stat.S_ISCHR(info.st_mode) or (os.major(info.st_rdev), os.minor(info.st_rdev)) != (1, 3):
                raise RuntimeError('/dev/null is not the required character device 1:3')
            null_identity = {'path': '/dev/null', 'st_dev': info.st_dev, 'st_ino': info.st_ino,
                             'st_mode': info.st_mode, 'st_rdev': info.st_rdev,
                             'major': 1, 'minor': 3, 'allowed_access': WRITE_FILE}
            rule = PathRule(WRITE_FILE, pfd)
            if api.syscall(445, fd, 1, ctypes.byref(rule), 0) != 0:
                raise OSError(ctypes.get_errno(), 'landlock_add_rule /dev/null')
        finally: os.close(pfd)
        if api.prctl(38, 1, 0, 0, 0) != 0: raise OSError(ctypes.get_errno(), 'no_new_privs')
        if api.syscall(446, fd, 0) != 0: raise OSError(ctypes.get_errno(), 'restrict_self')
    finally: os.close(fd)
    return {'abi': abi, 'handled_access_fs': WRITE_MASK, 'allowed_paths': paths,
            'REFER': True, 'TRUNCATE': True, 'null_leaf': null_identity,
            'metadata_ioctl_network_not_sandboxed': True}


def private_mounts(api=None):
    api = api or ctypes.CDLL(None, use_errno=True)
    calls = [(None, b'/', None, (1 << 14) | (1 << 18), None),
             (b'tmpfs', b'/tmp', b'tmpfs', 2 | 4 | 8, b'size=268435456,mode=1777'),
             (b'tmpfs', b'/dev/shm', b'tmpfs', 2 | 4 | 8, b'size=16777216,mode=1777')]
    for args in calls:
        if api.mount(*args) != 0: raise OSError(ctypes.get_errno(), 'private mount failed')
    return calls


def close_inherited():
    # Enumerate only this process' fd table, never another user's table.
    fds = [int(x.name) for x in Path('/proc/self/fd').iterdir() if x.name.isdigit()]
    closed = []
    for fd in fds:
        if fd > 2:
            try: os.close(fd); closed.append(fd)
            except OSError as exc:
                if exc.errno != errno.EBADF: raise
    return closed


def identity(pid):
    raw = Path('/proc/'+str(pid)+'/stat').read_text()
    fields = raw[raw.rindex(')')+2:].split()
    return {'pid': pid, 'state': fields[0], 'ppid': int(fields[1]),
            'pgid': int(fields[2]), 'sid': int(fields[3]), 'start_ticks': int(fields[19])}


def namespace_tasks():
    if os.getpid() != 1 or Path('/proc/self/stat').read_text().split(' ',1)[0] != '1':
        raise RuntimeError('private proc/PID1 responsibility domain not proven')
    return [identity(int(p.name)) for p in Path('/proc').iterdir()
            if p.name.isdigit() and p.name != '1']


def _pidfd_open(pid):
    """Linux v6.8 x86_64 syscall ABI; called only by verified PID1 reaping."""
    if sys.platform != 'linux' or ctypes.sizeof(ctypes.c_void_p) != 8 or os.uname().machine != 'x86_64':
        raise RuntimeError('pidfd syscall requires Linux x86_64 with 64-bit pointers')
    api = ctypes.CDLL(None, use_errno=True)
    api.syscall.restype = ctypes.c_long
    fd = api.syscall(ctypes.c_long(434), ctypes.c_int(pid), ctypes.c_uint(0))
    if fd == -1:
        error = ctypes.get_errno()
        raise OSError(error, os.strerror(error))
    if fd < 0: raise RuntimeError('pidfd_open returned an invalid file descriptor')
    return fd


def _pidfd_send_signal(fd, sig):
    """Same pidfd target; NULL siginfo and flags=0, with no PID fallback."""
    if sys.platform != 'linux' or ctypes.sizeof(ctypes.c_void_p) != 8 or os.uname().machine != 'x86_64':
        raise RuntimeError('pidfd syscall requires Linux x86_64 with 64-bit pointers')
    api = ctypes.CDLL(None, use_errno=True)
    api.syscall.restype = ctypes.c_long
    result = api.syscall(ctypes.c_long(424), ctypes.c_int(fd), ctypes.c_int(sig),
                         ctypes.c_void_p(None), ctypes.c_uint(0))
    if result == -1:
        error = ctypes.get_errno()
        raise OSError(error, os.strerror(error))
    if result != 0: raise RuntimeError('pidfd_send_signal returned an invalid result')
    return result


def reap_namespace(deadline):
    """Only visible tasks in this verified private PID namespace; never host PID scans."""
    before = namespace_tasks(); events = []
    for sig in (signal.SIGTERM, signal.SIGKILL):
        for row in namespace_tasks():
            try:
                fd = _pidfd_open(row['pid'])
                try:
                    if identity(row['pid'])['start_ticks'] != row['start_ticks']:
                        raise RuntimeError('PID identity changed during own namespace cleanup')
                    _pidfd_send_signal(fd, sig)
                    events.append({'identity': row, 'signal': int(sig)})
                finally: os.close(fd)
            except ProcessLookupError: pass
        phase_end = min(deadline, time.monotonic()+1)
        while time.monotonic() < phase_end:
            try:
                while os.waitpid(-1, os.WNOHANG)[0]: pass
            except ChildProcessError: pass
            if not namespace_tasks(): break
            time.sleep(.01)
    after = namespace_tasks()
    if after: raise RuntimeError('own namespace tasks not reaped: '+repr(after))
    return {'before': before, 'signals': events, 'after': after, 'finished_ns': time.time_ns()}


def stop_signal(signum, frame):
    raise TimeoutError('namespace deadline/signal '+str(signum))


def write_json(path, obj):
    data = json.dumps(obj, ensure_ascii=True, sort_keys=True).encode()
    if len(data) > FILE_LIMIT: raise RuntimeError('report file limit')
    with open(path, 'xb') as f: f.write(data)


def stable_reports(root):
    result = {}
    for name in ALLOWED:
        path = root / name
        if not path.exists(): continue
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
        try:
            before = os.fstat(fd)
            import stat
            if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1 or before.st_size > FILE_LIMIT:
                raise RuntimeError('report not a bounded single-link regular file')
            parts = []; size = 0
            while True:
                data = os.read(fd, 65536)
                if not data: break
                size += len(data)
                if size > FILE_LIMIT: raise RuntimeError('actual report size cap')
                parts.append(data)
            after = os.fstat(fd)
            if (before.st_dev,before.st_ino,before.st_size,before.st_mtime_ns,before.st_ctime_ns) != (
                    after.st_dev,after.st_ino,after.st_size,after.st_mtime_ns,after.st_ctime_ns):
                raise RuntimeError('report changed during stable read')
            result[name] = b''.join(parts)
        finally: os.close(fd)
    return result


def emit_reports(files, observation, seconds=5):
    # Check the final frame before emitting any bytes; a large diagnostic must
    # be carried in fixed chunked files, not silently overflow an observation.
    inventory={n:{'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()} for n,v in files.items()}
    final=encode({'kind':'final','files':inventory,'total_bytes':sum(map(len,files.values())),
                  'observation':observation})
    if len(final)-1 > LINE_LIMIT:raise ValueError('final observation line cap')
    deadline = time.monotonic()+seconds
    os.set_blocking(1, False)
    sent=False
    try:
        with selectors.DefaultSelector() as ready:
            ready.register(1, selectors.EVENT_WRITE)
            for row in frames(files, observation):
                data = encode(row)
                while data:
                    remaining = deadline-time.monotonic()
                    if remaining <= 0 or not ready.select(remaining): raise TimeoutError('report stdout blocked')
                    try:
                        count=os.write(1,data);sent=sent or count>0;data=data[count:]
                    except BlockingIOError: continue
    except BaseException as exc:
        exc.report_emission_started=sent
        raise


def emit_observation(observation):
    data=encode({'kind':'observation',**observation})
    if len(data)>32768:raise ValueError('observation cap')
    os.set_blocking(1,False)
    with selectors.DefaultSelector() as sel:
        sel.register(1,selectors.EVENT_WRITE);end=time.monotonic()+1
        while data:
            left=end-time.monotonic()
            if left<=0 or not sel.select(left):raise TimeoutError('observation output blocked')
            try:data=data[os.write(1,data):]
            except BlockingIOError:continue


def run_namespace(bundle, case, cpu):
    import resource
    from cases import run_case
    if os.getpid() != 1: raise RuntimeError('PID1 required')
    for sig in (signal.SIGHUP,signal.SIGTERM,signal.SIGINT,signal.SIGALRM): signal.signal(sig,stop_signal)
    signal.signal(signal.SIGCHLD, lambda signum,frame: None)
    limits=profile(case)
    signal.alarm(limits['namespace_seconds'])
    start = time.time_ns(); worker = None; outcome = {'status': 'NOT_RUN'}; cleanup = None
    check_affinity(sorted(os.sched_getaffinity(0)), cpu)
    private_mounts()
    closed = close_inherited()
    os.environ.update(THREAD_ENV)
    for k in ('HOME','TMPDIR','TMP','TEMP','XDG_CACHE_HOME','MPLCONFIGDIR','NUMBA_CACHE_DIR'):
        os.environ[k] = '/tmp/runtime'
    os.environ['CUDA_VISIBLE_DEVICES'] = ''; os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
    os.environ['PYTORCH_NVML_BASED_CUDA_CHECK'] = '1'
    Path('/tmp/runtime').mkdir(); root = Path('/tmp/reports'); root.mkdir()
    Path('/tmp/code').mkdir()
    # stdin contents are bound before writing, and only these fresh tmpfs files are written.
    for name, content in bundle['sources'].items():
        if '/' in name or '\\' in name or name in ('.','..'): raise ValueError('invalid code name')
        raw = content.encode()
        if hashlib.sha256(raw).hexdigest() != bundle['sha256'][name]: raise ValueError('stdin source SHA')
        with open('/tmp/code/'+name, 'xb') as f: f.write(raw)
    # Science code/config is materialized but NOT imported before restrict_self.
    science_root=Path('/tmp/code/comparison');science_root.mkdir()
    for name,content in bundle['science'].items():
        if '/' in name or '\\' in name or name in ('.','..'): raise ValueError('invalid science name')
        raw=content.encode('utf-8')
        if hashlib.sha256(raw).hexdigest()!=bundle['science_sha256'][name]: raise ValueError('science SHA')
        with (science_root/name).open('xb') as f: f.write(raw)
    os.chdir('/tmp')
    resource.setrlimit(resource.RLIMIT_FSIZE,(FILE_LIMIT,FILE_LIMIT))
    resource.setrlimit(resource.RLIMIT_AS,(16*1024**3,16*1024**3))
    guard = None; current_stage = 'OUTER_LANDLOCK';worker_identity=None;reporting_failed=False
    try:
        guard = landlock(['/tmp','/dev/shm'])
        current_stage = 'WORKER_FORK'
        worker = os.fork()
        if worker == 0:
            try:
                current_stage = 'WORKER_LOG_OPEN'
                fd = os.open(str(root/'native.log'),os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
                os.dup2(fd,1); os.dup2(fd,2); os.close(fd)
                if case=='REAL':
                    current_stage = 'SCIENCE_ENTRY_IMPORT'
                    signal.alarm(limits['worker_seconds'])
                    sys.path.insert(0,str(science_root))
                    from compare_worker import run
                    result=run(science_root,root,bundle['execution_binding'])
                else:
                    current_stage = case + '_CASE'
                    result = stage_call(current_stage, run_case, case, cpu)
                current_stage = 'WORKER_CHECKS_WRITE'
                if case != 'V8': write_json(root/'checks.json', result)
                code=0 if case!='REAL' or result.get('status')=='EXACT_MATCH_ALL' else (
                    3 if result.get('status')=='DIFFERENCES_BRANCH_3' else 1)
                os._exit(code)
            except BaseException as exc:
                try:
                    failure = error_record(exc, current_stage)
                    # Native stderr remains available if checks.json itself cannot be written.
                    os.write(2, (json.dumps(failure, ensure_ascii=True)+'\n').encode())
                    write_json(root/'checks.json', failure)
                finally: os._exit(1)
        current_stage = 'WORKER_WAIT'
        worker_identity = identity(worker)
        if case in ('V7_SUPERVISOR','V7_DISCONNECT'):
            ready_deadline=time.monotonic()+3
            while True:
                waited,status=os.waitpid(worker,os.WNOHANG)
                if waited:
                    outcome={'status':'EXITED','identity':worker_identity,'wait_status':status,
                             'exit_code':os.waitstatus_to_exitcode(status)}
                    if outcome['exit_code']!=0:raise RuntimeError('readiness worker failed')
                    break
                if time.monotonic()>ready_deadline:raise TimeoutError('controlled orphan readiness missing')
                time.sleep(.01)
            checks=json.loads((root/'checks.json').read_text())
            if checks.get('status')!='CONTROLLED_ORPHAN_CREATED':raise RuntimeError('orphan stimulus not ready')
            emit_observation({'name':'namespace_ready','case':case,'pid1':identity(1),
                'observed_ns':time.time_ns(),
                'worker':worker_identity,'checks':checks,'scope':bundle['scope_observation'],
                'landlock':guard,'affinity':sorted(os.sched_getaffinity(0)),
                'controlled_tasks':namespace_tasks()})
        if case == 'V7_SUPERVISOR':
            # Deliberately abnormal own namespace PID1; kernel tears down its tasks.
            time.sleep(1)
            emit_observation({'name':'before_self_sigkill','case':case,'pid1':identity(1),
                'observed_ns':time.time_ns(),'target_pid':1,'signal':int(signal.SIGKILL),
                'operation':'os.kill(1, SIGKILL)'})
            os.kill(1, signal.SIGKILL)
        if case == 'V7_DISCONNECT':
            # Deliberately outlast the caller's 20s transport cut, but never the 35s alarm.
            time.sleep(30)
        while outcome.get('status') != 'EXITED':
            waited, status = os.waitpid(worker, os.WNOHANG)
            if waited:
                outcome = {'status':'EXITED','identity':worker_identity,
                           'wait_status':status,'exit_code':os.waitstatus_to_exitcode(status)}
                break
            time.sleep(.01)
    except BaseException as exc:
        prior_outcome=outcome
        outcome = error_record(exc, current_stage)
        outcome['prior_worker_observation']=prior_outcome
        outcome['identity']=worker_identity
    finally:
        signal.alarm(0)
        # A second finite alarm also covers cleanup and report generation; no indefinite wait/write.
        signal.alarm(8)
        try:
            cleanup = stage_call('NAMESPACE_REAP', reap_namespace, time.monotonic()+2)
            record = {'case':case,'pid1':identity(1),'selected_cpu':cpu,
                      'affinity':sorted(os.sched_getaffinity(0)),'closed_inherited_fds':closed,
                      'landlock':guard,'worker':outcome,'cleanup':cleanup,
                      'started_ns':start,'finished_ns':time.time_ns(),
                      'scope':bundle['scope_observation'],'server_approval_is_separate':True}
            stage_call('RESULT_WRITE',write_json,root/'result.json',record)
            files = stage_call('STABLE_REPORT_READ', stable_reports, root)
            observation={'case':case,'cleanup_empty':not cleanup['after']}
        except BaseException as exc:
            reporting_failed=True
            # No further wait/fork/signal or read of possibly live writer files.
            files=failure_files('NAMESPACE_REPORT',execution_error=error_record(exc,'NAMESPACE_REPORT'),
                context={'case':case,'worker':outcome,'worker_pid':worker,'worker_identity':worker_identity,
                         'cleanup':cleanup,'cleanup_complete_observed':cleanup is not None and not cleanup['after']})
            observation={'case':case,'status':'STOPPED','schema':DIAGNOSTIC_SCHEMA,
                         'report_origin':'outer_failure_diagnostic'}
        stage_call('REPORT_EMIT', emit_reports, files, observation)
        signal.alarm(0)
    if reporting_failed:return 1
    return 0 if outcome.get('exit_code') == 0 else (
        3 if case=='REAL' and outcome.get('exit_code')==3 else 1)
