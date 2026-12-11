"""CL v0.96 fixture tests of wal_page_compare_proto.py on SYNTHETIC databases.  Run on Linux (WSL), stdlib only, inside the private tmpfs:
tests/wsl_private_tmpfs.sh python3 -B -I tests/test_wal_page_compare_proto.py <out-json>
Every WAL here is written by real SQLite in a separate process that then exits without closing, unless a case says it edits bytes on purpose.
Each case checks the prototype against SQLite itself on a COPY: an ordinary read of main + WAL gives the true state, and the prototype's commit
boundary, overlaid on the main bytes in the test (the prototype never does this), must give the same answer.  Source files are compared before and
after every observation; a sys.addaudithook log records every open."""
import hashlib
import importlib.util
import json
import os
import shutil
import sqlite3
import stat
import struct
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
PROTO_PATH = os.environ.get('CL96_PROTO_UNDER_TEST') or str(HERE / 'wal_page_compare_proto.py')
_spec = importlib.util.spec_from_file_location('wal_page_compare_proto', PROTO_PATH)
W = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(W)
CHECKS, CASES = [], {}
AUDIT = {'on': False, 'events': []}
EQ, UNK, NA = W.EQUIVALENT, W.UNKNOWN, W.NOT_APPLICABLE
BASE = ["PRAGMA journal_mode=WAL", "PRAGMA wal_autocheckpoint=0",
        "CREATE TABLE reservations (reserved_bytes INT, actual_written_bytes INT, state TEXT, pad BLOB)",
        "INSERT INTO reservations VALUES (100, 0, 'ACTIVE', NULL)", "INSERT INTO reservations VALUES (5000, 1, 'HELD', NULL)", "PRAGMA wal_checkpoint(TRUNCATE)"]
PASSIVE, TRUNC = "PRAGMA wal_checkpoint(PASSIVE)", "PRAGMA wal_checkpoint(TRUNCATE)"


def audit_hook(event, args):
    if AUDIT['on'] and event == 'open':
        AUDIT['events'].append((str(args[0]), args[2]))


sys.addaudithook(audit_hook)


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': None if ok else str(detail)[:900]})


WRITER = r'''
import json, os, sqlite3, sys
c = sqlite3.connect(sys.argv[1], isolation_level=None)
for sql in json.loads(sys.argv[2]):
    c.execute(sql).fetchall()
os._exit(0)  # no close: the files stay as a process that ended left them
'''


def tmpdir():
    return tempfile.mkdtemp(dir=os.environ.get('TMPDIR', '/tmp'))


def make(ops, base=None):
    root = base or tmpdir()
    db = root + '/led.sqlite3'
    subprocess.run([sys.executable, '-I', '-c', WRITER, db, json.dumps(ops)], check=True)
    return db


def snapshot(db):
    out = {}
    for name in sorted(os.listdir(os.path.dirname(db))):
        p = os.path.dirname(db) + '/' + name
        s = os.lstat(p)
        body = hashlib.sha256(Path(p).read_bytes()).hexdigest() if stat.S_ISREG(s.st_mode) and s.st_mode & 0o400 else None
        out[name] = (body, s.st_size, s.st_mtime_ns, s.st_ctime_ns, s.st_ino, s.st_mode)
    return out


def sum_of(path, uri=False):
    con = sqlite3.connect(path, uri=uri)
    try:
        return con.execute("SELECT COALESCE(SUM(reserved_bytes),0) FROM reservations WHERE state IN ('ACTIVE','HELD')").fetchone()[0]
    finally:
        con.close()


def truth(db):
    """SQLite's own answer on a copy of main + WAL, without -shm, so it recovers from the WAL itself."""
    t = tmpdir()
    shutil.copyfile(db, t + '/c.sqlite3')
    if os.path.exists(db + '-wal'):
        shutil.copyfile(db + '-wal', t + '/c.sqlite3-wal')
    got = sum_of(t + '/c.sqlite3')
    shutil.rmtree(t)
    return got


def main_only(db):
    t = tmpdir()
    shutil.copyfile(db, t + '/c.sqlite3')
    got = sum_of('file:' + t + '/c.sqlite3?mode=ro&immutable=1', uri=True)
    shutil.rmtree(t)
    return got


def overlay_answer(db):
    """Test only: the prototype's boundary laid over the main bytes, read by SQLite.  It must equal truth(db)."""
    main, wal = Path(db).read_bytes(), Path(db + '-wal').read_bytes()
    p = W.parse_wal(wal)
    ps = p['page_size']
    image = bytearray(main[:p['committed_pages'] * ps].ljust(p['committed_pages'] * ps, b'\0'))
    for pgno, at in p['overlay'].items():
        if pgno <= p['committed_pages']:
            image[(pgno - 1) * ps:pgno * ps] = wal[at:at + ps]
    t = tmpdir()
    Path(t, 'o.sqlite3').write_bytes(bytes(image))
    got = sum_of('file:' + t + '/o.sqlite3?mode=ro&immutable=1', uri=True)
    shutil.rmtree(t)
    return got


