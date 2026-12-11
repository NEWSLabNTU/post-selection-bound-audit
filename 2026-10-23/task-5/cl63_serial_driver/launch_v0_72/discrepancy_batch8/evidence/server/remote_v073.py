"""CL v0.73 one read-only SSH, server side (stdin to python -B -I -S -; the runner prepends PAYLOAD_B64).
Writes no file on the server; sends no signal; one JSON line per observation on stdout.
  1. nvidia-smi first; identity; server clock and time zone.
  2. pre-check SHAs (supervisor, dev_filter_confirm, bound UniTraj, E writer, batch-8 manifest/mapping, the scene).
  3. the read-only shell (dev third-shell form): systemd-run --user --scope ... unshare ... supervisor.py /dev/stdin,
     plan on stdin; writable_dirs empty and no product dir, so Landlock leaves only the namespace's own tmpfs and
     /dev/null writable and the supervisor prints its receipt instead of writing it.  Worker: worker_v073 via -c.
     Then the d_parent-style exit proof (scope inactive, no cgroup member, outer PID gone).
  4. batch-8 residual product: listing (stat) and SHA-256 of 0.h5 and provenance.jsonl (bytes hashed, not parsed).
  5. production ledger: RPC 'status' (token state) and the SQLite main file opened mode=ro&immutable=1 +
     query_only for the token's reservation, artifact and event rows (WAL-only rows are not visible)."""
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
        for block in iter(lambda: handle.read(8 << 20), b''):
            h.update(block)
    return h.hexdigest()


def sha_row(label, path, expected=None):
    row = {'label': label, 'path': path, 'expected': expected, 'stat_before': lstat(path)}
    try:
        row['sha256'] = sha_file(path)
        row['match'] = None if expected is None else row['sha256'] == expected
    except Exception as exc:
        row['error'] = repr(exc)
        row['match'] = False
    row['stat_after'] = lstat(path)
    row['stable'] = row['stat_before'] == row['stat_after']
    return row


def proc_start_ticks(pid):
    try:
        raw = open('/proc/%d/stat' % pid).read()
        return int(raw[raw.rfind(')') + 2:].split()[19])
    except (OSError, ValueError, IndexError):
        return None


def scope_members(unit):
    found = []
    for entry in os.listdir('/proc'):
        if entry.isdigit():
            try:
                if ('/' + unit + '.scope') in open('/proc/%s/cgroup' % entry).read():
                    found.append(int(entry))
            except OSError:
                pass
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


def read_shell(proc, deadline):
    lines = []
    for raw in proc.stdout:
        line = raw.decode('utf-8', 'replace').rstrip('\n')
        try:
            row = json.loads(line)
        except ValueError:
            row = {'raw': line[-4000:]}
        if row.get('kind') != 'heartbeat' or len(lines) < 3:
            lines.append(row)
        if time.time() > deadline:
            break
    return lines


def main():
    emit('nvidia_smi', **run(['nvidia-smi']))
    user = (run(['id', '-un']).get('stdout') or '').strip() or None
    emit('identity', user=user, python=sys.executable, host=run(['hostname']).get('stdout', '').strip())
    try:
        tzfile = open('/etc/timezone').read().strip()
    except OSError as exc:
        tzfile = repr(exc)
    emit('server_clock', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S.%N %Z %z']).get('stdout', '').strip(),
         utc=run(['date', '-u', '+%Y-%m-%dT%H:%M:%S.%N %Z']).get('stdout', '').strip(), etc_timezone=tzfile,
         localtime_link=os.path.realpath('/etc/localtime'), tzname=list(time.tzname), timezone_s=time.timezone,
         timedatectl=run(['timedatectl', 'show']).get('stdout', '')[-2000:])

    pre = [sha_row(f['label'], f['path'], f['sha256']) for f in PAYLOAD['precheck_files']]
    emit('precheck', files=pre, all_match=all(r['match'] and r['stable'] for r in pre))
    if not all(r['match'] and r['stable'] for r in pre):
        emit('shell_skipped', reason='a pre-check SHA differs or a file changed while hashed')
    else:
        try:
            read_only_shell()
        except Exception as exc:  # reported, never retried; the inventory below still runs
            emit('shell_error', error='%s: %s' % (type(exc).__name__, exc))
    inventory()


