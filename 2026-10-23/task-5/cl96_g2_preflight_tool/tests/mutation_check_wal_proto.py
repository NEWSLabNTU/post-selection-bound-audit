"""CL v0.96 WAL prototype: do the fixture tests bite?  Each mutation weakens one defence in a temporary copy; the tests must then fail.  An unchanged copy
must pass, or a catch means nothing.  Run on Linux (WSL), inside the private tmpfs (and so apart from other sessions' processes):
tests/wsl_private_tmpfs.sh python3 -B -I tests/mutation_check_wal_proto.py <out-json>
The real prototype is not changed."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
PROTO = HERE / 'wal_page_compare_proto.py'
TEST = HERE / 'tests' / 'test_wal_page_compare_proto.py'
MUTATIONS = (
    # format
    ('magic not checked', "    if magic not in (MAGIC_LE, MAGIC_BE):\n", "    if False:\n"),
    ('version not checked', "    if version != WAL_VERSION:\n", "    if False:\n"),
    ('page size not checked', "    if page_size < 512 or page_size > 65536 or page_size & (page_size - 1):\n", "    if False:\n"),
    ('page size power of two not checked', "page_size > 65536 or page_size & (page_size - 1):", "page_size > 65536:"),
    ('header checksum not checked', "    if (s0, s1) != (c1, c2):\n", "    if False:\n"),
    ('byte order ignored', "    big = magic == MAGIC_BE\n", "    big = False\n"),
    ('byte order reversed', "    big = magic == MAGIC_BE\n", "    big = magic != MAGIC_BE\n"),
    ('checksum sum order wrong', "        s0 = (s0 + words[i] + s1) & 0xffffffff\n        s1 = (s1 + words[i + 1] + s0) & 0xffffffff\n", "        s1 = (s1 + words[i + 1] + s0) & 0xffffffff\n        s0 = (s0 + words[i] + s1) & 0xffffffff\n"),
    ('salts not compared', "        if (fs1, fs2) != (salt1, salt2):\n", "        if False:\n"),
    ('page number 0 not refused', "        if pgno == 0:\n", "        if False:\n"),
    ('frame checksum not compared', "        if (next0, next1) != (f1, f2):\n", "        if False:\n"),
    ('walks past a bad frame', "            stop = 'checksum_mismatch'\n            break\n", "            s0, s1 = f1, f2\n            offset += frame_size\n            continue\n"),
    ('walks past other salts', "            stop = 'salt_mismatch'\n            break\n", "            stop = 'salt_mismatch'\n            offset += frame_size\n            continue\n"),
    ('checksum chain not carried', "        s0, s1 = next0, next1\n", ""),
    ('checksum leaves out the page', "wal_checksum(data[offset:offset + 8] + data[offset + FRAME_HEADER:offset + frame_size], s0, s1, big)", "wal_checksum(data[offset:offset + 8], s0, s1, big)"),
    ('partial frame ignored', "            stop = 'partial_frame'\n            break\n", "            break\n"),
    # commit boundary
    ('uncommitted tail mixed in', "    return {'ok': True, 'big_endian_checksum': big,", "    committed.update(pending)\n    return {'ok': True, 'big_endian_checksum': big,"),
    ('every frame taken as a commit', "        if n_after > 0:\n", "        if True:\n"),
    ('first version of a page kept', "            committed.update(pending)\n", "            committed.update({k: v for k, v in pending.items() if k not in committed})\n"),
    ('first commit size kept', "            n_pages = n_after\n", "            n_pages = n_pages or n_after\n"),
    ('hard stops not an unknown', "    if parsed['stop_reason'] in HARD_STOPS:\n", "    if False:\n"),
    ('no commit not an unknown', "    if parsed['commits'] == 0:\n", "    if False:\n"),
    # main
    ('main header not checked', "    if len(main) < DB_HEADER or main[:16] != DB_MAGIC:\n", "    if False:\n"),
    ('page size of main not compared', "    if page_size != parsed['page_size']:\n", "    if False:\n"),
    ('WAL mode of main not checked', "    if main[18] != 2 or main[19] != 2:\n", "    if False:\n"),
    ('length not compared', "    if len(main) != want:\n", "    if False:\n"),
    ('only a too short main refused', "    if len(main) != want:\n", "    if len(main) < want:\n"),
    ('only a too long main refused', "    if len(main) != want:\n", "    if len(main) > want:\n"),
    ('header page count not compared', "    if change == valid_for and in_header != parsed['committed_pages']:\n", "    if False:\n"),
    ('pages not compared', "        if main[(pgno - 1) * page_size:pgno * page_size] != wal[at:at + page_size]:\n", "        if False:\n"),
    ('only the first page compared', "    for pgno in sorted(parsed['overlay']):\n", "    for pgno in sorted(parsed['overlay'])[:1]:\n"),
    # states and links
    ('non-empty journal ignored', "        if before['-journal'] is not None and before['-journal']['st_size'] > 0:\n", "        if False:\n"),
    ('empty journal refused', "before['-journal']['st_size'] > 0:", "before['-journal']['st_size'] >= 0:"),
    ('no WAL called equal', "            out.update(status=NOT_APPLICABLE, reason='no_wal_data')\n", "            out.update(status=EQUIVALENT, reason='no_wal_data')\n"),
    ('symlink components allowed', "            raise Refused('symlink component: %s' % cur)\n", "            pass\n"),
    ('side files may be links', "    if not stat.S_ISREG(s.st_mode):\n        raise Refused('not a regular file: %s' % path)\n", ""),
    ('read limit not applied', "    if expect['st_size'] > limit:\n", "    if False:\n"),
    ('inode not checked at the open', "        if (st.st_dev, st.st_ino) != (expect['st_dev'], expect['st_ino']):\n", "        if False:\n"),
    ('odd paths opened', "        if not db.startswith('/') or os.path.normpath(db) != db or re.search(r'[?#%]', db):\n", "        if False:\n"),
    # the one observation
    ('bytes not read again', "        if again != digests or after != before:\n", "        if after != before:\n"),
    ('stat not read again', "        if again != digests or after != before:\n", "        if again != digests:\n"),
    ('nothing compared afterwards', "        if again != digests or after != before:\n", "        if False:\n"),
    ('shm left out of the stability set', "SIDES = ('', '-wal', '-shm', '-journal')", "SIDES = ('', '-wal', '-journal')"),
    ('journal left out of the stability set', "SIDES = ('', '-wal', '-shm', '-journal')", "SIDES = ('', '-wal', '-shm')"),
    ('ctime not in the stat', "STAT_KEYS = ('st_dev', 'st_ino', 'st_size', 'st_mtime_ns', 'st_ctime_ns', 'st_mode')", "STAT_KEYS = ('st_dev', 'st_ino', 'st_size', 'st_mtime_ns', 'st_mode')"),
    ('mtime and ctime not in the stat', "STAT_KEYS = ('st_dev', 'st_ino', 'st_size', 'st_mtime_ns', 'st_ctime_ns', 'st_mode')", "STAT_KEYS = ('st_dev', 'st_ino', 'st_size', 'st_mode')"),
    ('inode not in the stat', "STAT_KEYS = ('st_dev', 'st_ino', 'st_size', 'st_mtime_ns', 'st_ctime_ns', 'st_mode')", "STAT_KEYS = ('st_dev', 'st_size', 'st_mtime_ns', 'st_ctime_ns', 'st_mode')"),
    ('reading given on a difference', "        if not cmp_row['equal']:\n            out.update(reason=cmp_row['reason'], note=UNKNOWN_NOTE)\n            return out\n", "        if not cmp_row['equal']:\n            out.update(reason=cmp_row['reason'], note=UNKNOWN_NOTE, reading=query_view(db))\n            return out\n"),
    ('reading kept after a change', "            out.update(reason='changed_during_observation', note=UNKNOWN_NOTE)\n", "            out.update(reason='changed_during_observation', note=UNKNOWN_NOTE, reading=reading)\n"),
    ('another URI', "'?mode=ro&immutable=1', uri=True", "'?mode=ro', uri=True"),
    # wording
    ('direction claimed', "UNKNOWN_NOTE = 'unknown says nothing about direction: the WAL may add, release or delete reservations'", "UNKNOWN_NOTE = 'a reservation is missing from the main file'"),
    ('checkpoint claimed', "CONCLUSION = 'under the listed premises and within this observation, the main file is equivalent to this committed state; this does not say a checkpoint happened'", "CONCLUSION = 'the WAL has been checkpointed'"),
)


def run_one(label, old, new, tmp):
    src = PROTO.read_text(encoding='utf-8')
    if src.count(old) != 1:
        return {'mutation': label, 'caught': False, 'error': 'pattern occurs %d times' % src.count(old)}
    target = Path(tmp) / 'mut_proto.py'
    target.write_text(src.replace(old, new), encoding='utf-8')
    env = dict(os.environ, CL96_PROTO_UNDER_TEST=str(target))
    cp = subprocess.run([sys.executable, '-B', '-I', str(TEST)], capture_output=True, env=env, timeout=500)
    return {'mutation': label, 'caught': cp.returncode != 0, 'rc': cp.returncode}


def main(argv):
    tmp = tempfile.mkdtemp(dir=os.environ.get('TMPDIR', '/tmp'))
    marker = "EQUIVALENT, UNKNOWN, NOT_APPLICABLE ="
    control = run_one('control: an unchanged copy', marker, marker, tmp)
    rows = []
    for label, old, new in MUTATIONS:
        rows.append(run_one(label, old, new, tmp))
        sys.stderr.write('%s %s\n' % ('caught' if rows[-1]['caught'] else 'MISSED', label))
        sys.stderr.flush()
    shutil.rmtree(tmp, ignore_errors=True)
    missed = [r for r in rows if not r['caught']]
    res = {'total': len(rows), 'caught': len(rows) - len(missed), 'missed': missed, 'control': control, 'control_failed': control['caught'], 'rows': rows}
    Path(argv[1]).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({k: res[k] for k in ('total', 'caught', 'missed', 'control_failed')}, ensure_ascii=True, indent=0))
    return 0 if not missed and not control['caught'] else 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