def see(name, db, want, reason=None, on_stage=None, unchanged=True, value=None, record_truth=True):
    before = snapshot(db)
    AUDIT['events'] = []
    AUDIT['on'] = True

    def stage(name):  # what a fixture does at a stage is the fixture's writing, not the prototype's
        AUDIT['on'] = False
        try:
            if on_stage:
                on_stage(name)
        finally:
            AUDIT['on'] = True
    try:
        res = W.observe(db, stage)
    finally:
        AUDIT['on'] = False
    after = snapshot(db)
    reading = res.get('reading')
    row = {'status': res['status'], 'reason': res['reason'], 'wal': {k: v for k, v in (res.get('wal') or {}).items() if k != 'overlay'}, 'comparison': res.get('comparison'),
           'reserved_read': (reading or {}).get('active_held_reserved_sum'), 'source_unchanged': before == after}
    if record_truth:
        try:
            row['truth_ordinary_read_of_copy'] = truth(db)
            row['main_file_only_read_of_copy'] = main_only(db)
        except sqlite3.Error as exc:
            row['truth_error'] = repr(exc)
    CASES[name] = row
    check('%s: status %s' % (name, want), res['status'] == want, res)
    if reason is not None:
        check('%s: reason %s' % (name, reason), res['reason'] == reason, res['reason'])
    if unchanged:
        check('%s: source files unchanged, none created' % name, before == after, (before, after))
    writes = [e for e in AUDIT['events'] if isinstance(e[1], int) and e[1] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND)]
    check('%s: no open for writing' % name, not writes, writes)
    if want != EQ:
        check('%s: no reading given' % name, reading is None, reading)
        check('%s: no equivalence wording' % name, 'conclusion' not in res)
    else:
        check('%s: wording does not claim a checkpoint, and says what it covers' % name, 'does not say a checkpoint happened' in res['conclusion'] and 'listed premises' in res['conclusion'])
        check('%s: the reading equals SQLite on the copy' % name, reading['active_held_reserved_sum'] == truth(db), (reading, truth(db)))
    if value is not None:
        check('%s: value %s' % (name, value), row.get('reserved_read') == value, row)
    return res


def boundary_matches(name, db):
    check('%s: the commit boundary overlaid on main gives SQLite\'s own answer' % name, overlay_answer(db) == truth(db), (overlay_answer(db), truth(db)))


def edit(path, at, data):
    b = bytearray(Path(path).read_bytes())
    b[at:at + len(data)] = data
    Path(path).write_bytes(bytes(b))


def rechain(wal, big=False):
    """Recompute every checksum, keeping everything else: to build a well-formed WAL with an odd field, and the big-endian form."""
    h = bytearray(wal[:32])
    h[0:4] = struct.pack('>I', W.MAGIC_BE if big else W.MAGIC_LE)
    s0, s1 = W.wal_checksum(bytes(h[:24]), 0, 0, big)
    h[24:32] = struct.pack('>2I', s0, s1)
    ps = struct.unpack('>I', wal[8:12])[0]
    out, off = bytearray(h), 32
    while off + 24 + ps <= len(wal):
        f = bytearray(wal[off:off + 24 + ps])
        s0, s1 = W.wal_checksum(bytes(f[:8]) + bytes(f[24:]), s0, s1, big)
        f[16:24] = struct.pack('>2I', s0, s1)
        out += f
        off += 24 + ps
    return bytes(out)


def frame_at(wal, n):
    ps = struct.unpack('>I', wal[8:12])[0]
    return 32 + n * (24 + ps), ps


# ---------------------------------------------------------------- the two cases fix1 could not tell apart

def s_basic():
    db = make(BASE + ["INSERT INTO reservations VALUES (7000, 1, 'ACTIVE', NULL)"])
    see('reservation_only_in_wal', db, UNK, 'page_differs')
    check('reservation_only_in_wal: fixture: truth 12,100, main file alone 5,100', truth(db) == 12100 and main_only(db) == 5100, (truth(db), main_only(db)))
    boundary_matches('reservation_only_in_wal', db)

    db = make(BASE + ["INSERT INTO reservations VALUES (7000, 1, 'ACTIVE', NULL)", PASSIVE])
    res = see('checkpointed_nonempty_wal', db, EQ, None, value=12100)
    check('checkpointed_nonempty_wal: the WAL is non-empty', os.path.getsize(db + '-wal') > 0 and res['wal']['commits'] >= 1)
    boundary_matches('checkpointed_nonempty_wal', db)

    os.unlink(db + '-shm')
    see('checkpointed_wal_without_shm', db, EQ, None, value=12100)

    db = make(BASE + ["INSERT INTO reservations VALUES (7000, 1, 'ACTIVE', NULL)"])
    os.unlink(db + '-shm')
    see('uncheckpointed_wal_without_shm', db, UNK, 'page_differs')


