"""CL v0.75 stage B-3, server side (stdin to python -B -I -S -; the runner prepends PAYLOAD_B64).  One SSH.
  1. nvidia-smi first; identity; server clock (CST).
  2. Preflight, read-only (PROMPT_CL_v0_75_stage_B2_B3.md B-3 item 2): the code dir holds exactly the 11 code files
     and inputs/ with its 4 files of the stage B PAYLOAD_MANIFEST (each regular, mode 0444, SHA equal; no other
     entry, __pycache__ included); the control dir holds only serial_config_v4.json (SHA equal, mode 0444) -- so no
     acceptance/.  Any failure -> exit 3, nothing launched, nothing created.
  3. accept_residual of batch 8 with the stage B arguments, no --ruling.  Started like the stage B design (the child
     the driver's launch-accept would start: serial_driver.py accept-residual, start_new_session, stdin /dev/null,
     close_fds, cwd = control dir), except that its stdout/stderr go to acceptance/<token>/run-launcher-<ns>/ -- the
     driver's launch-accept would put them in the control-dir root, outside the B-3 write scope.  This script waits for
     the child itself (blocking wait, heartbeat lines every 60 s; no polling).  If the SSH ends early the child goes
     on in its own session.
  4. After exit: every control-dir file (SHA, size, mode; content packed up to 32 MB), the write-scope check (new
     control-dir entries only acceptance/, acceptance/<token>/, acceptance/<token>/run-*, acceptance/ACCEPTANCE_<token>.json;
     code dir and product dir listings unchanged), the token's ledger row by RPC `status` (the only op this script can
     send), the product listing (stat only).
The product dir is never opened for writing; the ledger is never written."""
import base64
import hashlib
import json
import os
import socket
import stat
import subprocess
import sys
import threading
import time
import zlib

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)
LOCK = threading.Lock()


def emit(kind, **kw):
    line = json.dumps({'kind': kind, 't_ns': time.time_ns(), **kw}, sort_keys=True, default=str) + '\n'
    with LOCK:
        sys.stdout.write(line)
        sys.stdout.flush()


def run(cmd, timeout=120):
    try:
        cp = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        return {'cmd': cmd, 'returncode': cp.returncode, 'stdout': cp.stdout[-20000:], 'stderr': cp.stderr[-4000:]}
    except Exception as exc:
        return {'cmd': cmd, 'error': repr(exc)}


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(8 << 20), b''):
            h.update(block)
    return h.hexdigest()


def pack(data):
    return {'zlib_b64': base64.b64encode(zlib.compress(data, 9)).decode('ascii'), 'raw_bytes': len(data),
            'sha256': hashlib.sha256(data).hexdigest()}


def listing(root, with_sha=True):
    """Every entry under root (root itself excluded): kind, size, mode, mtime_ns, SHA for regular files."""
    out = {}
    for base, dirs, names in os.walk(root):
        dirs.sort()
        for n in sorted(dirs) + sorted(names):
            p = os.path.join(base, n)
            st = os.lstat(p)
            rel = os.path.relpath(p, root)
            kind = 'f' if stat.S_ISREG(st.st_mode) else 'd' if stat.S_ISDIR(st.st_mode) else 'l' if stat.S_ISLNK(st.st_mode) else 'o'
            rec = {'kind': kind, 'size': st.st_size, 'mode': oct(st.st_mode), 'mtime_ns': st.st_mtime_ns}
            if kind == 'f' and with_sha:
                rec['sha256'] = sha_file(p)
            out[rel] = rec
    return out


