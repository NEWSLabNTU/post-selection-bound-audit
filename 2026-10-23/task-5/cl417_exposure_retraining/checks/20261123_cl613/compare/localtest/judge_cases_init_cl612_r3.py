"""r3 (CL613 answer 02b; copy of judge_cases_init_cl612_r2.py, which stays in checks/20261123_cl612): runs judge r3
(checks/20261123_cl613/compare/judge_init_records_cl612_r3.py, the same two bound lines) on cases_init_cl612_r3.json beside it.  Read r3
for r2 below.

r2 (supersedes judge_cases_init_cl612.py, which stays with its record init_local_01): judge r2 binds the verdict file and its SHA-256
in two lines of its own (VERDICT_PATH, VERDICT_SHA).  For the local test this driver writes a TEST COPY of the frozen judge r2 into the
record folder per verdict SHA used, with exactly those two lines replaced (the stand-in verdict file and its SHA, or the case's
judge_verdict_sha), each anchor found exactly once, and prints the replaced lines; the judge file itself is not changed.  Reads
cases_init_cl612_r2.json.  Everything else as r1.

CL612 local test of the init-records reader and judge, Windows side.  For each case: take the OBS line, save stdout and stderr, run the
judge with this PC's Python against the stand-in verdict file and its frozen SHA (or the case's judge_verdict_sha), and compare its
SUMMARY and JUDGE lines, sorted, with the case's expect list written before the run.  Also requires: reader rc 0; no error text in stderr;
every visible mount of the eight paths read-only.

usage: python -I -B judge_cases_init_cl612_r2.py RECORD_DIR STANDIN_VERDICT STANDIN_VERDICT_SHA256"""
import json, os, subprocess, sys

G = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
JUDGE_REAL = os.path.join(G, 'compare', 'judge_init_records_cl612_r3.py')  # r3 (G is checks/20261123_cl613)
BAD = ('Read-only file system', 'cannot create temp file', 'command not found', 'syntax error', 'Traceback', 'Permission denied', 'No such file')
rec, verdict, verdict_sha = sys.argv[1:4]
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
cases = json.load(open(os.path.join(G, 'compare', 'localtest', 'cases_init_cl612_r3.json'), encoding='utf-8'))['cases']  # r3
real = open(JUDGE_REAL, encoding='utf-8', newline='').read()
A_PATH = [ln for ln in real.split('\n') if ln.startswith('VERDICT_PATH = ')]
A_SHA = [ln for ln in real.split('\n') if ln.startswith('VERDICT_SHA = ')]
if len(A_PATH) != 1 or len(A_SHA) != 1 or real.count(A_PATH[0]) != 1 or real.count(A_SHA[0]) != 1:
    sys.exit('STOP: the two bound lines are not found exactly once in %s' % JUDGE_REAL)
copies = {}


def judge_copy(want_sha):
    if want_sha not in copies:
        text = real.replace(A_PATH[0], 'VERDICT_PATH = %r  # LOCAL TEST COPY' % verdict.replace('\\', '/')).replace(
            A_SHA[0], 'VERDICT_SHA = %r  # LOCAL TEST COPY' % want_sha)
        path = os.path.join(rec, 'judge_test_copy_%s.py' % want_sha[:8])
        with open(path, 'x', encoding='utf-8', newline='') as f:
            f.write(text)
        print('TEST_COPY %s: %s -> VERDICT_PATH stand-in; %s -> VERDICT_SHA %s' % (os.path.basename(path), A_PATH[0], A_SHA[0], want_sha))
        copies[want_sha] = path
    return copies[want_sha]


ITEMS = ('I1_RECORD', 'I2_OBJECT', 'I3_CONSISTENT', 'I4_RNG', 'I5_BUILD', 'I6_REBUILD', 'I7_FORWARD', 'I8_ALLOC', 'I9_DEVICE')


def expand(e):
    """r2: a case's expect may be a list (r1's form) or {judge, fail, incomplete}: every SUMMARY line not named is PASS."""
    if isinstance(e, list):
        return sorted(e)
    names = ['%s %s' % (i, a) for i in ITEMS for a in ('v3', 'my')] + ['X1_ARMS v3-my']
    state = lambda n: 'FAIL' if n in e.get('fail', []) else ('INCOMPLETE' if n in e.get('incomplete', []) or n.split(' ')[1] in e.get('incomplete', []) else 'PASS')
    return sorted(['JUDGE %s' % e['judge']] + ['SUMMARY %s %s' % (n, state(n)) for n in names])


fails = 0
for c in cases:
    name, bad = c['name'], []
    obs = [ln for ln in open(os.path.join(rec, name + '.obs.txt'), encoding='utf-8').read().splitlines() if ln.startswith('OBS ')]
    if len(obs) != 1:
        print('FAIL %s | no single OBS line (see %s.sandbox_stderr.txt)' % (name, name))
        fails += 1
        continue
    o = json.loads(obs[0][4:])
    for suffix, key in (('.stdout.txt', 'stdout'), ('.stderr.txt', 'stderr')):
        with open(os.path.join(rec, name + suffix), 'x', encoding='utf-8', newline='\n') as f:
            f.write(o[key])
    with open(os.path.join(rec, name + '.judge.txt'), 'x', encoding='utf-8', newline='\n') as jf:
        r = subprocess.run([sys.executable, '-I', '-B', judge_copy(c.get('judge_verdict_sha', verdict_sha)), os.path.join(rec, name + '.stdout.txt')],
                           stdout=jf, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    got = sorted(ln for ln in open(os.path.join(rec, name + '.judge.txt'), encoding='utf-8').read().splitlines() if ln.startswith(('SUMMARY ', 'JUDGE ')))
    want = expand(c['expect'])  # r2
    if got != want:
        bad.append('summary lines differ: only expected %s; only got %s' % ([x for x in want if x not in got], [x for x in got if x not in want]))
    jtext = open(os.path.join(rec, name + '.judge.txt'), encoding='utf-8').read()  # r3
    for want_text in c.get('judge_lines_contain', []):
        found = [ln for ln in jtext.splitlines() if want_text in ln]
        print('    %s judge output contains %r | observed: %s' % ('ok  ' if found else 'FAIL', want_text, found[0][:220] if found else 'absent'))
        if not found:
            bad.append('judge output lacks %r' % want_text)
    if o['rc'] != 0:
        bad.append('reader rc %s' % o['rc'])
    hits = [b for b in BAD if b in o['stderr']]
    if hits:
        bad.append('stderr has %s' % hits)
    visible = {}
    for m in o['mounts_in_order']:
        visible[m.rsplit(':', 1)[0]] = m
    if len(visible) != 8 or any(not v.endswith(':ro') for v in visible.values()):
        bad.append('not read-only, or not the eight paths: %s' % sorted(visible.values()))
    fails += bool(bad)
    print('%s %s | judge exit %d | stderr_bytes %d' % ('FAIL' if bad else 'PASS', name, r.returncode, len(o['stderr'])))
    for b in bad:
        print('    ! ' + b)
print('LOCALTEST_INIT cases=%d failed=%d' % (len(cases), fails))
sys.exit(0 if fails == 0 else 1)
