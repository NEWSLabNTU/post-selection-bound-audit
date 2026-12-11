"""CL574: Windows side of the query rehearsal.  For each case of cases_cl574.json: take the OBS line that world_cl574.py printed in WSL,
save the query's stdout and stderr, run the frozen judge on it with this PC's Python (the interpreter of the real judging), and compare
the items that failed with the case's expect_failed, written before the run.  Also requires, for every case: query rc 0; none of the
error texts below in its stderr; the stand-in secret never in its stdout; every stand-in alive after the query; the tmpfs read-only.

usage: python -I -B judge_cases_cl574.py RECORD_DIR"""
import json, os, subprocess, sys

E = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUERY = os.path.join(E, 'query', 'query_cl574_241.sh')
JUDGE = os.path.join(E, 'judge_query_cl574.py')
BAD = ('Read-only file system', 'cannot create temp file', 'command not found', 'syntax error', 'unbound variable', 'Permission denied',
       'No such file', 'Traceback')
rec = sys.argv[1]
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
with open(os.path.join(E, 'rehearsal', 'cases_cl574.json'), encoding='utf-8') as f:
    spec = json.load(f)
failures = 0
for c in spec['cases']:
    name = c['name']
    bad = []
    with open(os.path.join(rec, name + '.obs.txt'), encoding='utf-8') as f:
        obs_lines = [ln for ln in f.read().splitlines() if ln.startswith('OBS ')]
    if len(obs_lines) != 1:
        print('FAIL %s | no single OBS line (see %s.sandbox_stderr.txt)' % (name, name))
        failures += 1
        continue
    o = json.loads(obs_lines[0][4:])
    for suffix, key in (('.stdout.txt', 'stdout'), ('.stderr.txt', 'stderr')):
        with open(os.path.join(rec, name + suffix), 'x', encoding='utf-8', newline='\n') as f:
            f.write(o[key])
    with open(os.path.join(rec, name + '.judge.txt'), 'x', encoding='utf-8', newline='\n') as jf:
        r = subprocess.run([sys.executable, '-I', '-B', JUDGE, QUERY, os.path.join(rec, name + '.stdout.txt'),
                            os.path.join(rec, name + '.judge.json')], stdout=jf, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    jpath = os.path.join(rec, name + '.judge.json')
    with open(jpath, encoding='utf-8') as f:
        j = json.load(f)
    want = sorted(c['expect_failed'])
    got = sorted(j.get('failed', ['JUDGE ERROR: %s' % j.get('error')]))
    if got != want:
        bad.append('failed items %s, expected %s' % (got, want))
    if r.returncode != (10 if want else 0):
        bad.append('judge exit %d, expected %d' % (r.returncode, 10 if want else 0))
    if o['rc'] != 0:
        bad.append('query rc %s' % o['rc'])
    hits = [b for b in BAD if b in o['stderr']]
    if hits:
        bad.append('stderr has %s' % hits)
    if spec['secret'] in o['stdout']:
        bad.append('the stand-in secret value is in the stdout')
    if not all(o['alive_after'].values()):
        bad.append('a stand-in ended: %s' % o['alive_after'])
    if not o['alive_after'] or ('job' in o['alive_after']) == bool(c.get('no_job')):
        bad.append('stand-ins started: %s' % o['alive_after'])
    ro = [m for m in o['ro_mounts'] if not m.endswith(':ro')]
    if ro:
        bad.append('not read-only during the query: %s' % ro)
    failures += bool(bad)
    print('%s %s | judge failed=%s | stderr_bytes=%d children=%s' % ('FAIL' if bad else 'PASS', name, got, len(o['stderr']),
                                                                   o.get('entry_children')))
    for b in bad:
        print('    ! ' + b)
print('REHEARSAL cases=%d failed=%d' % (len(spec['cases']), failures))
sys.exit(0 if failures == 0 else 1)
