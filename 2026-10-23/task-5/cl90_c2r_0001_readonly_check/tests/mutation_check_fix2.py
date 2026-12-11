"""CL v0.90 P1 second fix: do the fixture tests bite?  Each mutation below weakens one defence in a temporary copy of the
remote script; the fixture tests must then fail.  Run on Linux (WSL), inside the private tmpfs:
tests/wsl_private_tmpfs_fix1.sh python3 -B -I tests/mutation_check_fix2.py <out-json>
The real script is not changed; copies live in a temporary directory."""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
REMOTE = HERE / 'remote_c2r_0001_readonly_fix2.py'
TEST = HERE / 'tests' / 'test_remote_c2r_0001_readonly_fix2.py'
MUTATIONS = (
    # the 14 of the old check
    ('allow-list refusal disabled', "        raise Refused('not on the read list: %s' % path)", '        pass'),
    ('never-read names not checked', '    if name in NEVER_READ:\n        raise Refused', "    if False:\n        raise Refused"),
    ('identity pin disabled', '    return out\n\n\ndef run_dir():', '    return []\n\n\ndef run_dir():'),
    ('directory guard disabled', "        raise Refused('directory not on the read list: %s' % path)", '        pass'),
    ('non-regular files not refused', "        raise Refused('not a regular file: %s' % path)", '        pass'),
    ('old log window', "WINDOW = ('2026-10-30 23:45:00', '2026-10-31 00:10:00')", "WINDOW = ('2026-10-30 10:00:00', '2026-10-30 11:40:00')"),
    ('window not crossing midnight', "WINDOW = ('2026-10-30 23:45:00', '2026-10-31 00:10:00')", "WINDOW = ('2026-10-30 23:45:00', '2026-10-30 23:59:59')"),
    ('unit query without .scope', "'--user-unit=' + UNIT_FULL", "'--user-unit=' + UNIT"),
    ('unit state without .scope', "'show', UNIT_FULL, '-p', SCOPE_PROPS", "'show', UNIT, '-p', SCOPE_PROPS"),
    ('driver log not filtered by batch', "if not isinstance(row, dict) or row.get('batch_id') != BATCH:", 'if not isinstance(row, dict):'),
    ('ledger rows not filtered', "rows = [r for r in res if r.get('token') == TOKEN]", 'rows = res'),
    ('receipt reference opened', "    norm = os.path.normpath(value)\n", "    norm = os.path.normpath(value)\n    read_capped(norm) if os.path.exists(norm) else None\n"),
    ('empty lifecycle field filled in', "            res.update(fields=fields, blank_fields=", "            fields['InvocationID'] = fields.get('InvocationID') or 'x'\n            res.update(fields=fields, blank_fields="),
    ('undetermined boot still queried', "    boot = ctx.get('failure_boot', 'undetermined')\n    if boot == 'undetermined':\n        emit(S, {'skipped': True, 'state': NOT_CHECKED, 'reason': 'failure_boot undetermined'})\n        return 'skipped'\n    base = ['journalctl', '--user',",
     "    boot = ctx.get('failure_boot', 'undetermined')\n    base = ['journalctl', '--user',"),
    # fix note item 1
    ('a symlink component is not refused', "            raise Refused('unauthorized symlink component: %s' % cur)", '            pass'),
    ('file guard follows links', "    s = check_components(path)\n    if not stat.S_ISREG(s.st_mode):", "    s = os.stat(path)\n    if not stat.S_ISREG(s.st_mode):"),
    ('directory guard follows links', "    s = check_components(path)\n    if not stat.S_ISDIR(s.st_mode):", "    s = os.stat(path)\n    if not stat.S_ISDIR(s.st_mode):"),
    ('ledger socket path not verified', "    if not stat.S_ISSOCK(check_components(ENDPOINT['path']).st_mode):", "    if not stat.S_ISSOCK(os.stat(ENDPOINT['path']).st_mode):"),
    # fix note item 2
    ('directory listing not capped', "            if len(names) >= LISTING_LIMIT:", '            if False:'),
    ('walk not capped in total', "            if len(rows) >= LISTING_LIMIT:", '            if False:'),
    ('named rows not capped', "'matches': matches[:NAMED_ROWS_CAP]", "'matches': matches"),
    ('hash files not capped', "if files_hashed >= HASH_FILES_CAP or bytes_read >= SHA_TOTAL_CAP:", 'if bytes_read >= SHA_TOTAL_CAP:'),
    ('hash bytes not capped', "if files_hashed >= HASH_FILES_CAP or bytes_read >= SHA_TOTAL_CAP:", 'if files_hashed >= HASH_FILES_CAP:'),
    ('sum over examined entries called whole', "'logical_bytes_sum_files': logical if whole else None", "'logical_bytes_sum_files': logical"),
    # fix note item 3
    ('failed listing written as absent', "            listing.update(state=state_of(exc), reason=repr(exc))", "            listing.update(state=ABSENT, reason=repr(exc))"),
    ('unreadable path written as absent', "        return dict(err(exc), exists=None)", "        return {'state': ABSENT, 'exists': False}"),
    ('truncated listing written as absent', "        elif listing['complete']:\n            state, exists = ABSENT, False", "        elif True:\n            state, exists = ABSENT, False"),
    ('every OS error called absent', "    if isinstance(exc, FileNotFoundError):\n        return ABSENT", "    if isinstance(exc, OSError):\n        return ABSENT"),
    # fix note items 4 and 5
    ('timedatectl back in the whitelist', "WHITELIST = (('nvidia-smi',), ('date',),", "WHITELIST = (('nvidia-smi',), ('date',), ('timedatectl', 'show'),"),
    ('stderr scope label removed', "                                                     scope=STDERR_SCOPE % BATCH))", "                                                     ))"),
    # fix2 note item 1
    ('summary ignores unfinished items', "'complete': not reason_counts and listing_whole})", "'complete': listing_whole})"),
    ('summary ignores the listing', "'complete': not reason_counts and listing_whole})", "'complete': not reason_counts})"),
    ('over-budget reason lost', "res['incomplete_reason'] = 'over_remaining_budget' if res['size'] <= SHA_CAP else 'over_file_cap'", "res['incomplete_reason'] = 'over_cap'"),
    ('unfinished item not noted', "                note_incomplete(name, res['incomplete_reason'])", '                pass'),
    # fix2 note item 2
    ('read loop without a byte limit', "            while got < s.st_size:\n                block = fh.read(min(1 << 20, s.st_size - got))", "            while True:\n                block = fh.read(1 << 20)"),
    ('read without a SHA not counted in the budget', "            bytes_read += res['bytes_read']\n", "            bytes_read += res['bytes_read'] if res['sha_state'] == 'complete' else 0\n"),
    ('budget counts the size, not the bytes read', "            bytes_read += res['bytes_read']\n", "            bytes_read += res.get('size', 0)\n"),
    ('growth published as a whole-file SHA', "    changed = (after.st_size != s.st_size or after.st_mtime_ns != s.st_mtime_ns or got != s.st_size)", "    changed = after.st_size < s.st_size or got != s.st_size"),
    ('truncation published as a whole-file SHA', "    changed = (after.st_size != s.st_size or after.st_mtime_ns != s.st_mtime_ns or got != s.st_size)", "    changed = after.st_size > s.st_size or (after.st_size == s.st_size and after.st_mtime_ns != s.st_mtime_ns)"),
    ('same-size rewrite published as a whole-file SHA', "    changed = (after.st_size != s.st_size or after.st_mtime_ns != s.st_mtime_ns or got != s.st_size)", "    changed = after.st_size != s.st_size or got != s.st_size"),
    ('read failure published as a SHA', "out.update(err(exc), sha256=None, complete=False, bytes_read=got,", "out.update(err(exc), sha256=h.hexdigest(), complete=True, bytes_read=got,"),
    ('read failure loses the bytes read', "out.update(err(exc), sha256=None, complete=False, bytes_read=got,", "out.update(err(exc), sha256=None, complete=False, bytes_read=0,"),
    ('fixed read moved under the reader still called complete', "'complete': not hit and not changed, 'cap_hit': hit,", "'complete': not hit, 'cap_hit': hit,"),
)


