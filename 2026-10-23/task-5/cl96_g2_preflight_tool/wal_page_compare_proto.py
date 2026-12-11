"""CL v0.96 WAL page-comparison LOCAL PROTOTYPE (approval note aef30257...).  Not part of G2: no runner imports it, no stdin carries it, it
has never run on the server, and nothing here releases a gate.  It answers one narrow question: is the main database file equivalent to the
last confirmable committed state of its -wal, under the premises of WAL_PAGE_COMPARE_ALGORITHM.md and within one observation?

The result is one of:
  equivalent_under_listed_premises  every page of the last committed state that the WAL holds equals the main file, and the main file's length
                                    is the committed page count times the page size.  Not a statement that a checkpoint happened.
  unknown                           everything else: different pages, a bad frame, no commit boundary, an unsupported state, a change during the
                                    observation.  Different does NOT mean more reservation: a WAL can as well release or delete one.
  not_applicable_no_wal_data        no -wal, or an empty one: nothing for this comparison to look at (a non-empty journal is still unknown).

Not a recovery tool: it does not parse the B-tree, does not compute a reservation from pages, does not copy, checkpoint or write anything.  The
format rules follow https://www.sqlite.org/fileformat.html#walformat ; this algorithm is written here and is not a method certified by SQLite.

One observation: lstat of the four files; the whole main and WAL read once; comparison on exactly those bytes; only if equal, the fixed SELECTs
through the same URI as G2 fix1; then both files read again and all four lstat'ed again.  Any difference makes the whole result unknown and no
reading is given.  Without locks this is evidence, not proof, that nothing changed in between: that remaining risk is listed, not closed."""
import hashlib
import os
import re
import stat
import struct
import sys

EQUIVALENT, UNKNOWN, NOT_APPLICABLE = 'equivalent_under_listed_premises', 'unknown', 'not_applicable_no_wal_data'
KIB = 1024
MAX_MAIN_BYTES = 256 * KIB * KIB
MAX_WAL_BYTES = 256 * KIB * KIB
WAL_HEADER = 32
FRAME_HEADER = 24
MAGIC_LE, MAGIC_BE = 0x377f0682, 0x377f0683
WAL_VERSION = 3007000
DB_MAGIC = b'SQLite format 3\x00'
DB_HEADER = 100
SIDES = ('', '-wal', '-shm', '-journal')
STAT_KEYS = ('st_dev', 'st_ino', 'st_size', 'st_mtime_ns', 'st_ctime_ns', 'st_mode')
HARD_STOPS = ('checksum_mismatch', 'partial_frame', 'invalid_page_number')
CONCLUSION = 'under the listed premises and within this observation, the main file is equivalent to this committed state; this does not say a checkpoint happened'
UNKNOWN_NOTE = 'unknown says nothing about direction: the WAL may add, release or delete reservations'


class Refused(ValueError):
    pass


