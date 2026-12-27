"""CL449 blind-fit supervisor (standard library only).

usage: python -I -B cl449/supervisor.py BINDING RUN_ROOT LAUNCH_ID SYSTEM

Order (CL449 final review findings 1-4; supplement 02):
  1. fds 0-2 on /dev/null, core limit 0, umask 077.  Create RUN_ROOT/public/LAUNCH_ID (the attempt marker; a fresh name,
     else exit 2 without writing anything).
  2. Read the binding ONCE.  Validate it (schema, system, slot parameters; real mode: the canonical run root and every fixed
     identity of cl449.realbind) before any input path is followed.  The same bytes go to the worker through an unnamed
     inherited descriptor; nothing reopens the path.
  3. Measure the code identity; it is emitted only when it equals the binding's code table (else REFUSED, digest null).
  4. Take the system lock (RUN_ROOT/private/lock_s<SYSTEM>, flock, non-blocking) on one open file description that the
     worker inherits: whichever process survives keeps the exclusion until the receipt decision is durable.
  5. Recovery under the lock: a committed SUCCESS receipt of this system is final (REFUSED, even if its artifact is
     missing). An indeterminate receipt or a pre-existing work or seal path stops the launch (REFUSED).
     Preserve residues without reading them.
  6. Hash the six bound input files; a digest is emitted only when it equals the bound value (else REFUSED, null).
  7. Start the worker (clean environment, stdio /dev/null, inherited: record pipe, lock, binding snapshot) and read one
     fixed-size record.  Kill it (own child) at launch + max_runtime_s.
  8. Publication only at a bound slot  t_k = launch + publish_delay_s + k * publish_period_s : SUCCESS at the slot the worker
     linked its handoff in; FAILED at the first slot not earlier than the worker's end.  REFUSED (no truth reader was ever
     constructed) is published at once.
  9. Commit of SUCCESS: SEAL.json into the private pending directory (unnamed file, permission removed, then linked);
     the receipt as an unnamed file linked to public/LAUNCH_ID/RECEIPT.json (the commit point; no temporary name exists);
     then pending -> sealed/s<SYSTEM> and mode 000. On failure leave the current work directory untouched.
"""
import os
import sys


def _devnull_stdio():
    fd = os.open(os.devnull, os.O_RDWR)
    for k in (0, 1, 2):
        os.dup2(fd, k)
    if fd > 2:
        os.close(fd)


if __name__ == '__main__':
    _devnull_stdio()

import hashlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import re  # noqa: E402
import resource  # noqa: E402
import select  # noqa: E402
import shutil  # noqa: E402
import signal  # noqa: E402
import subprocess  # noqa: E402
import time  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from cl449 import codefiles, realbind, receipt, wire  # noqa: E402

LAUNCH = re.compile(r'[A-Za-z0-9_-]{1,40}\Z')
INPUT_FILES = (('features_dir', 'MANIFEST.json', 'features_manifest_sha256'), ('folds_csv', None, 'folds_csv_sha256'),
               ('ledger_dir', 'HEADER.json', 'ledger_header_sha256'), ('ledger_dir', 'INDEX.json', 'ledger_index_sha256'),
               ('cache_dir', 'INDEX.json', 'cache_index_sha256'), ('eval_window_list', None, 'eval_window_list_sha256'))
SUPERVISOR_FIXTURES = ('pause_before_commit', 'kill_supervisor_before_receipt', 'kill_supervisor_after_receipt')


class Refused(Exception):
    pass


def _sha(path):
    try:
        return codefiles.sha256_file(path)
    except Exception:
        return None


def _sleep_until(t):
    while True:
        d = t - time.time()
        if d <= 0:
            return
        time.sleep(min(d, 30.0))


def _fsync_dir(path):
    """Best effort: a write-only (0300) directory cannot be opened for fsync; the file data is fsynced before naming."""
    try:
        fd = os.open(path, os.O_RDONLY)
    except PermissionError:
        return
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def _link_unnamed(dirpath, name, data, mode):
    """Write data into an unnamed file of dirpath, set its final mode, then give it its name (no temporary name)."""
    fd = os.open(dirpath, os.O_TMPFILE | os.O_WRONLY, 0o600)
    try:
        view = memoryview(data)
        while view:
            n = os.write(fd, view)
            view = view[n:]
        os.fsync(fd)
        os.fchmod(fd, mode)
        dfd = os.open(dirpath, os.O_PATH | os.O_DIRECTORY)   # O_PATH: works on write-only (0300) directories
        try:                                                  # dst_dir_fd makes Python call linkat(AT_SYMLINK_FOLLOW)
            os.link('/proc/self/fd/%d' % fd, name, dst_dir_fd=dfd, follow_symlinks=True)
        finally:
            os.close(dfd)
    finally:
        os.close(fd)
    _fsync_dir(dirpath)


