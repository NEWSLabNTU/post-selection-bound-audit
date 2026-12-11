#!/usr/bin/env python3
"""CL105 ledger service restart.  One JSON line per step on stdout.  Order fixed; any step that does not fit stops with the reason.
Before the rename nothing is changed.  Then: rename the stale socket (never delete), one detached start with D0's argv, wait for the
socket (60 s), call only `status`, compute the canonical SHA once on the original (mode=ro, WAL included), report PID, start_ticks
and the socket lstat.  No ledger business write, no checkpoint, no delete, no signal, other processes untouched.
Exit 0 done and all checks equal; 3 stopped before the rename (nothing changed); 5 stopped after the rename, before a status answer;
4 service answered status but a check differs (reported, service left running); 1 unexpected error (stderr)."""
import hashlib
import json
import os
import pathlib
import socket
import sqlite3
import stat
import subprocess
import sys
import time

P = '/mnt/disk1/thsxw/unitraj_av2_v1'
L = P + '/runtime/cross_stage_scheduler_v1'
CODE, CONF = P + '/code/task_CL98_ledger_autobot_training', P + '/configs/task_CL98_ledger_autobot_training/production.json'
CFG = {
    'db': L + '/cross_stage_ledger.sqlite3', 'sock': L + '/scheduler.sock', 'out': L + '/cl105_restart',
    'argv': ['/usr/bin/python3', '-B', CODE + '/production_entry.py', '--config', CONF, 'serve'],
    # size and SHA-256 at the CL102 copy read (LEDGER_COPY_READ_REPORT_attempt_02.md section 3)
    'files': {'': (109772800, 'fb1f776ad1767ea5ed761fbbe420f8f505961e33ca2bb65e38bb00de40dedbf9'),
              '-wal': (4124152, '6383b28f630d88975b000749cc5773296848406194f3162dee66867855d7ef55'),
              '-shm': (32768, '3cf4bd404c9c7a407c5eb3535336768d12cd1ed023981d4733214127f248d4bd')},
    'canonical': '6fba1ac259d1b7dd0eb2baa06d8e0add291661c0c8c7da42269263af72bf55cd',
    'counts': {'artifacts': 2068, 'budgets': 4, 'events': 264719, 'metadata': 2, 'reservations': 2065},
    'wait_s': 60,
}
STAGE, TASK, HELD_TOKEN = 'autobot_training', 'autobot_training:formal-s20261006-main', '973eb53b534e4845af2ae608751484f2'
WANT = {'committed_bytes': 1881268224, 'reserved_bytes': 0, 'formal_state': 'COMMITTED', 'formal_written': 196386816}


class Stop(RuntimeError):
    pass


def emit(kind, **value):
    print(json.dumps(dict(value, kind=kind), ensure_ascii=False, sort_keys=True), flush=True)


def sha_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


def lstat_of(path):
    try:
        st = os.lstat(path)
    except FileNotFoundError:
        return None
    return {'type': stat.filemode(st.st_mode)[0], 'mode': oct(st.st_mode & 0o7777), 'ino': st.st_ino, 'uid': st.st_uid,
            'size': st.st_size, 'mtime_ns': st.st_mtime_ns}


def start_ticks(pid):
    try:
        with open('/proc/%d/stat' % pid) as fh:  # read to the end: procfs reports size 0
            raw = fh.read()
    except FileNotFoundError:
        return None
    return int(raw[raw.rfind(')') + 2:].split()[19])


def serve_processes():
    """This account's processes whose argv runs production_entry.py with `serve`."""
    found = []
    for name in os.listdir('/proc'):
        if not name.isdigit() or int(name) == os.getpid():
            continue
        try:
            if os.stat('/proc/' + name).st_uid != os.getuid():
                continue
            with open('/proc/%s/cmdline' % name, 'rb') as fh:
                argv = [a.decode('utf-8', 'replace') for a in fh.read().split(b'\0') if a]
        except (FileNotFoundError, ProcessLookupError):
            continue
        if 'serve' in argv and any(os.path.basename(a) == 'production_entry.py' for a in argv):
            found.append({'pid': int(name), 'argv': argv})
    return found


def listeners(path):
    """Lines of `ss -xlH` that name the exact path."""
    res = subprocess.run(['ss', '-xlH'], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=30)
    if res.returncode != 0:
        raise Stop('ss -xlH returned %d: %s' % (res.returncode, res.stderr.strip()))
    return [line for line in res.stdout.splitlines() if path in line.split()]


def read_status(path):
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as s:
        s.settimeout(30)
        s.connect(path)
        s.sendall(b'{"op": "status"}\n')
        with s.makefile('rb') as fh:
            response = json.loads(fh.readline(1 << 24).decode('utf-8'))
    if not response.get('ok'):
        raise Stop('status answered an error: %s' % response.get('error'))
    return response['result']


