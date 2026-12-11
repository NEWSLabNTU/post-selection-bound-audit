"""CL v0.90: do the fixture tests bite?  Each mutation below weakens one defence in a temporary copy of the remote script;
the fixture tests must then fail.  Run on Linux (WSL):  python3 -B -I tests/mutation_check.py <out-json>
The real script is not changed; copies live in a temporary directory."""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
REMOTE = HERE / 'remote_c2r_0001_readonly.py'
TEST = HERE / 'tests' / 'test_remote_c2r_0001_readonly.py'
MUTATIONS = (
    ('allow-list refusal disabled', "    raise Refused('not on the read list: %s (resolves to %s)' % (path, real))", '    return real'),
    ('never-read names not checked', '    if os.path.basename(path) in NEVER_READ or name in NEVER_READ:', '    if False:'),
    ('identity pin disabled', '    return out\n\n\ndef run_dir():', '    return []\n\n\ndef run_dir():'),
    ('directory guard disabled', "        raise Refused('directory not on the read list: %s' % path)", '        pass'),
    ('non-regular files not refused', "        raise Refused('not a regular file: %s' % real)", '        pass'),
    ('old log window', "WINDOW = ('2026-10-30 23:45:00', '2026-10-31 00:10:00')", "WINDOW = ('2026-10-30 10:00:00', '2026-10-30 11:40:00')"),
    ('window not crossing midnight', "WINDOW = ('2026-10-30 23:45:00', '2026-10-31 00:10:00')", "WINDOW = ('2026-10-30 23:45:00', '2026-10-30 23:59:59')"),
    ('unit query without .scope', "'--user-unit=' + UNIT_FULL", "'--user-unit=' + UNIT"),
    ('unit state without .scope', "'show', UNIT_FULL, '-p', SCOPE_PROPS", "'show', UNIT, '-p', SCOPE_PROPS"),
    ('driver log not filtered by batch', "if not isinstance(row, dict) or row.get('batch_id') != BATCH:", 'if not isinstance(row, dict):'),
    ('ledger rows not filtered', "'token_rows': [r for r in res if r.get('token') == TOKEN]", "'token_rows': res"),
    ('receipt reference opened', "    norm = os.path.normpath(value)\n", "    norm = os.path.normpath(value)\n    read_capped(norm) if os.path.exists(norm) else None\n"),
    ('empty lifecycle field filled in', "res.update(fields=fields, blank_fields=", "fields['InvocationID'] = fields.get('InvocationID') or 'x'\n            res.update(fields=fields, blank_fields="),
    ('undetermined boot still queried', "    boot = ctx.get('failure_boot', 'undetermined')\n    if boot == 'undetermined':\n        emit(S, {'skipped': True, 'reason': 'failure_boot undetermined'})\n        return 'skipped'\n    base = ['journalctl', '--user',",
     "    boot = ctx.get('failure_boot', 'undetermined')\n    base = ['journalctl', '--user',"),
)


def main(argv):
    src = REMOTE.read_text(encoding='utf-8')
    rows = []
    for label, old, new in MUTATIONS:
        count = src.count(old)
        with tempfile.TemporaryDirectory(prefix='cl90_mut_') as tmp:
            root = Path(tmp)
            (root / 'tests').mkdir()
            shutil.copy(str(TEST), str(root / 'tests' / TEST.name))
            (root / REMOTE.name).write_text(src.replace(old, new, 1), encoding='utf-8')
            out = root / 'out'
            try:
                cp = subprocess.run([sys.executable, '-B', '-I', str(root / 'tests' / TEST.name), str(out)], capture_output=True,
                                    text=True, timeout=60)
            except subprocess.TimeoutExpired:  # e.g. the FIFO of scenario A blocks an unguarded open: the run hangs
                rows.append({'mutation': label, 'old_text_occurrences': count, 'result': 'test run hung, killed after 60 s',
                             'caught': count >= 1, 'first_failures': []})
                print('%s  %s  %s' % ('CAUGHT ' if rows[-1]['caught'] else 'MISSED ', label, rows[-1]['result']))
                continue
        lines = cp.stdout.splitlines()
        failed = [l[5:120] for l in lines if l.startswith('FAIL ')]
        result = lines[-1] if lines else 'no output: ' + cp.stderr[-300:]
        rows.append({'mutation': label, 'old_text_occurrences': count, 'result': result, 'caught': count >= 1 and bool(failed),
                     'first_failures': failed[:4]})
        print('%s  %s  %s' % ('CAUGHT ' if rows[-1]['caught'] else 'MISSED ', label, result))
    summary = {'remote_script_sha256': hashlib.sha256(REMOTE.read_bytes()).hexdigest(), 'mutations': len(rows),
               'caught': sum(r['caught'] for r in rows), 'rows': rows}
    Path(argv[1]).write_text(json.dumps(summary, indent=1, ensure_ascii=False), encoding='utf-8')
    print('RESULT %s %d/%d' % ('PASS' if all(r['caught'] for r in rows) else 'FAIL', summary['caught'], len(rows)))


if __name__ == '__main__':
    main(sys.argv)