# ---------------------------------------------------------------- note item 4

def s_release():
    db = make(BASE + ["UPDATE reservations SET state='CLOSED_RESIDUAL' WHERE reserved_bytes=5000"])
    res = see('wal_releases_a_reservation', db, UNK, 'page_differs')
    check('wal_releases_a_reservation: main alone reads HIGHER than the truth (5,100 against 100): a history reading is no upper bound either', main_only(db) == 5100 and truth(db) == 100, (main_only(db), truth(db)))
    check('wal_releases_a_reservation: unknown says nothing about direction', 'nothing about direction' in res['comparison']['note'] and 'nothing about direction' in res['note'])
    boundary_matches('wal_releases_a_reservation', db)
    db = make(BASE + ["DELETE FROM reservations WHERE reserved_bytes=5000"])
    see('wal_deletes_a_reservation', db, UNK, 'page_differs')
    check('wal_deletes_a_reservation: main alone reads higher', main_only(db) == 5100 and truth(db) == 100)
    db = make(BASE + ["UPDATE reservations SET reserved_bytes=10 WHERE reserved_bytes=5000"])
    see('wal_reduces_a_reservation', db, UNK, 'page_differs')
    check('wal_reduces_a_reservation: main alone reads higher', main_only(db) == 5100 and truth(db) == 110)
    db = make(BASE + ["UPDATE reservations SET state='CLOSED_RESIDUAL' WHERE reserved_bytes=5000", PASSIVE])
    see('release_checkpointed', db, EQ, None, value=100)


def s_multi_commit():
    ups = ["UPDATE reservations SET reserved_bytes=%d WHERE state='ACTIVE'" % n for n in (101, 102, 103)]
    db = make(BASE + ups + [PASSIVE])
    res = see('same_page_three_commits_all_in_main', db, EQ, None, value=5103)
    check('same_page_three_commits_all_in_main: three commits counted', res['wal']['commits'] == 3, res['wal'])
    boundary_matches('same_page_three_commits_all_in_main', db)

    db = make(BASE + ups[:1] + [PASSIVE] + ups[1:])
    res = see('same_page_main_holds_the_first_commit', db, UNK, 'page_differs')
    check('same_page_main_holds_the_first_commit: fixture: main alone is the first version', main_only(db) == 5101 and truth(db) == 5103, (main_only(db), truth(db)))
    boundary_matches('same_page_main_holds_the_first_commit', db)

    db = make(BASE + ups[:2] + [PASSIVE] + ups[2:])
    see('same_page_main_holds_the_second_commit', db, UNK, 'page_differs')
    boundary_matches('same_page_main_holds_the_second_commit', db)


SPILL = ["PRAGMA cache_size=2", "BEGIN"] + ["INSERT INTO reservations VALUES (9999, 0, 'ACTIVE', randomblob(3000))"] * 60


def s_tail():
    # a full checkpoint lets the next write restart the log: only uncommitted frames are left, no boundary to confirm, though main is the state
    db = make(BASE + ["UPDATE reservations SET reserved_bytes=111 WHERE state='ACTIVE'", PASSIVE] + SPILL)
    res = see('restarted_log_then_only_uncommitted_frames', db, UNK, 'no_confirmable_commit')
    check('restarted_log_then_only_uncommitted_frames: unknown is the conservative answer: SQLite reads the main state', truth(db) == 5111 and main_only(db) == 5111, (truth(db), main_only(db)))

    # commit, then a spilled uncommitted tail in the same log; main is built here to hold exactly that commit
    db = make(BASE + ["UPDATE reservations SET reserved_bytes=111 WHERE state='ACTIVE'"] + SPILL)
    raw = Path(db + '-wal').read_bytes()
    p0 = W.parse_wal(raw)
    image = bytearray(Path(db).read_bytes())
    for pgno, off in p0['overlay'].items():
        image[(pgno - 1) * p0['page_size']:pgno * p0['page_size']] = raw[off:off + p0['page_size']]
    Path(db).write_bytes(bytes(image))
    res = see('uncommitted_tail_after_commit', db, EQ, None, value=5111)
    check('uncommitted_tail_after_commit: the tail is real: valid frames after the last commit, and pages beyond the committed size', res['wal']['uncommitted_tail_frames'] > 0, res['wal'])
    check('uncommitted_tail_after_commit: the 9,999 B rows of the tail are not in the truth', truth(db) == 5111, truth(db))
    boundary_matches('uncommitted_tail_after_commit', db)

    db = make(BASE + ["UPDATE reservations SET reserved_bytes=111 WHERE state='ACTIVE'"] + SPILL)
    res = see('uncommitted_tail_commit_not_in_main', db, UNK, 'page_differs')
    check('uncommitted_tail_commit_not_in_main: boundary is still the commit', res['wal']['uncommitted_tail_frames'] > 0)
    boundary_matches('uncommitted_tail_commit_not_in_main', db)

    db = make(BASE + SPILL)
    res = see('only_an_uncommitted_transaction', db, UNK, 'no_confirmable_commit')
    check('only_an_uncommitted_transaction: frames exist, no commit', res['wal']['valid_frames'] > 0 and res['wal']['commits'] == 0, res['wal'])


