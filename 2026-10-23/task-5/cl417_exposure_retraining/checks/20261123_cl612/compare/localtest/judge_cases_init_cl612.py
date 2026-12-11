"""CL612 local test of the init-records reader and judge, Windows side.  For each case: take the OBS line, save stdout and stderr, run the
frozen judge_init_records_cl612.py with this PC's Python against the stand-in verdict file and its frozen SHA (or the case's
judge_verdict_sha), and compare its SUMMARY and JUDGE lines, sorted, with the case's expect list written before the run.  Also requires:
reader rc 0; no error text in stderr; every visible mount of the eight paths read-only.

usage: python -I -B judge_cases_init_cl612.py RECORD_DIR STANDIN_VERDICT STANDIN_VERDICT_SHA256"""
import json, os, subprocess, sys

G = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
JUDGE = os.path.join(G, 'compare', 'judge_init_records_cl612.py')
BAD = ('Read-only file system', 'cannot create temp file', 'command not found', 'syntax error', 'Traceback', 'Permission denied', 'No such file')
rec, verdict, verdict_sha = sys.argv[1:4]
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
cases = json.load(open(os.path.join(G, 'compare', 'localtest', 'cases_init_cl612.json'), encoding='utf-8'))['cases']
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
        r = subprocess.run([sys.executable, '-I', '-B', JUDGE, os.path.join(rec, name + '.stdout.txt'), verdict, c.get('judge_verdict_sha', verdict_sha)],
                           stdout=jf, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    got = sorted(ln for ln in open(os.path.join(rec, name + '.judge.txt'), encoding='utf-8').read().splitlines() if ln.startswith(('SUMMARY ', 'JUDGE ')))
    want = sorted(c['expect'])
    if got != want:
        bad.append('summary lines differ: only expected %s; only got %s' % ([x for x in want if x not in got], [x for x in got if x not in want]))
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
