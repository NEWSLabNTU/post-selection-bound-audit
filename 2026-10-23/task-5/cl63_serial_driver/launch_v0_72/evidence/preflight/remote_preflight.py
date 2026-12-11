"""CL v0.72 read-only preflight, server side (stdin to python -B -I -S -; the runner prepends PAYLOAD_B64).
Stdlib only.  Writes nothing anywhere; sends no signal; one JSON line per observation on stdout.
  1. nvidia-smi first; identity; loginctl show-user.
  2. production ledger: read-only RPC 'status' through the scheduler socket (the view the driver uses).
  3. isolation ledgers (v0.60 search rule): /proc scan for any process referencing them, then each opened with
     mode=ro&immutable=1 only; ACTIVE+HELD sums; -wal/-shm sizes recorded (immutable ignores the WAL).
  4. fresh free (statvfs) for the four-gate dry run.
  5. paths that must not exist (20 product dirs, the CL72 code and control dirs).
  6. bound input files: existence, size, SHA-256 (stat before/after); the 18 sample file_list.pkl are hashed here.
  7. the 2,915 dev allow-list files: existence and SHA-256 only."""
import base64
import hashlib
import json
import os
import socket
import sqlite3
import subprocess
import sys
import time

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)
P = PAYLOAD['project_root']


def emit(kind, **kw):
    sys.stdout.write(json.dumps({'kind': kind, 't_ns': time.time_ns(), **kw}, sort_keys=True, default=str) + '\n')
    sys.stdout.flush()


def run(cmd, timeout=120):
    try:
        cp = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        return {'cmd': cmd, 'returncode': cp.returncode, 'stdout': cp.stdout[-20000:], 'stderr': cp.stderr[-4000:]}
    except Exception as exc:
        return {'cmd': cmd, 'error': repr(exc)}


def stat_tuple(path):
    try:
        s = os.stat(path)
        return [s.st_ino, s.st_size, s.st_mtime_ns]
    except OSError:
        return None


def sha_stat(path):
    out = {'path': path, 'exists': os.path.lexists(path)}
    try:
        if not os.path.isfile(path) or os.path.islink(path):
            out['is_regular_file'] = False
            return out
        out['is_regular_file'] = True
        before = stat_tuple(path)
        h = hashlib.sha256()
        with open(path, 'rb') as handle:
            for block in iter(lambda: handle.read(4 << 20), b''):
                h.update(block)
        out.update(size=before[1], sha256=h.hexdigest(), stable=before == stat_tuple(path))
    except Exception as exc:
        out['error'] = repr(exc)
    return out