GROW = ["PRAGMA cache_size=2000", "INSERT INTO reservations VALUES (1, 0, 'CLOSED', randomblob(9000))"] + ["INSERT INTO reservations SELECT 1, 0, 'CLOSED', randomblob(9000) FROM reservations"] * 4
ROWS_BIG = BASE + GROW + [TRUNC]


def s_size():
    db = make(BASE + GROW)
    res = see('growth_not_in_main', db, UNK, 'main_length_differs')
    check('growth_not_in_main: the committed size is larger than the file', res['comparison']['committed_bytes'] > res['comparison']['main_bytes'], res['comparison'])
    boundary_matches('growth_not_in_main', db)
    db = make(BASE + GROW + [PASSIVE])
    see('growth_in_main', db, EQ, None, value=5100)
    boundary_matches('growth_in_main', db)

    db = make(ROWS_BIG + ["DELETE FROM reservations WHERE state='CLOSED'", "VACUUM"])
    res = see('shrink_not_in_main', db, UNK, 'main_length_differs')
    check('shrink_not_in_main: the committed size is smaller than the file', res['comparison']['committed_bytes'] < res['comparison']['main_bytes'], res['comparison'])
    boundary_matches('shrink_not_in_main', db)
    db = make(ROWS_BIG + ["DELETE FROM reservations WHERE state='CLOSED'", "VACUUM", PASSIVE])
    res = see('shrink_in_main', db, EQ, None, value=5100)
    check('shrink_in_main: the main file is exactly the committed size', os.path.getsize(db) == res['wal']['committed_pages'] * res['wal']['page_size'], res['wal'])

    # pages the WAL never mentions: comparing only WAL pages is not enough
    db = make(ROWS_BIG + ["UPDATE reservations SET reserved_bytes=120 WHERE reserved_bytes=100", PASSIVE])
    ps = W.parse_wal(Path(db + '-wal').read_bytes())['page_size']
    with open(db, 'ab') as fh:
        fh.write(b'\0' * ps)
    see('main_one_page_too_long', db, UNK, 'main_length_differs', record_truth=False)
    db = make(ROWS_BIG + ["UPDATE reservations SET reserved_bytes=120 WHERE reserved_bytes=100", PASSIVE])
    os.truncate(db, os.path.getsize(db) - ps)
    see('main_one_page_too_short', db, UNK, 'main_length_differs', record_truth=False)
    db = make(ROWS_BIG + ["UPDATE reservations SET reserved_bytes=120 WHERE reserved_bytes=100", PASSIVE])
    p = W.parse_wal(Path(db + '-wal').read_bytes())
    check('fixture: the WAL holds only some of the pages', len(p['overlay']) < p['committed_pages'], (len(p['overlay']), p['committed_pages']))
    see('some_pages_never_in_wal', db, EQ, None, value=5120)

    # only a late page of several differs: every page the WAL holds has to be compared
    db = make(BASE + GROW + [PASSIVE])
    p = W.parse_wal(Path(db + '-wal').read_bytes())
    last = max(n for n in p['overlay'] if n <= p['committed_pages'])
    check('fixture: the WAL holds several pages', len(p['overlay']) > 3, len(p['overlay']))
    edit(db, (last - 1) * p['page_size'] + 200, bytes([Path(db).read_bytes()[(last - 1) * p['page_size'] + 200] ^ 1]))
    res = see('only_the_last_wal_page_differs', db, UNK, 'page_differs', record_truth=False)
    check('only_the_last_wal_page_differs: that page is the one named', res['comparison']['first_different_page'] == last and res['comparison']['pages_different'] == 1, res['comparison'])


def s_journal():
    db = make(BASE + ["UPDATE reservations SET reserved_bytes=111 WHERE state='ACTIVE'", PASSIVE])
    Path(db + '-journal').write_bytes(b'j' * 512)
    see('journal_nonempty_with_an_equal_wal', db, UNK, 'rollback_journal_nonempty', record_truth=False)
    Path(db + '-journal').write_bytes(b'')
    see('journal_empty_with_an_equal_wal', db, EQ, None, value=5111, record_truth=False)
    db = make(BASE)
    Path(db + '-journal').write_bytes(b'j')
    see('journal_nonempty_no_wal', db, UNK, 'rollback_journal_nonempty', record_truth=False)


# ---------------------------------------------------------------- the same observation

