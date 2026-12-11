"""CL602 local test of the derived comparison scripts, Windows side.  For each case: take the OBS line, save the script's stdout and stderr, run
the unchanged CL587 judge r2 (checked by SHA first) with this PC's Python, and compare its SUMMARY, JUDGE and JUDGE_E5_PRIME lines, as a sorted
list, with the case's expect list written before the run.  Also requires: script rc 0; none of the error texts below in its stderr; every
visible mount of the eight paths read-only.  Same checks as judge_cases_cl587_r2.py.

usage: python -I -B judge_cases_compare_cl602.py RECORD_DIR"""
import hashlib, json, os, subprocess, sys

G = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
JUDGE = os.path.join(os.path.dirname(G), '20261123_cl587', 'judge_replication_cl587_r2.py')
JUDGE_SHA = 'e6e7ee0deff8dd8579d8b4fb0c3cc0858b7dc7eae5e384df452c22b8ee71e264'
BAD = ('Read-only file system', 'cannot create temp file', 'command not found', 'syntax error', 'Traceback', 'Permission denied', 'No such file')
rec = sys.argv[1]
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
with open(JUDGE, 'rb') as f:
    if hashlib.sha256(f.read()).hexdigest() != JUDGE_SHA:
        sys.exit('STOP: the CL587 judge r2 is not %s' % JUDGE_SHA)
with open(os.path.join(G, 'compare', 'localtest', 'cases_compare_cl602.json'), encoding='utf-8') as f:
    cases = json.load(f)['cases']
fails = 0
for c in cases:
    name, bad = c['name'], []
    with open(os.path.join(rec, name + '.obs.txt'), encoding='utf-8') as f:
        obs = [ln for ln in f.read().splitlines() if ln.startswith('OBS ')]
    if len(obs) != 1:
        print('FAIL %s | no single OBS line (see %s.sandbox_stderr.txt)' % (name, name))
        fails += 1
        continue
    o = json.loads(obs[0][4:])
    for suffix, key in (('.stdout.txt', 'stdout'), ('.stderr.txt', 'stderr')):
        with open(os.path.join(rec, name + suffix), 'x', encoding='utf-8', newline='\n') as f:
            f.write(o[key])
    with open(os.path.join(rec, name + '.judge.txt'), 'x', encoding='utf-8', newline='\n') as jf:
        r = subprocess.run([sys.executable, '-I', '-B', JUDGE, os.path.join(rec, name + '.stdout.txt')], stdout=jf, stderr=subprocess.STDOUT,
                           stdin=subprocess.DEVNULL)
    with open(os.path.join(rec, name + '.judge.txt'), encoding='utf-8') as f:
        got = sorted(ln for ln in f.read().splitlines() if ln.startswith(('SUMMARY ', 'JUDGE ', 'JUDGE_E5_PRIME ')))
    want = sorted(c['expect'])
    if got != want:
        bad.append('summary lines differ: only expected %s; only got %s' % ([x for x in want if x not in got], [x for x in got if x not in want]))
    if o['rc'] != 0:
        bad.append('script rc %s' % o['rc'])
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
print('LOCALTEST_COMPARE cases=%d failed=%d' % (len(cases), fails))
sys.exit(0 if fails == 0 else 1)