def _receipts(run_root, system):
    """('success' | 'indeterminate' | 'none') for this system's committed receipts in RUN_ROOT/public."""
    pub = os.path.join(run_root, 'public')
    state = 'none'
    for d in sorted(os.listdir(pub)):
        p = os.path.join(pub, d, 'RECEIPT.json')
        if not os.path.lexists(p):
            continue
        try:
            with open(p, 'rb') as f:
                r = json.loads(f.read().decode('ascii'))
            ok = (r.get('schema') == receipt.SCHEMA and r.get('status') in receipt.STATUS and type(r.get('system')) is int)
        except Exception:
            ok = False
        if not ok:
            return 'indeterminate'
        if r['system'] == system and r['status'] == 'SUCCESS':
            state = 'success'
    return state


def _slot(t0, delay, period, k):
    return t0 + delay + k * period


def _first_slot_not_before(t0, delay, period, t):
    if t <= t0 + delay:
        return 0
    return int(math.ceil((t - t0 - delay) / float(period)))


def _validate(b, run_root, system):
    if b.get('schema') != 'cl449-blindfit-binding-v1' or int(b['system']) != system:
        return False
    if b['mode'] not in ('standin', 'real'):
        return False
    if int(b['publish_delay_s']) < 0 or int(b['publish_period_s']) <= 0 or int(b['max_runtime_s']) <= 0:
        return False
    if b['mode'] == 'real':
        return realbind.real_binding_ok(b, run_root)
    fx = b.get('fixture')
    return b['labels']['kind'] == 'standin' and (fx is None or type(fx) is str)


def _worker_env(b, run_root, system):
    rt = b['runtime']
    priv = os.path.join(run_root, 'private')
    home = os.path.join(priv, 'home_s%d' % system)
    th = str(int(rt['threads']))
    return {'PATH': '/usr/bin:/bin', 'HOME': home, 'TMPDIR': os.path.join(priv, 'tmp_s%d' % system),
            'XDG_CACHE_HOME': os.path.join(home, '.cache'), 'LANG': 'C.UTF-8', 'LC_ALL': 'C.UTF-8',
            'OMP_NUM_THREADS': th, 'MKL_NUM_THREADS': th, 'OPENBLAS_NUM_THREADS': th,
            'CUDA_VISIBLE_DEVICES': str(rt['cuda_visible_devices']),
            'CUBLAS_WORKSPACE_CONFIG': str(rt['cublas_workspace_config']), 'CUDA_CACHE_DISABLE': '1',
            'PYTHONHASHSEED': '0'}


def _strict_archive(root, system, pending):
    """Private, exclusive run tree required. No listing or file open of any result."""
    import stat
    import socket
    name='s%d'%system
    old='pending_'+name
    if pending != os.path.join(root,'private',old):
        raise ValueError('archive identity')
    walk=os.O_PATH|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC
    parent=os.open(root,walk)
    try:
        src=os.open('private',walk,dir_fd=parent)   # 0300; no read access assumed
        try:
            dst=os.open('sealed',os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC,dir_fd=parent)
            try:
                # Destination absence plus OS-enforced sole writer for both directories.
                try:os.stat(name,dir_fd=dst,follow_symlinks=False)
                except FileNotFoundError:pass
                else:raise ValueError('archive conflict')
                held=os.open(old,walk,dir_fd=src)
                try:
                    identity=os.fstat(held)
                    if not stat.S_ISDIR(identity.st_mode) or stat.S_IMODE(identity.st_mode)!=0o300:
                        raise ValueError('pending identity')
                    os.rename(old,name,src_dir_fd=src,dst_dir_fd=dst)
                    def match():
                        got=os.stat(name,dir_fd=dst,follow_symlinks=False)
                        if not os.path.samestat(identity,got):
                            raise ValueError('archive identity')
                        return stat.S_IMODE(got.st_mode)
                    match()
                    os.chmod(name,0,dir_fd=dst)
                    if match()!=0 or stat.S_IMODE(os.fstat(held).st_mode)!=0:
                        raise ValueError('archive mode')
                finally:os.close(held)
                os.fsync(dst)                 # strict; a failure or close error prevents the packet
            finally:os.close(dst)
        finally:os.close(src)
    finally:os.close(parent)
    with socket.socket(fileno=61) as ch:
        ch.setblocking(False)
        payload=b'ARCHIVE_COMPLETE'
        if ch.send(payload,socket.MSG_NOSIGNAL)!=len(payload):
            raise ValueError('archive not attested')


