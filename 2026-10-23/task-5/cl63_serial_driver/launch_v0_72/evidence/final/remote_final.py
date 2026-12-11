"""CL v0.72 read-only final retrieval, server side (stdin to python -B -I -S -; the runner prepends PAYLOAD_B64).
Stdlib only.  Writes nothing on the server; sends no signal; one JSON line per observation on stdout.
  1. nvidia-smi first; identity; loginctl show-user.
  2. driver: /proc/<pid>/stat against the launch start_ticks; any process whose cmdline names the CL72 code/control
     dir; `systemctl --user show` of each shell scope named in the driver log (ActiveState/LoadState only).
  3. control dir: every file (stat; contents zlib+b64 when <= the small-file cap, else SHA + tail); config SHA.
  4. code dir: stat + SHA of every deployed file.
  5. product dirs touched by the run: stat of every file; contents of the small/diagnostic files; SHA of every
     file except the H5; head/tail of the large logs.
  6. production ledger: read-only RPC 'status' (the driver's view), reduced on the server to the run's tokens,
     every non-terminal record and the stage totals.
  7. fresh free (statvfs)."""
import base64
import hashlib
import json
import os
import socket
import subprocess
import sys
import time
import zlib

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)
SMALL = 8 << 20


def emit(kind, **kw):
    sys.stdout.write(json.dumps({'kind': kind, 't_ns': time.time_ns(), **kw}, sort_keys=True, default=str) + '\n')
    sys.stdout.flush()


def run(cmd, timeout=120):
    try:
        cp = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        return {'cmd': cmd, 'returncode': cp.returncode, 'stdout': cp.stdout[-20000:], 'stderr': cp.stderr[-4000:]}
    except Exception as exc:
        return {'cmd': cmd, 'error': repr(exc)}


def lstat(path):
    try:
        s = os.lstat(path)
        return {'size': s.st_size, 'allocated': getattr(s, 'st_blocks', 0) * 512, 'mode': oct(s.st_mode),
                'mtime_ns': s.st_mtime_ns, 'ino': s.st_ino}
    except OSError as exc:
        return {'error': repr(exc)}


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(4 << 20), b''):
            h.update(block)
    return h.hexdigest()


def pack(data):
    return {'zlib_b64': base64.b64encode(zlib.compress(data, 9)).decode('ascii'), 'raw_bytes': len(data),
            'sha256': hashlib.sha256(data).hexdigest()}


def head_tail(path, n=65536):
    size = os.path.getsize(path)
    with open(path, 'rb') as handle:
        head = handle.read(n)
        handle.seek(max(size - n, 0))
        tail = handle.read()
    return {'head': pack(head), 'tail': pack(tail)}


def grep_lines(path, words, cap=400):
    hits = []
    with open(path, 'rb') as handle:
        for i, line in enumerate(handle):
            low = line.lower()
            if any(w in low for w in words):
                hits.append([i + 1, line[:2000].decode('utf-8', 'replace')])
                if len(hits) >= cap:
                    break
    return hits


def file_row(path, full, skip_sha=False):
    row = {'path': path, 'stat': lstat(path)}
    if not os.path.isfile(path) or os.path.islink(path):
        return row
    try:
        size = os.path.getsize(path)
        if full and size <= SMALL:
            with open(path, 'rb') as handle:
                row['content'] = pack(handle.read())
        elif not skip_sha:
            row['sha256'] = sha_file(path)
            if size > 0 and not path.endswith('.h5'):
                row.update(head_tail(path))
        row['stat_after'] = lstat(path)
    except Exception as exc:
        row['error'] = repr(exc)
    return row


def stat_fields(pid):
    try:
        raw = open('/proc/%d/stat' % pid).read()
        rest = raw[raw.rfind(')') + 2:].split()
        return {'state': rest[0], 'ppid': int(rest[1]), 'sid': int(rest[3]), 'start_ticks': int(rest[19])}
    except (OSError, ValueError, IndexError):
        return None


def procs_naming(needles):
    found = []
    if not os.path.isdir('/proc'):
        return None
    for entry in os.listdir('/proc'):
        if not entry.isdigit():
            continue
        try:
            cmd = open('/proc/%s/cmdline' % entry, 'rb').read().replace(b'\0', b' ').decode('utf-8', 'replace')
        except OSError:
            continue
        if any(n in cmd for n in needles):
            found.append({'pid': int(entry), 'cmdline': cmd[:1000]})
    return found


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