def s_during():
    ops = BASE + ["UPDATE reservations SET reserved_bytes=111 WHERE state='ACTIVE'", PASSIVE]
    for stage_name in ('after_read', 'after_compare', 'after_query'):
        for suffix, label in (('', 'main'), ('-wal', 'wal'), ('-shm', 'shm')):
            db = make(ops)

            def act(name, db=db, suffix=suffix, stage_name=stage_name):
                if name == stage_name:
                    with open(db + suffix, 'ab') as fh:
                        fh.write(b'c')
            see('%s_changes_%s' % (label, stage_name), db, UNK, 'changed_during_observation', on_stage=act, unchanged=False, record_truth=False)
    db = make(ops)

    def journal_appears(name, db=db):
        if name == 'after_query':
            Path(db + '-journal').write_bytes(b'j')
    see('journal_appears_during', db, UNK, 'changed_during_observation', on_stage=journal_appears, unchanged=False, record_truth=False)
    db = make(ops)

    def same_length(name, db=db):
        if name == 'after_compare':  # same length, same mtime put back: the second read of the bytes is what sees it
            s = os.stat(db)
            edit(db, 4096 + 200, b'\xff')
            os.utime(db, ns=(s.st_atime_ns, s.st_mtime_ns))
    see('main_rewritten_same_size_same_mtime', db, UNK, 'changed_during_observation', on_stage=same_length, unchanged=False, record_truth=False)
    db = make(ops)

    def replaced(name, db=db):
        if name == 'after_query':
            data = Path(db).read_bytes()
            os.rename(db, db + '.old')
            Path(db).write_bytes(data)
    see('main_replaced_by_identical_bytes', db, UNK, 'changed_during_observation', on_stage=replaced, unchanged=False, record_truth=False)
    db = make(ops)
    keep = {}

    def changed_and_put_back(name, db=db, keep=keep):
        if name == 'after_compare':
            keep['data'] = Path(db).read_bytes()
            edit(db, 4096 + 200, b'\xff')
        if name == 'after_query':
            Path(db).write_bytes(keep['data'])
    res = see('main_changed_during_the_query_and_put_back', db, UNK, 'changed_during_observation', on_stage=changed_and_put_back, unchanged=False, record_truth=False)
    db = make(ops)
    keep2 = {}

    def put_back_with_mtime(name, db=db, keep=keep2):
        if name == 'after_compare':
            keep['data'], keep['stat'] = Path(db).read_bytes(), os.stat(db)
            time.sleep(0.02)  # past the clock tick of the file times
            edit(db, 4096 + 200, b'\xff')
        if name == 'after_query':
            Path(db).write_bytes(keep['data'])
            os.utime(db, ns=(keep['stat'].st_atime_ns, keep['stat'].st_mtime_ns))
    see('main_changed_and_put_back_with_its_mtime', db, UNK, 'changed_during_observation', on_stage=put_back_with_mtime, unchanged=False, record_truth=False)
    CASES['main_changed_and_put_back_with_its_mtime']['caught_by'] = 'ctime only: the bytes, size and mtime afterwards are all as before'

    # a file system whose times say nothing: only the second read of the bytes can see a same-size change
    db = make(ops)
    saved = W.STAT_KEYS
    W.STAT_KEYS = ('st_dev', 'st_ino', 'st_size', 'st_mode')

    def same_size(name, db=db):
        if name == 'after_compare':
            edit(db, 4096 + 200, b'\xff')
    try:
        see('same_size_change_with_times_unusable', db, UNK, 'changed_during_observation', on_stage=same_size, unchanged=False, record_truth=False)
    finally:
        W.STAT_KEYS = saved
    CASES['same_size_change_with_times_unusable']['caught_by'] = 'the second read of the bytes only'

    # the open must be the inode lstat saw
    db = make(ops)
    other = db + '.other'
    shutil.copyfile(db, other)
    try:
        W.read_whole(db, 10 ** 6, W.stat_row(other))
        check('read_whole refuses another inode than the one lstat saw', False)
    except W.Refused:
        check('read_whole refuses another inode than the one lstat saw', True)
    CASES['main_changed_during_the_query_and_put_back']['caught_by'] = 'stat fields (mtime, ctime); the bytes read afterwards were equal, so a change inside one clock tick would not be seen'
    check('changed and put back: only the stat fields can catch it', res['reason'] == 'changed_during_observation')


# ---------------------------------------------------------------- format