def main(argv):
    if len(argv) != 5 or not LAUNCH.match(argv[3]) or not re.fullmatch(r'\d{8}', argv[4]):
        return 2
    os.set_inheritable(61,False)   # never pass to the worker
    binding_path, run_root, launch_id, system = argv[1], argv[2], argv[3], int(argv[4])
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    os.umask(0o077)
    t0 = int(math.ceil(time.time()))
    pub = os.path.join(run_root, 'public', launch_id)
    priv = os.path.join(run_root, 'private')
    try:
        os.makedirs(os.path.join(run_root, 'public'), exist_ok=True)
        os.mkdir(pub)
    except Exception:
        return 2
    out = {'status': 'REFUSED', 'code': None, 'bsha': None, 'ins': (None,) * len(receipt.INPUT_KEYS), 'h5': None,
           'counts': None, 'fb': None, 'nf': None, 'm': None, 'handoff': None, 'utc': t0}
    state = {'proc': None, 'committed': False}
    try:
        _run(argv, binding_path, run_root, launch_id, system, t0, pub, priv, out, state)
    except Refused:
        out.update(status='REFUSED', h5=None, counts=None, fb=None, m=None, handoff=None, utc=t0)
    except Exception:
        if state['committed']:
            return receipt.STATUS['SUCCESS']   # the SUCCESS receipt is committed: it stands, nothing is deleted
        out.update(status='FAILED', h5=None, counts=None, fb=None, nf=state.get('failed_nf'), m=None, handoff=None)
        try:
            p = state['proc']
            if p is not None and p.poll() is None:
                p.kill()                       # never leave a running worker behind a FAILED receipt
                p.wait()
            if 'slots' in state:
                t0_, d_, per_ = state['slots']
                k = _first_slot_not_before(t0_, d_, per_, time.time())
                _sleep_until(_slot(t0_, d_, per_, k))
                out['utc'] = _slot(t0_, d_, per_, k)
        except Exception:
            pass
    if state['committed']:
        return receipt.STATUS[out['status']]
    try:
        data = receipt.build(launch_id, system, out['status'], out['code'], out['bsha'], out['ins'], out['h5'],
                             out['counts'], out['fb'], out['nf'], out['m'], out['handoff'], int(out['utc']))
    except Exception:
        st = 'REFUSED' if out['status'] == 'REFUSED' else 'FAILED'
        data = receipt.build(launch_id, system, st, out['code'] if st != 'REFUSED' or out['code'] else None,
                             out['bsha'], out['ins'], None, None, None, None, None, None, int(out['utc']))
        out['status'] = st
    _link_unnamed(pub, 'RECEIPT.json', data, 0o444)
    return receipt.STATUS[out['status']]