def preflight():
    code, control = PAYLOAD['code_dir'], PAYLOAD['control_dir']
    problems = []
    want = {**PAYLOAD['code_files'], **{'inputs/' + n: s for n, s in PAYLOAD['inputs'].items()}}
    for label, root in (('code dir', code), ('control dir', control)):
        if not os.path.lexists(root) or os.path.islink(root) or not os.path.isdir(root):
            problems.append('%s %s missing, a symlink or not a directory' % (label, root))
    if problems:
        return problems, None, None
    code_list = listing(code)
    files = {k: v for k, v in code_list.items() if v['kind'] != 'd'}
    dirs = {k for k, v in code_list.items() if v['kind'] == 'd'}
    if dirs != {'inputs'}:
        problems.append('code dir directories %s, want exactly [inputs]' % sorted(dirs))
    if set(files) != set(want):
        problems.append('code dir entries differ: extra %s, missing %s' % (sorted(set(files) - set(want)), sorted(set(want) - set(files))))
    if len(files) != 15:
        problems.append('code dir holds %d files, want 15' % len(files))
    for rel, digest in sorted(want.items()):
        rec = files.get(rel)
        if rec is None:
            continue
        if rec['kind'] != 'f':
            problems.append('%s is not a regular file (%s)' % (rel, rec['kind']))
        elif rec['mode'] != '0o100444':
            problems.append('%s mode %s, want 0o100444' % (rel, rec['mode']))
        elif rec['sha256'] != digest:
            problems.append('%s SHA %s differs from the stage B manifest %s' % (rel, rec['sha256'], digest))
    control_list = listing(control)
    name = PAYLOAD['config']['name']
    if set(control_list) != {name}:
        problems.append('control dir entries %s, want exactly [%s]' % (sorted(control_list), name))
    rec = control_list.get(name)
    if rec is None or rec['kind'] != 'f':
        problems.append('%s missing or not a regular file' % name)
    else:
        if rec['mode'] != '0o100444':
            problems.append('%s mode %s, want 0o100444' % (name, rec['mode']))
        if rec['sha256'] != PAYLOAD['config']['sha256']:
            problems.append('%s SHA %s differs from %s' % (name, rec['sha256'], PAYLOAD['config']['sha256']))
    return problems, code_list, control_list