def s_format():
    ops = BASE + ["UPDATE reservations SET reserved_bytes=111 WHERE state='ACTIVE'", PASSIVE]

    def bad_wal(name, mutate, reason):
        db = make(ops)
        w = db + '-wal'
        Path(w).write_bytes(mutate(Path(w).read_bytes()))
        return see(name, db, UNK, reason, record_truth=False), db

    bad_wal('wal_header_short', lambda b: b[:20], 'wal_header_short')
    bad_wal('wal_magic_unknown', lambda b: b'\x01\x02\x03\x04' + b[4:], 'wal_magic_unknown')

    def field(b, at, value):
        c = bytearray(b)
        c[at:at + 4] = struct.pack('>I', value)
        return rechain(bytes(c))
    bad_wal('wal_version_other', lambda b: field(b, 4, 3007001), 'wal_version_unsupported')
    bad_wal('wal_page_size_not_a_power_of_two', lambda b: field(b, 8, 5000), 'wal_page_size_invalid')
    bad_wal('wal_page_size_too_small', lambda b: field(b, 8, 256), 'wal_page_size_invalid')
    bad_wal('wal_header_checksum', lambda b: b[:24] + bytes([b[24] ^ 1]) + b[25:], 'wal_header_checksum_mismatch')
    bad_wal('wal_header_salt_flipped', lambda b: b[:16] + bytes([b[16] ^ 1]) + b[17:], 'wal_header_checksum_mismatch')
    bad_wal('wal_header_only', lambda b: b[:32], 'no_confirmable_commit')

    def page_flip(b):
        at, _ = frame_at(b, 0)
        return b[:at + 100] + bytes([b[at + 100] ^ 1]) + b[at + 101:]
    bad_wal('frame_body_flipped', page_flip, 'wal_checksum_mismatch')

    def cksum_flip(b):
        at, _ = frame_at(b, 0)
        return b[:at + 16] + bytes([b[at + 16] ^ 1]) + b[at + 17:]
    bad_wal('frame_checksum_flipped', cksum_flip, 'wal_checksum_mismatch')
    bad_wal('partial_frame_at_the_end', lambda b: b[:-7], 'wal_partial_frame')

    def pgno_zero(b):
        at, _ = frame_at(b, 0)
        c = bytearray(b)
        c[at:at + 4] = b'\0\0\0\0'
        return rechain(bytes(c))
    bad_wal('page_number_zero', pgno_zero, 'wal_invalid_page_number')

    # a bad frame in the middle: the commit after it must not be used, even though main equals that later state
    db = make(BASE + ["UPDATE reservations SET reserved_bytes=111 WHERE state='ACTIVE'", "UPDATE reservations SET reserved_bytes=112 WHERE state='ACTIVE'", PASSIVE])
    raw = Path(db + '-wal').read_bytes()
    parsed = W.parse_wal(raw)
    check('fixture: two commits in the WAL', parsed['commits'] == 2, parsed['commits'])
    at, _ = frame_at(raw, parsed['valid_frames'] - 1)
    Path(db + '-wal').write_bytes(raw[:at + 100] + bytes([raw[at + 100] ^ 1]) + raw[at + 101:])
    res = see('bad_frame_before_the_last_commit', db, UNK, 'wal_checksum_mismatch', record_truth=False)
    check('bad_frame_before_the_last_commit: nothing after the bad frame was counted', res['wal']['commits'] == 1, res['wal'])

    # byte order: well-formed big-endian checksums, accepted by SQLite itself
    db = make(ops)
    os.unlink(db + '-shm')
    Path(db + '-wal').write_bytes(rechain(Path(db + '-wal').read_bytes(), big=True))
    res = see('big_endian_checksums', db, EQ, None, value=5111)
    check('big_endian_checksums: read as big-endian, SQLite agrees', res['wal']['big_endian_checksum'] is True and truth(db) == 5111, res['wal'])
    db = make(ops)
    raw = Path(db + '-wal').read_bytes()
    Path(db + '-wal').write_bytes(struct.pack('>I', W.MAGIC_BE) + raw[4:])
    see('magic_says_big_endian_checksums_are_little', db, UNK, 'wal_header_checksum_mismatch', record_truth=False)

    # other salts, the real shape: a checkpointed log restarted by the next write leaves frames of the old generation behind the new ones
    up = "UPDATE reservations SET reserved_bytes=%d WHERE state='ACTIVE'"
    db = make(BASE + GROW + [PASSIVE, up % 131])
    res = see('restarted_log_new_commit_not_in_main', db, UNK, 'page_differs')
    check('restarted_log_new_commit_not_in_main: old-generation frames are there and stop the walk', res['wal']['stop_reason'] == 'salt_mismatch' and res['wal']['bytes_after_stop'] > 0, res['wal'])
    boundary_matches('restarted_log_new_commit_not_in_main', db)
    db = make(BASE + GROW + [PASSIVE, up % 131, PASSIVE])
    res = see('restarted_log_new_commit_in_main', db, EQ, None, value=5131)
    check('restarted_log_new_commit_in_main: equal, with the old frames ignored', res['wal']['stop_reason'] == 'salt_mismatch' and res['wal']['bytes_after_stop'] > 0, res['wal'])
    boundary_matches('restarted_log_new_commit_in_main', db)

    # other salts in the middle: the state is the commit before it, as SQLite reads it.  main is built here to hold the first commit
    db = make(BASE + [up % 111, up % 112])
    raw = Path(db + '-wal').read_bytes()
    p_all = W.parse_wal(raw)
    check('fixture: two commits', p_all['commits'] == 2, p_all['commits'])
    frames_first = next(n for n in range(1, p_all['valid_frames'] + 1) if W.parse_wal(raw[:frame_at(raw, n)[0]])['commits'] == 1)
    first = W.parse_wal(raw[:frame_at(raw, frames_first)[0]])
    image = bytearray(Path(db).read_bytes())
    for pgno, off in first['overlay'].items():
        image[(pgno - 1) * first['page_size']:pgno * first['page_size']] = raw[off:off + first['page_size']]
    Path(db).write_bytes(bytes(image))
    os.unlink(db + '-shm')
    at, _ = frame_at(raw, frames_first)
    Path(db + '-wal').write_bytes(raw[:at + 8] + bytes([raw[at + 8] ^ 1]) + raw[at + 9:])
    res = see('frame_with_other_salts_hides_a_later_commit', db, EQ, None, value=5111)
    check('frame_with_other_salts_hides_a_later_commit: the stop is recorded, and SQLite stops at the same place', res['wal']['stop_reason'] == 'salt_mismatch' and truth(db) == 5111, res['wal'])
    CASES['frame_with_other_salts_hides_a_later_commit']['remaining_risk'] = 'damage to the salts of a frame looks like the normal end of a log: a later commit behind it cannot be told apart, by this prototype or by SQLite'

    # main not in WAL mode, other page size, not a database
    db = make(BASE)
    con = sqlite3.connect(db)
    con.execute("PRAGMA journal_mode=DELETE").fetchall()
    con.close()
    good = make(ops)
    shutil.copyfile(good + '-wal', db + '-wal')
    see('main_not_in_wal_mode', db, UNK, 'main_not_in_wal_mode', record_truth=False)
    db = make(ops)
    edit(db, 16, struct.pack('>H', 8192))
    see('page_size_differs', db, UNK, 'page_size_differs', record_truth=False)
    db = make(ops)
    edit(db, 0, b'Not a database!!')
    see('main_not_a_database', db, UNK, 'main_header_invalid', record_truth=False)
    db = make(ops)
    raw = bytearray(Path(db).read_bytes())
    Path(db).write_bytes(bytes(raw[:60]))
    see('main_shorter_than_its_header', db, UNK, 'main_header_invalid', record_truth=False)

    # the header's page count disagreeing, with an otherwise equal file: page 1 not in the WAL
    db = make(ROWS_BIG + ["UPDATE reservations SET reserved_bytes=120 WHERE reserved_bytes=100", PASSIVE])
    p = W.parse_wal(Path(db + '-wal').read_bytes())
    if 1 not in p['overlay']:
        n = struct.unpack('>I', Path(db).read_bytes()[28:32])[0]
        edit(db, 28, struct.pack('>I', n + 1))
        see('header_page_count_differs', db, UNK, 'main_header_page_count_differs', record_truth=False)
    else:
        check('fixture: page 1 outside the WAL for the header page count case', False, sorted(p['overlay']))

    # pairing: a WAL of another database
    db = make(BASE + ["UPDATE reservations SET reserved_bytes=222 WHERE state='ACTIVE'"])
    other = make(BASE + ["UPDATE reservations SET reserved_bytes=333 WHERE state='ACTIVE'", PASSIVE])
    shutil.copyfile(other + '-wal', db + '-wal')
    see('wal_of_another_database', db, UNK, 'page_differs', record_truth=False)
    # the limit of pairing: a WAL of another file whose committed pages equal this main is equal by construction; the format has nothing tying them
    db = make(ops)
    twin = tmpdir() + '/twin.sqlite3'
    shutil.copyfile(db, twin)
    shutil.copyfile(db + '-wal', twin + '-wal')
    res = see('wal_copied_from_an_identical_file', twin, EQ, None, record_truth=False)
    CASES['wal_copied_from_an_identical_file']['remaining_risk'] = 'the format holds no field tying a WAL to its main; pairing rests on the file names in one directory'
    check('pairing limit: equal is about the bytes only', res['status'] == EQ)


