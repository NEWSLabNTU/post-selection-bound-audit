"""CL539: build the watcher v5.2 and drill v2 candidates (not run).  Reason first: checks/s15_watch_v5_2.reason.txt."""
import ast
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent


def derive(src, dst, pairs):
    old = (H / src).read_bytes().decode('utf-8')
    new = old
    for a, b in pairs:
        assert new.count(a) == 1, (src, a)
        new = new.replace(a, b)
    ast.parse(new)
    with open(H / dst, 'xb') as f:
        f.write(new.encode('utf-8'))
    with open(H / ('records/s15_%s.diff' % pathlib.PurePosixPath(dst).name), 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(difflib.unified_diff(old.splitlines(), new.splitlines(), src, dst, lineterm='', n=0)) + '\n')
    print('CANDIDATE %s %s' % (hashlib.sha256(new.encode('utf-8')).hexdigest(), dst))


derive('remote/watch_v5_1.py', 'remote/watch_v5_2.py', [
    ('local watcher v5.1 for', 'local watcher v5.2 for'),
    ('  python -B -u remote/watch_v5_1.py ', '  python -B -u remote/watch_v5_2.py '),
    ('import subprocess\n', 'import subprocess\nimport tempfile\n'),
    ("        p = subprocess.run(COMMAND, input=probe, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=TIMEOUT)\n",
     "        with tempfile.TemporaryFile() as f:  # not input=: a blocked stdin write is outside the timeout on Windows\n"
     "            f.write(probe)\n"
     "            f.seek(0)\n"
     "            p = subprocess.run(COMMAND, stdin=f, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=TIMEOUT)\n"),
])
derive('checks/s15_drill_watch_v1.py', 'checks/s15_drill_watch_v2.py', [
    ("V = module('watcher', 'remote/watch_v5_1.py')", "V = module('watcher', 'remote/watch_v5_2.py')"),
    ("    got = V.main(['--log'", "    t0 = time.monotonic()\n    got = V.main(['--log'"),
    ("check('C LF line endings'",
     "    if name == 'timeout':\n"
     "        check('C the timeout is a timeout', last.get('error', '').startswith('timeout after') and time.monotonic() - t0 < 5,\n"
     "              (last.get('error'), round(time.monotonic() - t0, 2)))\n"
     "check('C LF line endings'"),
])