def merge(out, parts):
    """The slices run as separate foreground calls (each under the 600 s limit); one summary of all of them."""
    rows, shas = [], set()
    for part in parts:
        doc = json.loads(Path(part).read_text(encoding='utf-8'))
        rows.extend(doc['rows'])
        shas.add(doc['remote_script_sha256'])
    summary = {'remote_script_sha256': sorted(shas), 'mutations': len(rows), 'defined': len(MUTATIONS),
               'caught': sum(r['caught'] for r in rows), 'rows': rows}
    Path(out).write_text(json.dumps(summary, indent=1, ensure_ascii=False), encoding='utf-8')
    ok = len(rows) == len(MUTATIONS) and all(r['caught'] for r in rows) and shas == {hashlib.sha256(REMOTE.read_bytes()).hexdigest()}
    print('RESULT %s %d/%d' % ('PASS' if ok else 'FAIL', summary['caught'], len(MUTATIONS)))


def main(argv):
    """argv: <out-json> [<start> <stop>]; or: merge <out-json> <part-json>..."""
    if argv[1] == 'merge':
        return merge(argv[2], argv[3:])
    src = REMOTE.read_text(encoding='utf-8')
    rows = []
    start, stop = (int(argv[2]), int(argv[3])) if len(argv) == 4 else (0, len(MUTATIONS))
    for label, old, new in MUTATIONS[start:stop]:
        count = src.count(old)
        with tempfile.TemporaryDirectory(prefix='cl90_mut_') as tmp:
            root = Path(tmp)
            (root / 'tests').mkdir()
            shutil.copy(str(TEST), str(root / 'tests' / TEST.name))
            (root / REMOTE.name).write_text(src.replace(old, new, 1), encoding='utf-8')
            out = root / 'out'
            try:
                cp = subprocess.run([sys.executable, '-B', '-I', str(root / 'tests' / TEST.name), str(out)], capture_output=True,
                                    text=True, timeout=90)
            except subprocess.TimeoutExpired:  # e.g. the FIFO of scenario A blocks an unguarded open: the run hangs
                rows.append({'mutation': label, 'old_text_occurrences': count, 'result': 'test run hung, killed after 90 s',
                             'caught': count >= 1, 'first_failures': []})
                print('%s  %s  %s' % ('CAUGHT ' if rows[-1]['caught'] else 'MISSED ', label, rows[-1]['result']), flush=True)
                continue
        lines = cp.stdout.splitlines()
        failed = [l[5:120] for l in lines if l.startswith('FAIL ')]
        result = lines[-1] if lines else 'no output: ' + cp.stderr[-300:]
        rows.append({'mutation': label, 'old_text_occurrences': count, 'result': result, 'caught': count >= 1 and bool(failed),
                     'first_failures': failed[:4]})
        print('%s  %s  %s' % ('CAUGHT ' if rows[-1]['caught'] else 'MISSED ', label, result), flush=True)
    summary = {'remote_script_sha256': hashlib.sha256(REMOTE.read_bytes()).hexdigest(), 'mutations': len(rows),
               'caught': sum(r['caught'] for r in rows), 'rows': rows}
    Path(argv[1]).write_text(json.dumps(summary, indent=1, ensure_ascii=False), encoding='utf-8')
    print('RESULT %s %d/%d' % ('PASS' if all(r['caught'] for r in rows) else 'FAIL', summary['caught'], len(rows)))


if __name__ == '__main__':
    main(sys.argv)