def s_boundaries():
    db = make(BASE)
    see('wal_empty', db, NA, 'no_wal_data', record_truth=False)
    check('wal_empty: fixture: the WAL exists with 0 bytes', os.path.getsize(db + '-wal') == 0)
    os.unlink(db + '-wal')
    see('wal_absent', db, NA, 'no_wal_data', record_truth=False)
    os.unlink(db)
    see('main_absent', db, UNK, 'main_absent', record_truth=False)
    ops = BASE + ["UPDATE reservations SET reserved_bytes=111 WHERE state='ACTIVE'", PASSIVE]

    db = make(ops)
    real = db + '.real'
    os.rename(db, real)
    os.symlink(real, db)
    see('main_is_a_symlink', db, UNK, 'read_problem', record_truth=False)
    db = make(ops)
    real = db + '-wal.real'
    os.rename(db + '-wal', real)
    os.symlink(real, db + '-wal')
    see('wal_is_a_symlink', db, UNK, 'read_problem', record_truth=False)
    db = make(ops)
    os.unlink(db + '-shm')
    os.symlink('/etc/passwd', db + '-shm')
    see('shm_is_a_symlink', db, UNK, 'read_problem', record_truth=False)
    db = make(ops)
    os.unlink(db + '-wal')
    os.mkfifo(db + '-wal')
    see('wal_is_a_fifo', db, UNK, 'read_problem', record_truth=False)
    base = tmpdir()
    os.mkdir(base + '/real')
    db = make(ops, base + '/real')
    os.symlink(base + '/real', base + '/link')
    see('a_parent_is_a_symlink', base + '/link/led.sqlite3', UNK, 'read_problem', record_truth=False)
    db = make(ops)
    os.chmod(db + '-wal', 0)
    see('wal_unreadable', db, UNK, 'read_problem', record_truth=False)
    db = make(ops)
    os.chmod(db, 0)
    see('main_unreadable', db, UNK, 'read_problem', record_truth=False)
    db = make(ops)
    d = os.path.dirname(db)
    os.chmod(d, 0)
    res = W.observe(db)
    os.chmod(d, 0o755)
    check('directory not searchable: unknown, not absent', res['status'] == UNK and res['reason'] == 'read_problem', res)
    for name, attr in (('wal_over_the_read_limit', 'MAX_WAL_BYTES'), ('main_over_the_read_limit', 'MAX_MAIN_BYTES')):
        db = make(ops)
        old = getattr(W, attr)
        # read_whole's limit is passed at the call, so the module constant is what a smaller limit changes
        setattr(W, attr, 10)
        try:
            see(name, db, UNK, 'read_problem', record_truth=False)
        finally:
            setattr(W, attr, old)
    for name, path in (('a_relative_path', 'led.sqlite3'), ('a_path_with_a_query', '/tmp/a?b.sqlite3'), ('a_dotted_path', '/tmp/x/../y.sqlite3')):
        res = W.observe(path)
        check('%s: refused, unknown' % name, res['status'] == UNK and res['reason'] == 'read_problem', res)
    db = make(["PRAGMA journal_mode=WAL", "PRAGMA wal_autocheckpoint=0", "CREATE TABLE other (x INT)", "INSERT INTO other VALUES (1)", PASSIVE])
    before = snapshot(db)
    res = W.observe(db)
    check('no reservations table: equal, the reading says so, no sum invented', res['status'] == EQ and res['reading']['tables'] == ['other'] and 'active_held_reserved_sum' not in res['reading'] and before == snapshot(db), res)