def read_only_shell():
    unit = PAYLOAD['unit']
    plan = PAYLOAD['plan']
    raw = json.dumps(plan, sort_keys=True).encode('utf-8')
    cmd = ['systemd-run', '--user', '--scope', '--unit=' + unit, '-p', 'MemoryMax=%d' % PAYLOAD['memory_max_bytes'],
           '-p', 'MemorySwapMax=0', '-p', 'TasksMax=64', '-p', 'CPUQuota=100%', '--',
           'unshare', '--user', '--map-root-user', '--mount', '--pid', '--fork', '--mount-proc', '--',
           PAYLOAD['python'], '-B', '-I', PAYLOAD['supervisor'], '/dev/stdin']
    emit('shell_start', unit=unit, command=cmd, plan_sha256=hashlib.sha256(raw).hexdigest(),
         worker_source_sha256=hashlib.sha256(plan['shell']['worker_argv'][4].encode('utf-8')).hexdigest())
    t0 = time.time_ns()
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    outer = {'pid': proc.pid, 'start_ticks': proc_start_ticks(proc.pid)}
    proc.stdin.write(raw)
    proc.stdin.close()
    lines = read_shell(proc, time.time() + plan['shell']['wall_seconds'] + 600)
    try:
        rc = proc.wait(timeout=120)
    except subprocess.TimeoutExpired:
        rc = None
    emit('shell_end', unit=unit, returncode=rc, outer=outer, seconds=(time.time_ns() - t0) / 1e9,
         stderr='merged into lines', lines=lines)
    deadline = time.monotonic() + 15
    while True:
        show = run(['systemctl', '--user', 'show', unit + '.scope', '-p', 'ActiveState', '-p', 'LoadState'])
        members = scope_members(unit)
        outer_alive = proc_start_ticks(outer['pid']) == outer['start_ticks']
        ok = 'ActiveState=active' not in show.get('stdout', '') and not members and not outer_alive
        if ok or time.monotonic() > deadline:
            break
        time.sleep(0.5)
    emit('exit_proof', ok=ok, systemctl_show=show.get('stdout', '').strip(), scope_members=members,
         outer_pid_alive=outer_alive)


def inventory():
    out = PAYLOAD['residual_dir']
    names = sorted(os.listdir(out)) if os.path.isdir(out) else None
    emit('residual_listing', path=out, stat=lstat(out), names=names,
         files={n: lstat(os.path.join(out, n)) for n in (names or [])})
    for n in PAYLOAD['residual_hash_names']:
        t0 = time.time()
        row = sha_row(n, os.path.join(out, n))
        emit('residual_sha256', seconds=round(time.time() - t0, 1), **row)

    try:
        cfg = json.load(open(PAYLOAD['ledger_config'], encoding='utf-8'))
    except Exception as exc:
        emit('ledger_config_error', error=repr(exc))
        cfg = None
    try:
        resp = rpc(cfg['endpoint'], 'status')
        res = (resp.get('result') or {}).get('reservations') or []
        emit('ledger_rpc_status', ok=resp.get('ok'), error=resp.get('error'),
             token_rows=[r for r in res if r.get('token') == PAYLOAD['token']],
             non_terminal=[r for r in res if r.get('state') in ('ACTIVE', 'HELD')], reservation_count=len(res))
    except Exception as exc:
        emit('ledger_rpc_status', ok=False, error=repr(exc))
    if cfg:
        lp = cfg['ledger_path']
        db = lp if os.path.isabs(lp) else os.path.join(cfg['project_root'], lp)
        side = lambda: {s: lstat(db + s) for s in ('', '-wal', '-shm')}
        before = side()
        rows = {}
        try:
            # immutable=1: no lock, no -wal/-shm opened or created (a plain mode=ro open created both in the
            # local rehearsal); rows only in the WAL are therefore not visible here and are reported as such
            con = sqlite3.connect('file:%s?mode=ro&immutable=1' % db, uri=True, isolation_level=None)
            try:
                con.row_factory = sqlite3.Row
                con.execute('PRAGMA query_only=ON')
                q = lambda sql, args: [dict(r) for r in con.execute(sql, args)]
                rows['reservation'] = q('SELECT * FROM reservations WHERE token=?', (PAYLOAD['token'],))
                rows['artifacts'] = q('SELECT * FROM artifacts WHERE artifact_id=? OR path=?',
                                      (PAYLOAD['artifact_id'], out))
                rows['events'] = q('SELECT * FROM events WHERE task_id=? ORDER BY sequence', (PAYLOAD['task_id'],))
            finally:
                con.close()
        except Exception as exc:
            rows['error'] = repr(exc)
        emit('ledger_sqlite_ro', path=db, open='mode=ro&immutable=1 + PRAGMA query_only=ON', stat_before=before,
             stat_after=side(),
             **rows)
    emit('server_clock_end', time_ns=time.time_ns())
    emit('done')


if __name__ == '__main__':  # `python -` runs as __main__
    main()
