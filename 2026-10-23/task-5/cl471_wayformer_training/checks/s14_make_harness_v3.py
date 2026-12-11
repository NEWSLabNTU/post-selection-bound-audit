"""CL536: build the harness candidates (not run) and classify the first rehearsal's differences by what their own line shows.
Reason first: checks/s14_harness_v3.reason.txt.  The classification judges nothing; it lists."""
import ast
import collections
import difflib
import hashlib
import pathlib
import re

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
    name = pathlib.PurePosixPath(dst).name
    with open(H / ('records/s14_%s.diff' % name), 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(difflib.unified_diff(old.splitlines(), new.splitlines(), src, dst, lineterm='', n=0)) + '\n')
    print('CANDIDATE %s %s' % (hashlib.sha256(new.encode('utf-8')).hexdigest(), dst))
    return new


derive('checks/s13_world_lib_v2.py', 'checks/s14_world_lib_v3.py', [
    ("import time\n\nPKG, OUT",
     "import time\n\n"
     "# unshare --fork hands down SIGINT and SIGTERM ignored; on 142 they are not (checks/s14_harness_v3.reason.txt)\n"
     "signal.signal(signal.SIGTERM, signal.SIG_DFL)\n"
     "signal.signal(signal.SIGINT, signal.SIG_DFL)\n\n"
     "PKG, OUT"),
    ("    sh('mount -o remount,size=512m /home')", "    sh('mount -o remount,size=512m tmpfs /home')"),
])
drv = derive('checks/s13_rehearse_package_v1.py', 'checks/s14_rehearse_package_v2.py', [
    ("import s13_world_lib_v2 as w", "import s14_world_lib_v3 as w"),
    ("(see s13_world_lib_v2.py)", "(see s14_world_lib_v3.py)"),
    ("    w.sh('mount -o remount,size=100g /tmp3')", "    w.sh('mount -o remount,size=100g tmpfs /tmp3')"),
    ("    w.sh('mount -o remount,ro /home')", "    w.sh('mount -o remount,ro tmpfs /home')"),
])


def expectations(text):
    """Every case(...) call of a driver as source text: the cases and what they expect."""
    return [ast.get_source_segment(text, n) for n in ast.walk(ast.parse(text)) if isinstance(n, ast.Call) and getattr(n.func, 'id', None) == 'case']


a, b = expectations((H / 'checks/s13_rehearse_package_v1.py').read_bytes().decode('utf-8')), expectations(drv)
print('EXPECTATIONS case_calls=%d identical=%s' % (len(a), a == b))

runner = ('#!/usr/bin/env bash\n'
          '# CL536 candidate, not run: s11_ns_run_v1.sh unchanged, with one output stream.  Reason: checks/s14_harness_v3.reason.txt.\n'
          'exec 2>&1\n'
          'exec bash "$(dirname "$0")/s11_ns_run_v1.sh" "$@"\n')
with open(H / 'checks/s14_ns_run_v2.sh', 'x', encoding='utf-8', newline='\n') as f:
    f.write(runner)
print('CANDIDATE %s checks/s14_ns_run_v2.sh' % hashlib.sha256(runner.encode()).hexdigest())

total = collections.Counter()
for group in ('switch', 'release', 'other'):
    text = (H / ('records/s13_rehearsal_%s_1.txt' % group)).read_bytes().decode('utf-8', 'replace').replace('\r', '')
    n, d = re.search(r'PACKAGE_REHEARSAL group=\w+ cases=(\d+) differences=(\d+)', text).groups()
    seen = collections.Counter()
    for line in text.split('\n'):
        if not line.startswith('DIFF'):
            continue
        if 'SIGTERM is ignored or caught' in line:
            seen['refused: SIGTERM ignored'] += 1
        elif "'mount -o remount" in line:
            seen['stand-in remount failed'] += 1
        else:
            seen['indirect'] += 1
            print('INDIRECT %s %s' % (group, line[:260]))
    print('GROUP %s cases=%s differences=%s diff_lines=%d %s' % (group, n, d, sum(seen.values()), dict(seen)))
    total.update(seen)
    total.update({'cases': int(n), 'differences': int(d)})
print('TOTAL %s' % dict(sorted(total.items())))