def wal_checksum(data, s0, s1, big):
    """The running checksum of the format: over 32-bit words taken in pairs, in the byte order the magic names, sums modulo 2**32."""
    words = struct.unpack(('>' if big else '<') + '%dI' % (len(data) // 4), data)
    for i in range(0, len(words), 2):
        s0 = (s0 + words[i] + s1) & 0xffffffff
        s1 = (s1 + words[i + 1] + s0) & 0xffffffff
    return s0, s1


def parse_wal(data):
    """Header, then frames in order, stopping for good at the first frame that is not valid: nothing beyond it is ever looked at.  A frame counts
    only if its salts are the header's, its page number is not 0 and the checksum chain from the header through it holds.  Returns the last commit
    boundary, the last version of each page at or before that boundary, and what lay after it."""
    if len(data) < WAL_HEADER:
        return {'ok': False, 'reason': 'wal_header_short'}
    magic, version, page_size, ckpt_seq, salt1, salt2, c1, c2 = struct.unpack('>8I', data[:WAL_HEADER])
    if magic not in (MAGIC_LE, MAGIC_BE):
        return {'ok': False, 'reason': 'wal_magic_unknown'}
    big = magic == MAGIC_BE
    if version != WAL_VERSION:
        return {'ok': False, 'reason': 'wal_version_unsupported', 'version': version}
    if page_size < 512 or page_size > 65536 or page_size & (page_size - 1):
        return {'ok': False, 'reason': 'wal_page_size_invalid', 'page_size': page_size}
    s0, s1 = wal_checksum(data[:24], 0, 0, big)
    if (s0, s1) != (c1, c2):
        return {'ok': False, 'reason': 'wal_header_checksum_mismatch'}
    frame_size = FRAME_HEADER + page_size
    pending, committed, offset, frames, commits, last_frame, n_pages = {}, {}, WAL_HEADER, 0, 0, 0, None
    stop = 'end_of_file'
    while offset < len(data):
        if len(data) - offset < frame_size:
            stop = 'partial_frame'
            break
        pgno, n_after, fs1, fs2, f1, f2 = struct.unpack('>6I', data[offset:offset + FRAME_HEADER])
        if (fs1, fs2) != (salt1, salt2):
            stop = 'salt_mismatch'
            break
        if pgno == 0:
            stop = 'invalid_page_number'
            break
        next0, next1 = wal_checksum(data[offset:offset + 8] + data[offset + FRAME_HEADER:offset + frame_size], s0, s1, big)
        if (next0, next1) != (f1, f2):
            stop = 'checksum_mismatch'
            break
        s0, s1 = next0, next1
        frames += 1
        pending[pgno] = offset + FRAME_HEADER
        if n_after > 0:
            committed.update(pending)
            pending = {}
            commits += 1
            last_frame = frames
            n_pages = n_after
        offset += frame_size
    return {'ok': True, 'big_endian_checksum': big, 'page_size': page_size, 'checkpoint_sequence': ckpt_seq, 'salts': [salt1, salt2], 'valid_frames': frames, 'commits': commits,
            'last_commit_frame': last_frame, 'committed_pages': n_pages, 'overlay': committed, 'uncommitted_tail_frames': frames - last_frame, 'stop_reason': stop,
            'bytes_after_stop': len(data) - offset}


def compare_main(main, parsed, wal):
    """main against the last commit: header state, length = committed pages x page size, then each page the WAL holds at or below the committed size."""
    if parsed['stop_reason'] in HARD_STOPS:
        return {'equal': False, 'reason': 'wal_' + parsed['stop_reason']}
    if parsed['commits'] == 0:
        return {'equal': False, 'reason': 'no_confirmable_commit'}
    if len(main) < DB_HEADER or main[:16] != DB_MAGIC:
        return {'equal': False, 'reason': 'main_header_invalid'}
    raw_size = struct.unpack('>H', main[16:18])[0]
    page_size = 65536 if raw_size == 1 else raw_size
    if page_size != parsed['page_size']:
        return {'equal': False, 'reason': 'page_size_differs', 'main_page_size': page_size, 'wal_page_size': parsed['page_size']}
    if main[18] != 2 or main[19] != 2:
        return {'equal': False, 'reason': 'main_not_in_wal_mode', 'write_version': main[18], 'read_version': main[19]}
    want = parsed['committed_pages'] * page_size
    if len(main) != want:
        return {'equal': False, 'reason': 'main_length_differs', 'main_bytes': len(main), 'committed_bytes': want}
    change, in_header, valid_for = struct.unpack('>I', main[24:28])[0], struct.unpack('>I', main[28:32])[0], struct.unpack('>I', main[92:96])[0]
    if change == valid_for and in_header != parsed['committed_pages']:
        return {'equal': False, 'reason': 'main_header_page_count_differs', 'in_header': in_header, 'committed_pages': parsed['committed_pages']}
    compared, different = 0, []
    for pgno in sorted(parsed['overlay']):
        if pgno > parsed['committed_pages']:
            continue
        at = parsed['overlay'][pgno]
        compared += 1
        if main[(pgno - 1) * page_size:pgno * page_size] != wal[at:at + page_size]:
            different.append(pgno)
    if different:
        return {'equal': False, 'reason': 'page_differs', 'pages_compared': compared, 'pages_different': len(different), 'first_different_page': different[0], 'note': UNKNOWN_NOTE}
    return {'equal': True, 'reason': None, 'pages_compared': compared}


def check_components(path):
    cur, s = '', None
    for part in path.split('/')[1:]:
        cur += '/' + part
        s = os.lstat(cur)
        if stat.S_ISLNK(s.st_mode):
            raise Refused('symlink component: %s' % cur)
    return s


def stat_row(path):
    """All the stat fields, or None if confirmed absent; a link or any other failure raises."""
    try:
        s = os.lstat(path)
    except FileNotFoundError:
        return None
    if not stat.S_ISREG(s.st_mode):
        raise Refused('not a regular file: %s' % path)
    return {k: getattr(s, k) for k in STAT_KEYS}


def stats_of(db):
    return {s: stat_row(db + s) for s in SIDES}


def read_whole(path, limit, expect):
    """The whole file once, bounded by the size lstat saw; the open must be that inode and no byte may follow."""
    if expect['st_size'] > limit:
        raise Refused('over the read limit: %s' % path)
    chunks, got = [], 0
    with open(path, 'rb', buffering=0) as fh:
        st = os.fstat(fh.fileno())
        if (st.st_dev, st.st_ino) != (expect['st_dev'], expect['st_ino']):
            raise Refused('changed between its check and its open: %s' % path)
        while got < expect['st_size']:
            block = fh.read(min(1 << 20, expect['st_size'] - got))
            if not block:
                break
            chunks.append(block)
            got += len(block)
        extra = fh.read(1)
    if got != expect['st_size'] or extra:
        raise Refused('length moved during the read: %s' % path)
    return b''.join(chunks)


def query_view(db):
    """The fixed SELECTs of G2 fix1, same URI.  Asked only after an equal comparison, where main alone and main plus WAL are one state, so the answer
    does not depend on whether this SQLite build's immutable open reads the WAL."""
    import sqlite3
    con = sqlite3.connect('file:' + db + '?mode=ro&immutable=1', uri=True, isolation_level=None)
    try:
        tables = sorted(r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'"))
        out = {'tables': tables, 'sqlite_version': sqlite3.sqlite_version}
        if 'reservations' in tables:
            out['active_held_reserved_sum'] = con.execute("SELECT COALESCE(SUM(reserved_bytes),0) FROM reservations WHERE state IN ('ACTIVE','HELD')").fetchone()[0]
            out['active_held_unwritten_sum'] = con.execute("SELECT COALESCE(SUM(MAX(reserved_bytes-actual_written_bytes,0)),0) FROM reservations WHERE state IN ('ACTIVE','HELD')").fetchone()[0]
        return out
    finally:
        con.close()


def public_wal(parsed):
    return {k: v for k, v in parsed.items() if k != 'overlay'}


def observe(db, on_stage=None):
    """One observation of one database.  on_stage is for the fixtures only: it lets a test act at a named moment."""
    stage = on_stage or (lambda name: None)
    out = {'path': db, 'status': UNKNOWN, 'reason': None, 'reading': None, 'python': sys.version}
    try:
        if not db.startswith('/') or os.path.normpath(db) != db or re.search(r'[?#%]', db):
            raise Refused('not a path this prototype opens: %r' % (db,))
        try:
            check_components(db)
        except FileNotFoundError:
            out['reason'] = 'main_absent'
            return out
        before = stats_of(db)
        out['stat_before'] = before
        if before['-journal'] is not None and before['-journal']['st_size'] > 0:
            out['reason'] = 'rollback_journal_nonempty'
            return out
        if before['-wal'] is None or before['-wal']['st_size'] == 0:
            out.update(status=NOT_APPLICABLE, reason='no_wal_data')
            return out
        main = read_whole(db, MAX_MAIN_BYTES, before[''])
        wal = read_whole(db + '-wal', MAX_WAL_BYTES, before['-wal'])
        digests = (hashlib.sha256(main).hexdigest(), hashlib.sha256(wal).hexdigest())
        out.update(main_sha256=digests[0], wal_sha256=digests[1])
        stage('after_read')
        parsed = parse_wal(wal)
        if not parsed['ok']:
            out.update(reason=parsed['reason'], wal=parsed, note=UNKNOWN_NOTE)
            return out
        out['wal'] = public_wal(parsed)
        cmp_row = compare_main(main, parsed, wal)
        out['comparison'] = cmp_row
        if not cmp_row['equal']:
            out.update(reason=cmp_row['reason'], note=UNKNOWN_NOTE)
            return out
        stage('after_compare')
        reading = query_view(db)
        stage('after_query')
        try:
            again = (hashlib.sha256(read_whole(db, MAX_MAIN_BYTES, before[''])).hexdigest(), hashlib.sha256(read_whole(db + '-wal', MAX_WAL_BYTES, before['-wal'])).hexdigest())
            after = stats_of(db)
        except (Refused, OSError) as exc:  # the second look could not even be made as the first was: the files moved
            out.update(reason='changed_during_observation', second_read_error=repr(exc), note=UNKNOWN_NOTE)
            return out
        out['stat_after'] = after
        if again != digests or after != before:
            out.update(reason='changed_during_observation', note=UNKNOWN_NOTE)
            return out
        out.update(status=EQUIVALENT, reason=None, reading=reading, conclusion=CONCLUSION)
        return out
    except Exception as exc:
        out.update(status=UNKNOWN, reason='read_problem', reading=None, error=repr(exc), note=UNKNOWN_NOTE)
        return out