def _run(argv, binding_path, run_root, launch_id, system, t0, pub, priv, out, state):
    # ---- 2. one read of the binding; validation before any input path is followed
    try:
        with open(binding_path, 'rb') as f:
            braw = f.read()
        b = json.loads(braw.decode('utf-8'))
        ok = _validate(b, run_root, system)
    except Exception:
        ok = False
    if not ok:
        raise Refused()
    out['bsha'] = hashlib.sha256(braw).hexdigest()
    delay, period, maxrt = int(b['publish_delay_s']), int(b['publish_period_s']), int(b['max_runtime_s'])
    fixture = b.get('fixture') if b['mode'] == 'standin' else None
    # ---- 3. code identity, emitted only when it equals the bound table
    try:
        code_sha, table = codefiles.manifest(ROOT)
    except Exception:
        raise Refused()
    if table != b.get('code'):
        raise Refused()
    out['code'] = code_sha
    # ---- 4. the system lock, shared with the worker
    if not os.path.isdir(priv):
        os.makedirs(priv)
    os.chmod(priv, 0o300)
    os.makedirs(os.path.join(run_root, 'sealed'), exist_ok=True)
    import fcntl
    lock = os.open(os.path.join(priv, 'lock_s%d' % system), os.O_RDWR | os.O_CREAT, 0o600)
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        raise Refused()
    # ---- 5. recovery under the lock
    rs = _receipts(run_root, system)
    if rs != 'none':
        raise Refused()                         # committed SUCCESS is final; an indeterminate receipt stops
    pending = os.path.join(priv, 'pending_s%d' % system)
    for path in (pending, os.path.join(priv, 'staging_s%d' % system), os.path.join(run_root, 'sealed', 's%d' % system),
                 os.path.join(priv, 'home_s%d' % system), os.path.join(priv, 'tmp_s%d' % system)):
        if os.path.lexists(path):
            raise Refused()
    for d in (pending, os.path.join(priv, 'home_s%d' % system), os.path.join(priv, 'tmp_s%d' % system)):
        os.mkdir(d, 0o700)
    os.chmod(pending, 0o300)                    # the worker links into it by its fixed name; it cannot be listed
    # ---- 6. bound input identities, emitted only when verified
    ins = []
    for key, name, bkey in INPUT_FILES:
        p = b['inputs'][key]
        got = _sha(p if name is None else os.path.join(p, name))
        ins.append(got if (got is not None and got == b['inputs'][bkey]) else None)
    out['ins'] = tuple(ins)
    if any(x is None for x in ins):
        raise Refused()
    # ---- 7. the worker
    bfd = os.open(priv, os.O_TMPFILE | os.O_RDWR, 0o600)
    os.write(bfd, braw)
    os.fchmod(bfd, 0)
    r, w = os.pipe()
    state['slots'] = (t0, delay, period)
    cmd = [sys.executable, '-I', '-B', os.path.join(HERE, 'worker.py'), run_root, launch_id, str(system), str(w),
           str(bfd), str(lock), out['bsha'], str(t0), str(delay), str(period)]
    proc = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                            pass_fds=(w, bfd, lock), close_fds=True, env=_worker_env(b, run_root, system), cwd=priv)
    state['proc'] = proc
    os.close(w)
    os.close(bfd)
    data, killed, hard = b'', False, t0 + maxrt
    while True:
        left = hard - time.time()
        if left <= 0 and not killed:
            proc.kill()                         # own child only, after the bound maximum runtime
            killed = True
        rd, _, _ = select.select([r], [], [], max(0.0, min(left, 30.0)) if not killed else 30.0)
        if rd:
            chunk = os.read(r, 4096)
            if not chunk:
                break
            data += chunk
            if len(data) > wire.SIZE and not killed:
                proc.kill()
                killed = True
    os.close(r)
    rc = proc.wait()
    t_end = time.time()
    rec = wire.unpack(data, system) if (rc in (0, 2, 3) and not killed) else None
    if rec is not None and receipt.STATUS[rec['status']] != rc:
        rec = None
    if rec is not None and rec['status'] == 'SUCCESS':
        if not (_slot(t0, delay, period, rec['slot']) <= t_end and os.path.lexists(os.path.join(pending, 'HANDOFF.bin'))):
            rec = None
    if rec is not None and rec['status'] == 'REFUSED':
        out.update(status='REFUSED', nf=rec['nonfinite'], utc=t0)
        return
    if fixture == 'pause_before_commit':
        time.sleep(25)                          # stand-in only: the interval between child exit and publication
    if rec is None or rec['status'] == 'FAILED':
        # The current pending directory is ours. Use only the validated worker record.
        state['failed_nf'] = rec['nonfinite'] if rec is not None else None
        k = _first_slot_not_before(t0, delay, period, t_end)
        _sleep_until(_slot(t0, delay, period, k))
        out.update(status='FAILED', nf=state['failed_nf'], utc=_slot(t0, delay, period, k))
        return
    # ---- 9. commit of SUCCESS at the worker's slot
    t_slot = _slot(t0, delay, period, rec['slot'])
    seal_rec = json.dumps({'schema': 'cl449-seal-v1', 'handoff_sha256': rec['handoff'], 'entry_version': receipt.ENTRY_VERSION,
                           'launch_id': launch_id, 'system': system,
                           'sealed_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t_slot))},
                          sort_keys=True, separators=(',', ':')).encode('ascii') + b'\n'
    _link_unnamed(pending, 'SEAL.json', seal_rec, 0)
    out.update(status='SUCCESS', counts=rec['counts'], fb=rec['fallbacks'], nf=0, m=rec['m'], handoff=rec['handoff'],
               h5=rec['h5'], utc=t_slot)
    data = receipt.build(launch_id, system, 'SUCCESS', out['code'], out['bsha'], out['ins'], out['h5'], out['counts'],
                         out['fb'], 0, out['m'], out['handoff'], t_slot)
    if fixture == 'kill_supervisor_before_receipt':
        os.kill(os.getpid(), signal.SIGKILL)
    _link_unnamed(pub, 'RECEIPT.json', data, 0o444)    # commit point
    state['committed'] = True
    if fixture == 'kill_supervisor_after_receipt':
        os.kill(os.getpid(), signal.SIGKILL)
    _strict_archive(run_root,system,pending)


if __name__ == '__main__':
    try:
        code = main(sys.argv)
    except BaseException:
        code = 3
    os._exit(code)