def status_rpc(endpoint):
    """RPC `status` only (the op is fixed here)."""
    kind = endpoint['kind']
    sock = socket.socket(socket.AF_UNIX if kind == 'unix' else socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(60)
    try:
        sock.connect(endpoint['path'] if kind == 'unix' else (endpoint.get('host', '127.0.0.1'), int(endpoint['port'])))
        sock.sendall((json.dumps({'op': 'status'}, sort_keys=True) + '\n').encode('utf-8'))
        with sock.makefile('rb') as handle:
            return json.loads(handle.readline(64 * 1024 * 1024).decode('utf-8'))
    finally:
        sock.close()


def product_stat(out):
    if not os.path.isdir(out):
        return None
    return {n: {'size': os.lstat(os.path.join(out, n)).st_size, 'mode': oct(os.lstat(os.path.join(out, n)).st_mode),
                'mtime_ns': os.lstat(os.path.join(out, n)).st_mtime_ns} for n in sorted(os.listdir(out))}


def allowed_new(rel, token):
    parts = rel.split(os.sep)
    if parts[0] != 'acceptance':
        return False
    if len(parts) == 1:
        return True                                             # acceptance/
    if len(parts) == 2:
        return parts[1] in (token, 'ACCEPTANCE_%s.json' % token)  # acceptance/<token>/, the record
    return parts[1] == token and parts[2].startswith('run-')     # acceptance/<token>/run-*/...


def main():
    emit('nvidia_smi', **run(['nvidia-smi']))
    user = (run(['id', '-un']).get('stdout') or '').strip() or None
    emit('identity', user=user, python=sys.executable, python_version=sys.version, host=run(['hostname']).get('stdout', '').strip())
    emit('server_clock', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip())
    a = PAYLOAD['accept']
    code, control = PAYLOAD['code_dir'], PAYLOAD['control_dir']
    problems, code_before, control_before = preflight()
    product_before = product_stat(a['output_root'])
    emit('preflight', ok=not problems, problems=problems, code_dir=code, code_listing=code_before, control_dir=control,
         control_listing=control_before, product_listing_before=product_before)
    if problems:
        emit('done', acceptance='NOT_RUN', reason='preflight')
        sys.exit(3)

    cfg_path = os.path.join(control, PAYLOAD['config']['name'])
    argv = [PAYLOAD['python'], '-B', '-I', os.path.join(code, 'serial_driver.py'), 'accept-residual', cfg_path,
            PAYLOAD['config']['sha256'], a['batch_id'], a['token'], a['output_root'], a['tree_state'], a['manifest_sha256']]
    logdir = os.path.join(control, 'acceptance', a['token'], 'run-launcher-%d' % time.time_ns())
    os.makedirs(logdir)
    out = open(os.path.join(logdir, 'driver.stdout.log'), 'xb')
    err = open(os.path.join(logdir, 'driver.stderr.log'), 'xb')
    try:
        child = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out, stderr=err, cwd=control,
                                 start_new_session=True, close_fds=True)
    finally:
        out.close()
        err.close()
    try:
        raw = open('/proc/%d/stat' % child.pid).read()
        rest = raw[raw.rfind(')') + 2:].split()
        seen = {'state': rest[0], 'ppid': int(rest[1]), 'sid': int(rest[3]), 'start_ticks': int(rest[19])}
    except (OSError, ValueError, IndexError):
        seen = None
    emit('accept_started', pid=child.pid, argv=argv, logdir=logdir, stat=seen,
         own_session=bool(seen) and seen['sid'] == child.pid, parent_pid=os.getpid())

    t0 = time.time()
    stop = threading.Event()

    def beat():
        while not stop.wait(60):
            try:
                emit('heartbeat', elapsed_seconds=round(time.time() - t0))
            except Exception:
                return
    threading.Thread(target=beat, daemon=True).start()
    try:
        rc = child.wait(timeout=PAYLOAD['wait_seconds'])
    except subprocess.TimeoutExpired:
        stop.set()
        emit('wait_timeout', seconds=round(time.time() - t0), note='the acceptance keeps running in its own session')
        emit('done', acceptance='STILL_RUNNING')
        sys.exit(4)
    stop.set()
    emit('accept_exited', returncode=rc, elapsed_seconds=round(time.time() - t0))

    collected = []
    control_after = listing(control)
    for rel, rec in sorted(control_after.items()):
        if rec['kind'] != 'f':
            continue
        p = os.path.join(control, rel)
        item = {'path': p, 'size': rec['size'], 'mode': rec['mode'], 'sha256': rec['sha256']}
        if rec['size'] <= 32 << 20:
            item['content'] = pack(open(p, 'rb').read())
        collected.append(item)
    emit('control_files', files=collected)
    new = sorted(set(control_after) - set(control_before))
    changed = sorted(k for k in control_before if control_after.get(k) != control_before[k])
    code_after = listing(code)
    product_after = product_stat(a['output_root'])
    emit('write_scope', new_control_entries=new, outside_scope=[k for k in new if not allowed_new(k, a['token'])],
         changed_preexisting_control_entries=changed, code_dir_unchanged=code_after == code_before,
         product_listing_unchanged=product_after == product_before, product_listing_after=product_after,
         ok=not [k for k in new if not allowed_new(k, a['token'])] and not changed and code_after == code_before
         and product_after == product_before)
    try:
        cfg = json.load(open(cfg_path, encoding='utf-8'))
        resp = status_rpc(cfg['endpoint'])
        res = (resp.get('result') or {}).get('reservations') or []
        emit('ledger_after', ok=resp.get('ok'), token_rows=[r for r in res if r.get('token') == a['token']],
             non_terminal=[r for r in res if r.get('state') in ('ACTIVE', 'HELD')])
    except Exception as exc:
        emit('ledger_after', ok=False, error=repr(exc))
    record = os.path.join(control, 'acceptance', 'ACCEPTANCE_%s.json' % a['token'])
    emit('server_clock_end', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip())
    emit('done', acceptance='FINISHED', driver_returncode=rc, acceptance_record=os.path.isfile(record))
    sys.exit(0 if rc == 0 and os.path.isfile(record) else 1)


if __name__ == '__main__':  # `python -` runs as __main__
    main()
