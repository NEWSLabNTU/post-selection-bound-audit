#!/usr/bin/env python3
"""CL102 ledger copy read.  The originals are only stat'ed and read: no socket connection, no service start or stop, no checkpoint,
no delete, no rename.  Writes only the new directory OUT and the three copies in it.  One JSON line per step on stdout.
Exit 0 done, 3 stopped (reason in the last line).  Canonical business SHA as task D v0.12/v0.13 held_exception.py (8ad80b12):
every table except sqlite_%, rows ORDER BY rowid, json sort_keys and separators (',', ':'), opened mode=ro, query_only, integrity_check."""
import hashlib
import json
import os
import pathlib
import sqlite3
import stat
import subprocess
import sys

P = '/mnt/disk1/thsxw/unitraj_av2_v1'
L = P + '/runtime/cross_stage_scheduler_v1'
DB, SOCK, OUT = L + '/cross_stage_ledger.sqlite3', L + '/scheduler.sock', P + '/runtime/task_CL102_ledger_copy_read'
PID, STAGE, TASK = 2553001, 'autobot_training', 'autobot_training:formal-s20261006-main'
SUFFIXES = ('', '-wal', '-shm')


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


def ident(path):
    try:
        st = os.lstat(path)
    except FileNotFoundError:
        return None
    return {'ino': st.st_ino, 'size': st.st_size, 'mtime_ns': st.st_mtime_ns, 'regular': stat.S_ISREG(st.st_mode)}


def copy_verify(src, dst, want):
    digest = hashlib.sha256()
    with open(src, 'rb') as fi, open(dst, 'xb') as fo:
        for block in iter(lambda: fi.read(1 << 20), b''):
            digest.update(block)
            fo.write(block)
        fo.flush()
        os.fsync(fo.fileno())
    got = sha_file(dst)
    if not (digest.hexdigest() == want == got):
        raise Stop('%s: original %s, read while copying %s, copy read back %s' % (src, want, digest.hexdigest(), got))
    return got


def read_copy(db):
    con = sqlite3.connect(pathlib.Path(db).absolute().as_uri() + '?mode=ro', uri=True)
    try:
        con.row_factory = sqlite3.Row
        con.execute('PRAGMA query_only=ON')
        integrity = con.execute('PRAGMA integrity_check').fetchone()[0]
        tables = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
        records = {t: [dict(r) for r in con.execute('SELECT * FROM "%s" ORDER BY rowid' % t)] for t in tables}
    finally:
        con.close()
    rows = records.get('reservations', [])
    return {'integrity_check': integrity, 'counts': {t: len(v) for t, v in records.items()},
            'business_records_sha256': hashlib.sha256(json.dumps(records, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
            'stage': [r for r in records.get('budgets', []) if r['stage'] == STAGE],
            'stage_committed_bytes': sum(r['actual_allocated_bytes'] for r in records.get('artifacts', []) if r['stage'] == STAGE),
            'stage_reserved_bytes': sum(r['reserved_bytes'] for r in rows if r['stage'] == STAGE and r['state'] in ('ACTIVE', 'HELD')),
            'formal_reservation': [r for r in rows if r['task_id'] == TASK], 'held_rows': [r for r in rows if r['state'] == 'HELD']}


def copy_and_read(db, out):
    """The copy part, on any paths (the tests use synthetic ones)."""
    before = {s: ident(db + s) for s in SUFFIXES}
    if not (before[''] or {}).get('regular'):
        raise Stop('%s is missing or not a regular file' % db)
    present = [s for s in SUFFIXES if before[s] is not None]
    shas = {s: sha_file(db + s) for s in present}
    emit('originals', files={db + s: dict(before[s] or {'absent': True}, sha256=shas.get(s)) for s in SUFFIXES})
    os.mkdir(out)  # FileExistsError if it exists: stop before any copy
    name = os.path.basename(db)
    copies = {s: copy_verify(db + s, os.path.join(out, name + s), shas[s]) for s in present}
    after = {s: ident(db + s) for s in SUFFIXES}
    if after != before:
        raise Stop('the originals changed while being copied: %s -> %s' % (before, after))
    emit('copies', directory=out, sha256={name + s: v for s, v in copies.items()}, absent=[name + s for s in SUFFIXES if s not in present])
    result = read_copy(os.path.join(out, name))
    emit('copy_read', **result)
    emit('copies_after_read', sha256={name + s: sha_file(os.path.join(out, name + s)) for s in SUFFIXES if os.path.exists(os.path.join(out, name + s))})
    return result


def main():
    smi = subprocess.run(['nvidia-smi'], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=60)
    emit('nvidia_smi', returncode=smi.returncode, stdout=smi.stdout, stderr=smi.stderr)
    if smi.returncode != 0:
        raise Stop('nvidia-smi returned %d' % smi.returncode)
    with open('/proc/sys/kernel/random/boot_id') as fh:
        boot_id = fh.read().strip()
    up = subprocess.run(['uptime', '-s'], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=30)
    emit('host', boot_id=boot_id, uptime_s=up.stdout.strip(), uptime_rc=up.returncode)
    try:
        with open('/proc/%d/stat' % PID) as fh:  # read to the end; procfs reports size 0
            raw = fh.read()
        pid = {'exists': True, 'start_ticks': int(raw[raw.rfind(')') + 2:].split()[19])}
    except FileNotFoundError:
        pid = {'exists': False}
    sock = ident(SOCK)
    if sock is not None:
        mode = os.lstat(SOCK).st_mode
        sock.update(socket=stat.S_ISSOCK(mode), type=stat.filemode(mode)[0])
    emit('service', pid=PID, pid_state=pid, socket_path=SOCK, socket=sock if sock is not None else {'absent': True})
    copy_and_read(DB, OUT)
    emit('done')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Stop as exc:
        emit('stop', reason=str(exc))
        sys.exit(3)