def rpc(endpoint, op):
    kind = endpoint['kind']
    sock = socket.socket(socket.AF_UNIX if kind == 'unix' else socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(60)
    try:
        sock.connect(endpoint['path'] if kind == 'unix' else (endpoint.get('host', '127.0.0.1'), int(endpoint['port'])))
        sock.sendall((json.dumps({'op': op}) + '\n').encode('utf-8'))
        with sock.makefile('rb') as handle:
            return json.loads(handle.readline(64 * 1024 * 1024).decode('utf-8'))
    finally:
        sock.close()


def proc_refs(paths):
    """Processes (readable to this user) holding any of `paths` open or as cwd; None if /proc is unavailable."""
    if not os.path.isdir('/proc'):
        return None
    wanted, found = set(paths), []
    for entry in os.listdir('/proc'):
        if not entry.isdigit():
            continue
        try:
            fds = os.listdir('/proc/%s/fd' % entry)
        except OSError:
            continue
        for fd in fds:
            try:
                target = os.readlink('/proc/%s/fd/%s' % (entry, fd))
            except OSError:
                continue
            if target.endswith(' (deleted)'):
                target = target[:-10]
            if target in wanted:
                found.append({'pid': int(entry), 'path': target})
    return found


def isolation_ledger(db):
    side = {s: stat_tuple(db + s) for s in ('', '-wal', '-shm', '-journal')}
    out = {'path': db, 'stat_before': side, 'open': 'mode=ro&immutable=1'}
    try:
        con = sqlite3.connect('file:' + db + '?mode=ro&immutable=1', uri=True, isolation_level=None)
        try:
            tables = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")]
            out['tables'] = sorted(tables)
            if 'reservations' in tables:
                out['active_held_reserved_sum'] = con.execute(
                    "SELECT COALESCE(SUM(reserved_bytes),0) FROM reservations WHERE state IN ('ACTIVE','HELD')").fetchone()[0]
                out['active_held_unwritten_sum'] = con.execute(
                    "SELECT COALESCE(SUM(MAX(reserved_bytes-actual_written_bytes,0)),0) FROM reservations "
                    "WHERE state IN ('ACTIVE','HELD')").fetchone()[0]
                out['non_terminal'] = [dict(zip(('token', 'task_id', 'stage', 'state', 'reserved_bytes', 'actual_written_bytes'), r))
                                       for r in con.execute("SELECT token, task_id, stage, state, reserved_bytes, "
                                                            "actual_written_bytes FROM reservations "
                                                            "WHERE state IN ('ACTIVE','HELD')")]
        finally:
            con.close()
    except Exception as exc:
        out['error'] = repr(exc)
    out['stat_after'] = {s: stat_tuple(db + s) for s in ('', '-wal', '-shm', '-journal')}
    return out


def main():
    emit('nvidia_smi', **run(['nvidia-smi']))
    user = (run(['id', '-un']).get('stdout') or '').strip() or None
    emit('identity', user=user, uid=os.getuid() if hasattr(os, 'getuid') else None, python=sys.executable,
         version=sys.version, host=run(['hostname']).get('stdout', '').strip())
    show = run(['loginctl', 'show-user', user]) if user else {'error': 'no user'}
    lines = (show.get('stdout') or '').splitlines()
    emit('loginctl', returncode=show.get('returncode'), fields=[l for l in lines if not l.startswith('Sessions=')],
         session_count=len(next((l for l in lines if l.startswith('Sessions=')), 'Sessions=').split('=', 1)[1].split()),
         user_manager=run(['systemctl', '--user', 'is-system-running']).get('stdout', '').strip())

    cfg_path = PAYLOAD['ledger_config']
    emit('ledger_config', **sha_stat(cfg_path))
    try:
        endpoint = json.load(open(cfg_path, encoding='utf-8'))['endpoint']
        resp = rpc(endpoint, 'status')
        emit('ledger_status', ok=resp.get('ok'), status=resp.get('result'), error=resp.get('error'))
    except Exception as exc:
        emit('ledger_status', ok=False, error=repr(exc))

    iso = PAYLOAD['isolation_root']
    found = []
    for root, dirs, files in os.walk(iso):
        depth = root[len(iso):].count('/')
        dirs[:] = sorted(d for d in dirs if d not in ('scenarios',) and depth < 6)
        found += [os.path.join(root, n) for n in sorted(files) if n.endswith(('.sqlite3', '.sqlite'))]
    found.sort()
    refs = proc_refs([db + s for db in found for s in ('', '-wal', '-shm', '-journal')])
    emit('isolation_ledger_files', root=iso, count=len(found), files=found, proc_refs=refs)
    held = {r['path'] for r in (refs or [])}
    for db in found:
        if refs is None or held & {db + s for s in ('', '-wal', '-shm', '-journal')}:
            emit('isolation_ledger', path=db, open='NOT_OPENED_ACTIVE_REFERENCE_OR_PROC_UNAVAILABLE')
        else:
            emit('isolation_ledger', **isolation_ledger(db))

    if hasattr(os, 'statvfs'):  # the driver's free_bytes(): statvfs f_bavail * f_frsize
        v = os.statvfs(P)
        emit('free_bytes', path=P, source='statvfs', f_bavail_x_f_frsize=v.f_bavail * v.f_frsize,
             f_bfree_x_f_frsize=v.f_bfree * v.f_frsize)
    else:  # local rehearsal host only
        import shutil
        emit('free_bytes', path=P, source='shutil.disk_usage (no statvfs)', f_bavail_x_f_frsize=shutil.disk_usage(P).free)
    for path in PAYLOAD['must_not_exist']:
        emit('absent_check', path=path, exists=os.path.lexists(path))

    for item in PAYLOAD['files']:
        emit('file', label=item['label'], expected_sha256=item.get('sha256'), **sha_stat(item['path']))
    t0 = time.time()
    for i, row in enumerate(PAYLOAD['dev_files']):
        r = sha_stat(row['path'])
        emit('dev_file', i=i, exists=r['exists'], size=r.get('size'), sha256=r.get('sha256'), stable=r.get('stable'),
             error=r.get('error'))
    emit('dev_files_done', count=len(PAYLOAD['dev_files']), seconds=round(time.time() - t0, 1))
    emit('done')


if __name__ == '__main__':  # `python -` runs as __main__
    main()
