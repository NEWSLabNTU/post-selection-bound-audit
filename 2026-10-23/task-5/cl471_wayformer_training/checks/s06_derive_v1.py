"""CL471 supplement 06: derive daemon v3.1 and the rerun's harness / driver from the delivered supplement 05 bytes.
Each replacement must match exactly once; each result must differ from its source in exactly the declared number of lines.
New files only (exclusive create); the sources are not touched.

daemon:  one new constant LOGS; the two opens in spawn() and the one read in result_of() use it.  Nothing else.
harness: the daemon's file name; LOGS is substituted into the world like every other path.
driver:  the daemon's file name; the harness's file name; the world gets its log directory before the daemon starts; case B reads .out there.
         Expectations, inputs and cases are untouched.  B0 (v2) keeps its own path.
"""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
JOBS = (
    ('remote/formal_daemon_v3.py', '714292b1c03033841b04ec653263b9a394f4c35df53451eff548027a33799932', 'remote/formal_daemon_v3_1.py', (4, 3), (
        ("STATE = W + '/daemon_state.json'\n",
         "STATE = W + '/daemon_state.json'\n"
         "LOGS = '/tmp3/thsxw_wf/formal_logs'  # supplement 06: training .out/.err; outside OUT, created before the daemon starts\n"),
        ("    out = open(W + '/logs/%s.out' % rid, 'ab')\n", "    out = open(LOGS + '/%s.out' % rid, 'ab')\n"),
        ("    err = open(W + '/logs/%s.err' % rid, 'ab')\n", "    err = open(LOGS + '/%s.err' % rid, 'ab')\n"),
        ("for l in open(W + '/logs/%s.out' % rid, encoding=", "for l in open(LOGS + '/%s.out' % rid, encoding="),
    )),
    ('checks/s05_harness_v1.py', '3a73faf8edc1217827d214bce4403ef64bcfd08ef86991465465f4863f171b13', 'checks/s06_harness_v1.py', (2, 1), (
        ("name = 'formal_daemon_v2' if mode == 'real_v2' else 'formal_daemon_v3'\n",
         "name = 'formal_daemon_v2' if mode == 'real_v2' else 'formal_daemon_v3_1'\n"),
        ("    fd.XM = os.path.join(world, 'xfer', 'markers')\n",
         "    fd.XM = os.path.join(world, 'xfer', 'markers')\n"
         "    fd.LOGS = os.path.join(world, 'formal_logs')\n"),
    )),
    ('checks/s05_rehearse_v1.py', 'f3721b8da5dcc8d7f3251b057b77470b2049529947b860ff1d095c43299bcb85', 'checks/s06_rehearse_v1.py', (4, 4), (
        ("    for d in ('repack/lzf', 'repack/markers', 'xfer/markers'):\n",
         "    for d in ('repack/lzf', 'repack/markers', 'xfer/markers', 'formal_logs'):\n"),
        ("    for tool in ('formal_daemon_v3.py', 'launch_preconditions_v1.py'):\n",
         "    for tool in ('formal_daemon_v3_1.py', 'launch_preconditions_v1.py'):\n"),
        ("os.path.join(H, 's05_harness_v1.py')", "os.path.join(H, 's06_harness_v1.py')"),
        ("    res = {r: last_json('%s/w/logs/%s.out' % (root, r)) for r in want}\n",
         "    res = {r: last_json('%s/formal_logs/%s.out' % (root, r)) for r in want}\n"),
    )),
)
out = []
for src, want, dst, (add, remove), reps in JOBS:
    data = (H / src).read_bytes()
    assert hashlib.sha256(data).hexdigest() == want, src
    old = new = data.decode('utf-8')
    for a, b in reps:
        assert new.count(a) == 1, (src, a, new.count(a))
        new = new.replace(a, b)
    d = list(difflib.unified_diff(old.split('\n'), new.split('\n'), src, dst, lineterm='', n=1))
    got = (sum(l.startswith('+') for l in d[2:]), sum(l.startswith('-') for l in d[2:]))
    assert got == (add, remove), (src, got)
    compile(new, dst, 'exec')
    out.append((dst, new, d, got))
for dst, new, d, got in out:  # written only after every job passed
    with open(H / dst, 'x', encoding='utf-8', newline='\n') as f:
        f.write(new)
    print('DERIVED %s %s added=%d removed=%d' % (hashlib.sha256(new.encode('utf-8')).hexdigest(), dst, got[0], got[1]))
    print('\n'.join(d))
