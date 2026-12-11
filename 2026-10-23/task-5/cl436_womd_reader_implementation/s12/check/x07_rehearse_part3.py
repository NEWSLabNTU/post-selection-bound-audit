"""CL436 supplement 12, CL604 (discipline v3 rule 11): stand-in rehearsal, on this machine, of the exact files
remote/part3/master33_part3.sh and remote/part3/launch33_part3.sh. For each case it builds a fake task directory in a new
folder under SCRATCH, with stub tools (python files that print their arguments and exit 0, or 1 for the step named in
FAIL_STEP) and stub nvidia-smi, nice, ionice, setsid, nohup and ps on the PATH (ps prints a fixed process list). Git bash
runs the scripts. Nothing here touches 241. Judges each case and prints a total.

  python -B x07_rehearse_part3.py SCRATCH
"""
import hashlib
import os
import pathlib
import shutil
import subprocess
import sys
import time

S = pathlib.Path(__file__).resolve().parent.parent
P3 = S / 'remote/part3'
BASH = 'C:/Program Files/Git/usr/bin/bash.exe'
PY = pathlib.Path(sys.executable).as_posix()
base = pathlib.Path(sys.argv[1])
assert not base.exists(), 'scratch exists'
STEPS = ['dev32_scripts', 'dev32_sizes', 'capacity', 'config_formal', 'formal_run', 'formal_check', 'formal_sizes', 'budget',
         'packages_final', 'packages_after']
TOOL ='''import os, sys
args = ' '.join(sys.argv[1:])
print('stub', os.path.basename(sys.argv[0]), args)
sys.exit(1 if os.environ.get('FAIL_TOOLARG') and os.environ['FAIL_TOOLARG'] == os.path.basename(sys.argv[0]) + ' ' + args else 0)
'''
STUBS = {'nvidia-smi': 'echo "0, 0 MiB, 0 % (stub)"', 'nice': 'shift 2; exec "$@"', 'ionice': 'shift 2; exec "$@"',
         'setsid': 'exec "$@"', 'nohup': 'exec "$@"', 'ps': 'cat "$FAKE_PS"'}
items = []


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def put(p, text):
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(str(p), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)


def build(name, ps_lines=''):
    root = base / name
    r = root / 'R'
    put(r / 't11/DONE', '')
    put(r / 't11/runs/formal/run/x.json', '{}')
    put(r / 'tests_s11/dummy.py', 'pass\n')
    put(r / 'tests_s11/TESTS.sha256', sha(r / 'tests_s11/dummy.py') + '  dummy.py\n')
    put(r / 't33s/PART2_DONE', '')
    put(r / 't33s/STOP', 'dev32_done: rc 1\n')
    put(r / 't33s/out/dev32_done.txt', 'waited 15 hours\n')
    (r / 'dev_33').mkdir(parents=True)
    (r / 'tmp').mkdir()
    lines = []
    for t in ('m_sizes.py', 't33_check11.py', 'm_config33.py', 'm_run.py', 't33_check.py'):
        put(r / 'tests_s12' / t, TOOL)
        lines.append('%s  %s' % (sha(r / 'tests_s12' / t), t))
    put(r / 'tests_s12/TESTS.sha256', '\n'.join(lines) + '\n')
    lines = []
    for t in ('master33_part3.sh', 'launch33_part3.sh'):
        (r / 'tests_s12b').mkdir(exist_ok=True)
        shutil.copyfile(str(P3 / t), str(r / 'tests_s12b' / t))
        assert sha(r / 'tests_s12b' / t) == sha(P3 / t)
        lines.append('%s  %s' % (sha(r / 'tests_s12b' / t), t))
    put(r / 'tests_s12b/TESTS_PART3.sha256', '\n'.join(lines) + '\n')
    for k, v in STUBS.items():
        put(root / 'stub' / k, '#!/bin/bash\n' + v + '\n')
    put(root / 'ps.txt', 'ARGS\n' + ps_lines)
    return root, r


def env_for(root, **extra):
    e = dict(os.environ, PATH=str(root / 'stub') + os.pathsep + os.environ['PATH'], FAKE_PS=(root / 'ps.txt').as_posix())
    e.update(extra)
    return e


def run(root, script, r, **extra):
    p = subprocess.run([BASH, (r / 'tests_s12b' / script).as_posix(), r.as_posix(), PY], stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, env=env_for(root, **extra), timeout=300)
    return p.returncode, p.stdout.decode('utf-8', 'replace')


def wait_end(r):
    for _ in range(120):
        if (r / 't33s/DONE_PART3').exists() or (r / 't33s/STOP_PART3').exists():
            return
        time.sleep(1)


def listing(r):
    return sorted(p.relative_to(r).as_posix() for p in (r / 't33s').rglob('*')) + \
        sorted(p.name for p in r.iterdir() if p.is_file())


