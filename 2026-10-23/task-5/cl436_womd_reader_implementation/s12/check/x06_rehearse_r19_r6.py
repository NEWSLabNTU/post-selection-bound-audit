"""r6 of x06 (r5 still added "#rehearsal", which the wrapper pattern rejects; r6 adds "#0"). r5 of x06 (rehearses r19 r2; the added wrapper line has a number, as the real wrapper prints). r4 of x06 (r3 started WSL bash, the first bash on the Windows PATH, which cannot see D:/; r4 names Git bash). r3 of x06 (r2 passed the script path with backslashes, which bash dropped). r2 of x06 (the first run wrote formal_run.txt twice and stopped with FileExistsError). CL436 supplement 12, CL604: stand-in rehearsal of remote/r19_fetch_dev32_formal.sh on this machine. Builds a fake
run tree (t11, t11.log, tests_s11) in a new directory under the session scratchpad, runs r19 there with R_OVERRIDE, and
keeps the output as a new record. The values in the fake tree are invented for the rehearsal. The wrapper's last line
('[ssh_log] ... rc=0') is added by this script, because no ssh wrapper runs here; tools absent on this machine
(nvidia-smi, ps -o) print their own errors into the record.

  python -B x06_rehearse_r19.py SCRATCH_DIR RECORD_NAME
"""
import hashlib
import json
import os
import pathlib
import subprocess
import sys

S = pathlib.Path(__file__).resolve().parent.parent
root = pathlib.Path(sys.argv[1])
out = S / 'records' / sys.argv[2]
assert not out.exists() and not root.exists(), 'exists'
t11 = root / 't11'
for d in (t11 / 'out', t11 / 'runs/formal/run/seed/20261006', t11 / 'runs/formal/run/joint', root / 'tests_s11'):
    d.mkdir(parents=True)


def put(p, text):
    with open(str(p), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)


steps = ['packages_before', 'pretest', 't1_run', 't1_check', 'layout', 'release_overhead', 'smoke_cohort', 'smoke_run',
         'smoke_check', 't3', 'capacity', 'formal_cohort', 'capacity_before_run', 'formal_run', 'formal_check', 'budget',
         'packages_after']
log = ['host fake started 2026-11-22T22:00:00,000000000+08:00']
for i, s in enumerate(steps):
    log += ['2026-11-24T0%d:00:00,000000000+08:00 start %s' % (i % 10, s), '2026-11-24T0%d:00:01,000000000+08:00 end %s rc 0'
            % (i % 10, s)]
put(root / 't11.log', '\n'.join(log) + '\n')
put(t11 / 'DONE', '')
checks = {'formal_check': 'T2, formal', 'budget': 'T2, proposed budget.ram_bytes', 'packages_after': 'packages',
          'packages_before': 'packages', 'capacity_before_run': 'capacity'}
for s in [x for x in steps if x != 'formal_run']:  # r2: formal_run.txt is written once, below
    body = ('## %s\nok  fake item\n## %s: compared 1, failed 0\n' % (checks[s], checks[s])) if s in checks else 'fake\n'
    put(t11 / 'out' / (s + '.txt'), body)
    put(t11 / 'out' / (s + '.err'), '')
put(t11 / 'out/formal_run.txt', '\n'.join(json.dumps({k: {'rc': 0}}) for k in ('20261006', '20261007', '20261008', 'joint')) + '\n')
rec = {'steps': {k: {'rc': 0, 'maxrss': 1, 'phases': {}} for k in ('20261006', '20261007', '20261008', 'joint')}}
put(t11 / 'runs/formal/RUN.json', json.dumps(rec, indent=1, sort_keys=True))
put(t11 / 'BUDGET.json', json.dumps({'fake': 1}))
for k in ('20261006', '20261007', '20261008', 'joint'):
    put(t11 / 'runs/formal' / ('marks_%s.jsonl' % k), json.dumps({'event': 'begin', 'name': 'process', 't': 1.0}) + '\n'
        + json.dumps({'event': 'end', 'name': 'process', 't': 2.0}) + '\n')
    put(t11 / 'runs/formal' / ('stdout_%s.txt' % k), json.dumps({'state': 'fake', 'seed': k, 'category': None}) + '\n')
    put(t11 / 'runs/formal' / ('stderr_%s.txt' % k), '')
put(t11 / 'runs/formal/run/STATUS.json', '{"fake": true}')
put(root / 'tests_s11/dummy.py', 'pass\n')
put(root / 'tests_s11/TESTS.sha256', hashlib.sha256(b'pass\n').hexdigest() + '  dummy.py\n')
env = dict(os.environ, R_OVERRIDE=root.as_posix())
p = subprocess.run(['C:/Program Files/Git/usr/bin/bash.exe', (S / 'remote/r19_fetch_dev32_formal_r2.sh').as_posix()], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                   env=env, timeout=120)
text = p.stdout.decode('utf-8', 'replace') + '\n[ssh_log] #0 host=local rc=0\n'
with open(str(out), 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print('bash rc', p.returncode, '| record', out.name, hashlib.sha256(out.read_bytes()).hexdigest())
print('r19', hashlib.sha256((S / 'remote/r19_fetch_dev32_formal_r2.sh').read_bytes()).hexdigest())