def canonical(db):
    """task D v0.12/v0.13 method (held_exception.py 8ad80b12): every table but sqlite_%, rows ORDER BY rowid, json sort_keys, (',', ':')."""
    con = sqlite3.connect(pathlib.Path(db).as_uri() + '?mode=ro', uri=True)
    try:
        con.row_factory = sqlite3.Row
        con.execute('PRAGMA query_only=ON')
        tables = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
        records = {t: [dict(r) for r in con.execute('SELECT * FROM "%s" ORDER BY rowid' % t)] for t in tables}
    finally:
        con.close()
    blob = json.dumps(records, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
    return hashlib.sha256(blob).hexdigest(), {t: len(v) for t, v in records.items()}


def tail(path):
    with open(path, 'rb') as fh:
        return fh.read()[-4000:].decode('utf-8', 'replace')


def run(cfg, state):
    db, sock, out = cfg['db'], cfg['sock'], cfg['out']
    # step 2: preconditions, all read-only
    procs = serve_processes()
    emit('serve_processes', found=procs)
    if procs:
        raise Stop('a production_entry.py serve process of this account exists: %s' % [p['pid'] for p in procs])
    st = lstat_of(sock)
    emit('socket_before', path=sock, lstat=st)
    if st is None or st['type'] != 's':
        raise Stop('%s is %s, not a socket' % (sock, 'absent' if st is None else 'type ' + st['type']))
    heard = listeners(sock)
    emit('ss_listeners', path=sock, lines=heard)
    if heard:
        raise Stop('ss -xlH shows a listener on %s' % sock)
    for suffix, (size, sha) in cfg['files'].items():
        st = lstat_of(db + suffix)
        got = (st['size'], sha_file(db + suffix)) if st is not None and st['type'] == '-' else (None, None)
        emit('original', path=db + suffix, lstat=st, sha256=got[1], expected={'size': size, 'sha256': sha})
        if got != (size, sha):
            raise Stop('%s differs from the copy read (size, sha) %s, now %s: someone changed it' % (db + suffix, (size, sha), got))
    if os.path.lexists(out):
        raise Stop('%s already exists' % out)
    # step 3: rename the stale socket, never delete
    stale = '%s.stale-%s' % (sock, time.strftime('%Y%m%dT%H%M%SZ', time.gmtime()))
    if os.path.lexists(stale):
        raise Stop('rename target %s already exists' % stale)
    os.rename(sock, stale)
    state['renamed'] = True
    emit('renamed', source=sock, target=stale, source_now=lstat_of(sock), target_now=lstat_of(stale))
    # step 4: one detached start, nothing started twice
    os.mkdir(out)  # FileExistsError if someone made it since the check
    fds = [os.open(out + '/' + n, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644) for n in ('scheduler.stdout', 'scheduler.stderr')]
    try:
        proc = subprocess.Popen(cfg['argv'], stdin=subprocess.DEVNULL, stdout=fds[0], stderr=fds[1], cwd=out, start_new_session=True, close_fds=True)
    finally:
        for fd in fds:
            os.close(fd)
    emit('started', pid=proc.pid, argv=cfg['argv'], cwd=out, start_ticks=start_ticks(proc.pid))
    # step 5: wait for the socket, then status only
    deadline, last, result = time.monotonic() + cfg['wait_s'], None, None
    while time.monotonic() < deadline and proc.poll() is None:
        if (lstat_of(sock) or {}).get('type') == 's':
            try:
                result = read_status(sock)
                break
            except OSError as exc:
                last = repr(exc)
        time.sleep(0.5)
    if result is None:
        emit('no_status', returncode=proc.poll(), last_error=last, stdout=tail(out + '/scheduler.stdout'), stderr=tail(out + '/scheduler.stderr'))
        raise Stop('no status answer within %d s (returncode %r); not started again' % (cfg['wait_s'], proc.poll()))
    rows = result.get('reservations') or []
    held = [r for r in rows if r['state'] == 'HELD']
    formal = [r for r in rows if r['task_id'] == TASK]
    emit('status', stages=result.get('stages'), held_rows=held, formal_rows=formal,
         **{k: result.get(k) for k in ('schema', 'current_free_bytes', 'inflight_unwritten_bytes', 'reserve_free_bytes')})
    # step 6
    usage = (result.get('stages') or {}).get(STAGE) or {}
    checks = {'stage_committed': usage.get('committed_bytes') == WANT['committed_bytes'],
              'stage_reserved': usage.get('reserved_bytes') == WANT['reserved_bytes'],
              'formal_row': [(r['state'], r['actual_written_bytes']) for r in formal] == [(WANT['formal_state'], WANT['formal_written'])],
              'held_only_973eb53b': [r['token'] for r in held] == [HELD_TOKEN]}
    # step 7
    digest, counts = canonical(db)
    checks.update(canonical_sha=digest == cfg['canonical'], counts=counts == cfg['counts'])
    emit('canonical', sha256=digest, counts=counts, expected={'sha256': cfg['canonical'], 'counts': cfg['counts']})
    # step 8
    emit('service', pid=proc.pid, alive=proc.poll() is None, start_ticks=start_ticks(proc.pid), socket=sock, socket_lstat=lstat_of(sock))
    emit('checks', **checks)
    return 0 if all(checks.values()) else 4


def main():
    smi = subprocess.run(['nvidia-smi'], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=60)
    emit('nvidia_smi', returncode=smi.returncode, stdout=smi.stdout, stderr=smi.stderr)
    if smi.returncode != 0:
        raise Stop('nvidia-smi returned %d' % smi.returncode)
    with open('/proc/sys/kernel/random/boot_id') as fh:
        boot_id = fh.read().strip()
    up = subprocess.run(['uptime', '-s'], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=30)
    emit('host', boot_id=boot_id, uptime_s=up.stdout.strip(), uptime_rc=up.returncode, uid=os.getuid())
    emit('code_files', sha256={p: sha_file(p) for p in (CODE + '/production_entry.py', CODE + '/cross_stage_ledger.py', CONF)})
    return run(CFG, STATE)


STATE = {'renamed': False}

if __name__ == '__main__':
    try:
        rc = main()
    except Stop as exc:
        emit('stop', reason=str(exc), renamed=STATE['renamed'])
        rc = 5 if STATE['renamed'] else 3
    emit('done', exit_code=rc)
    sys.exit(rc)