def main():
    emit('nvidia_smi', **run(['nvidia-smi']))
    user = (run(['id', '-un']).get('stdout') or '').strip() or None
    emit('identity', user=user, python=sys.executable, host=run(['hostname']).get('stdout', '').strip())
    show = run(['loginctl', 'show-user', user]) if user else {'error': 'no user'}
    lines = (show.get('stdout') or '').splitlines()
    emit('loginctl', returncode=show.get('returncode'), fields=[l for l in lines if not l.startswith('Sessions=')],
         session_count=len(next((l for l in lines if l.startswith('Sessions=')), 'Sessions=').split('=', 1)[1].split()),
         user_manager=run(['systemctl', '--user', 'is-system-running']).get('stdout', '').strip())

    pid, ticks = PAYLOAD['driver_pid'], PAYLOAD['driver_start_ticks']
    fields = stat_fields(pid)
    emit('driver', pid=pid, stat=fields, same_process_alive=bool(fields) and fields['start_ticks'] == ticks)
    code, control = PAYLOAD['code_dir'], PAYLOAD['control_dir']
    emit('processes_naming_run_dirs', found=procs_naming([code, control]))

    files = []
    for root, dirs, names in os.walk(control):
        dirs.sort()
        files += [os.path.join(root, n) for n in sorted(names)]
    units = set()
    for path in files:
        if os.path.basename(path).startswith('driver-') and path.endswith('.stdout.log'):
            for line in open(path, 'rb').read().decode('utf-8', 'replace').splitlines():
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                if row.get('event') == 'shell_start' and row.get('unit'):
                    units.add(row['unit'])
    for unit in sorted(units):
        emit('scope_unit', unit=unit, show=run(['systemctl', '--user', 'show', unit + '.scope', '-p', 'ActiveState',
                                                '-p', 'LoadState']))
    for path in files:
        emit('control_file', **file_row(path, full=True))
    for root, dirs, names in os.walk(code):
        dirs.sort()
        for n in sorted(names):
            p = os.path.join(root, n)
            emit('code_file', path=p, stat=lstat(p), sha256=sha_file(p))

    full = set(PAYLOAD['product_full_names'])
    grep = set(PAYLOAD['product_grep_names'])
    for out in PAYLOAD['product_dirs']:
        if not os.path.lexists(out):
            emit('product_dir', path=out, exists=False)
            continue
        names = sorted(os.listdir(out))
        emit('product_dir', path=out, exists=True, stat=lstat(out), names=names)
        for n in names:
            p = os.path.join(out, n)
            emit('product_file', **file_row(p, full=n in full, skip_sha=n.endswith('.h5')))
            if n in grep and os.path.isfile(p):
                emit('product_grep', path=p, words=PAYLOAD['grep_words'],
                     hits=grep_lines(p, [w.encode() for w in PAYLOAD['grep_words']]))
    for out in PAYLOAD['must_still_be_absent']:
        emit('absent_check', path=out, exists=os.path.lexists(out))

    try:
        endpoint = json.load(open(PAYLOAD['ledger_config'], encoding='utf-8'))['endpoint']
        resp = rpc(endpoint, 'status')
        s = resp.get('result') or {}
        res = s.get('reservations') or []
        want = set(PAYLOAD['tokens'])
        emit('ledger_status', ok=resp.get('ok'), error=resp.get('error'), schema=s.get('schema'),
             current_free_bytes=s.get('current_free_bytes'), inflight_unwritten_bytes=s.get('inflight_unwritten_bytes'),
             reserve_free_bytes=s.get('reserve_free_bytes'), stages=s.get('stages'), reservation_count=len(res),
             run_tokens=[r for r in res if r.get('token') in want],
             task_records=[r for r in res if r.get('task_id') in PAYLOAD['task_ids']],
             non_terminal=[r for r in res if r.get('state') in ('ACTIVE', 'HELD')])
    except Exception as exc:
        emit('ledger_status', ok=False, error=repr(exc))
    if hasattr(os, 'statvfs'):
        v = os.statvfs(PAYLOAD['project_root'])
        emit('free_bytes', source='statvfs', f_bavail_x_f_frsize=v.f_bavail * v.f_frsize)
    emit('done')


if __name__ == '__main__':  # `python -` runs as __main__
    main()