def s_static():
    src = Path(PROTO_PATH).read_text(encoding='utf-8')
    for tok in ("'w'", "'wb'", "'a'", "'ab'", "'x'", "'r+'", "os.remove", "os.unlink", "os.rename", "os.replace", "os.write", "os.open", "os.mkdir", "shutil", "tempfile", "wal_checkpoint", "PRAGMA", "INSERT", "UPDATE ", "DELETE", "VACUUM", "subprocess", "socket", "pickle", "write_bytes", "write_text", "mode=rw", ".commit("):
        check('static: %s not in the prototype' % tok, tok not in src)
    check('static: only rb opens', src.count("open(path, 'rb', buffering=0)") == 1 and src.count(' open(') == 1)
    check('static: one sqlite connect, the G2 URI', src.count('sqlite3.connect(') == 1 and "?mode=ro&immutable=1', uri=True" in src)
    check('static: ASCII only', src.isascii())
    for name in ('run_g2_preflight_fix1.py', 'remote_g2_preflight_fix1.py', 'run_g2_preflight.py', 'remote_g2_preflight.py'):
        check('static: %s does not use the prototype' % name, 'wal_page_compare' not in (HERE / name).read_text(encoding='utf-8'))
    # the checksum against bytes SQLite wrote
    db = make(BASE + ["UPDATE reservations SET reserved_bytes=111 WHERE state='ACTIVE'"])
    p = W.parse_wal(Path(db + '-wal').read_bytes())
    check('checksum: the chain holds on bytes SQLite wrote', p['ok'] and p['valid_frames'] > 0 and p['stop_reason'] == 'end_of_file', p)


def main(argv):
    for fn in (s_basic, s_release, s_multi_commit, s_tail, s_size, s_journal, s_during, s_format, s_boundaries, s_static):
        try:
            fn()
        except Exception:
            import traceback
            check('%s ran to its end' % fn.__name__, False, traceback.format_exc()[-1500:])
    failed = [c for c in CHECKS if not c['ok']]
    out = {'total': len(CHECKS), 'passed': len(CHECKS) - len(failed), 'failed': failed, 'python': sys.version, 'sqlite_version': sqlite3.sqlite_version, 'data': 'synthetic', 'cases': CASES, 'checks': [c['check'] for c in CHECKS]}
    print(json.dumps({'total': out['total'], 'passed': out['passed'], 'failed': [(c['check'], c['detail']) for c in failed]}, ensure_ascii=True, indent=0))
    if len(argv) > 1:
        Path(argv[1]).write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str), encoding='utf-8')
    return 0 if not failed else 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