def item(name, ok, detail=''):
    items.append(bool(ok))
    print('%s %s | %s' % ('ok  ' if ok else 'FAIL', name, detail))


print('files under test:', 'master33_part3.sh', sha(P3 / 'master33_part3.sh'), 'launch33_part3.sh', sha(P3 / 'launch33_part3.sh'))
print('## case A: everything in place, the launcher starts the master once')
root, r = build('A')
rc, out = run(root, 'launch33_part3.sh', r)
wait_end(r)
print(out)
log = (r / 't33_part3.log').read_text(encoding='utf-8', errors='replace') if (r / 't33_part3.log').exists() else ''
print('-- t33_part3.log\n' + log)
print('-- t33s after:', listing(r))
item('A launcher rc 0', rc == 0, rc)
item('A DONE_PART3 written, no STOP_PART3', (r / 't33s/DONE_PART3').exists() and not (r / 't33s/STOP_PART3').exists())
item('A ten step outputs in out_part3, in order in the log',
     all((r / 't33s/out_part3' / (s + '.txt')).exists() for s in STEPS)
     and [l.split()[2] for l in log.split('\n') if ' end ' in l] == STEPS
     and all(l.endswith('rc 0') for l in log.split('\n') if ' end ' in l))
item('A old t33s/out and t33s/STOP untouched', (r / 't33s/STOP').read_text() == 'dev32_done: rc 1\n'
     and sorted(p.name for p in (r / 't33s/out').iterdir()) == ['dev32_done.txt'])
item('A tools got their arguments', 'stub m_run.py formal' in (r / 't33s/out_part3/formal_run.txt').read_text()
     and 'stub t33_check.py packages' in (r / 't33s/out_part3/packages_final.txt').read_text())
item('A no t33s/DONE written (only DONE_PART3)', not (r / 't33s/DONE').exists())

print('## case B: refusals, each on a fresh tree; the launcher must exit 3 and leave the tree as it was')
cases = [('B1 t11/DONE absent', lambda r: (r / 't11/DONE').unlink(), ''),
         ('B2 t11/STOP present', lambda r: put(r / 't11/STOP', 'x\n'), ''),
         ('B3 master11.sh running', None, '123 bash /home/x/tests_s11/master11.sh\n'),
         ('B4 old STOP is another stop', lambda r: (r / 't33s/STOP').write_text('other\n'), ''),
         ('B5 out_part3 exists', lambda r: (r / 't33s/out_part3').mkdir(), ''),
         ('B6 runs/formal exists', lambda r: (r / 't33s/runs/formal').mkdir(parents=True), ''),
         ('B7 a tool changed after its digest', lambda r: (r / 'tests_s12/m_run.py').write_text('changed\n'), ''),
         ('B8 the master changed after its digest', lambda r: open(str(r / 'tests_s12b/master33_part3.sh'), 'a').write('#\n'),
          ''),
         ('B9 a dev33 master running', None, '124 bash /home/x/tests_s12/master33.sh\n'),
         ('B10 PART2_DONE absent', lambda r: (r / 't33s/PART2_DONE').unlink(), '')]
for i, (name, change, ps) in enumerate(cases, 1):
    root, r = build('B%d' % i, ps)
    if change:
        change(r)
    before = listing(r)
    rc, out = run(root, 'launch33_part3.sh', r)
    print('--', name, '| rc', rc, '|', [l for l in out.split('\n') if l.startswith('NOT STARTED')])
    item(name + ': rc 3, NOT STARTED, nothing written', rc == 3 and 'NOT STARTED' in out and listing(r) == before
         and not (r / 't33_part3.log').exists())

print('## case C: a step fails (capacity); the master halts with STOP_PART3 and runs nothing after it')
root, r = build('C')
rc, out = run(root, 'launch33_part3.sh', r, FAIL_TOOLARG='t33_check11.py capacity')
wait_end(r)
log = (r / 't33_part3.log').read_text(encoding='utf-8', errors='replace')
print(log)
item('C launcher rc 0 (it started the master)', rc == 0, rc)
item('C STOP_PART3 says capacity: rc 1, no DONE_PART3',
     (r / 't33s/STOP_PART3').exists() and (r / 't33s/STOP_PART3').read_text().strip() == 'capacity: rc 1'
     and not (r / 't33s/DONE_PART3').exists())
item('C no step after capacity ran', not (r / 't33s/out_part3/config_formal.txt').exists())

print('## case D: the master started directly without t11/DONE exits 3 and creates nothing')
root, r = build('D')
(r / 't11/DONE').unlink()
before = listing(r)
rc, out = run(root, 'master33_part3.sh', r)
print(out)
item('D master rc 3, NOT STARTED, out_part3 not created', rc == 3 and 'NOT STARTED' in out and listing(r) == before)
print('## part-3 rehearsal: compared %d, failed %d' % (len(items), items.count(False)))
sys.exit(1 if False in items else 0)
