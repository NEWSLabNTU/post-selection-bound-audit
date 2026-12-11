"""CL436 supplement 12, CL604 (discipline v3 rule 11): end-to-end stand-in rehearsal, on this machine, of the exact files
remote/r21_deploy_part3.sh and remote/r22_launch_part3.sh: deploy tests_s12b into a fake task directory, deploy again
(must refuse), launch once (the master runs ten stub steps to DONE_PART3), launch again (must refuse). The fake tree and
the stubs are as in x07 (stub tools print their arguments; stub nvidia-smi, nice, ionice, setsid, nohup, ps). Git bash
runs the scripts with R_OVERRIDE and PY_OVERRIDE. Nothing here touches 241.

  python -B x09_rehearse_deploy_launch.py SCRATCH
"""
import hashlib
import os
import pathlib
import subprocess
import sys
import time

S = pathlib.Path(__file__).resolve().parent.parent
BASH = 'C:/Program Files/Git/usr/bin/bash.exe'
root = pathlib.Path(sys.argv[1])
assert not root.exists()
r = root / 'R'
TOOL = '''import os, sys
print('stub', os.path.basename(sys.argv[0]), ' '.join(sys.argv[1:]))
'''
STUBS = {'nvidia-smi': 'echo "0, 0 MiB, 0 % (stub)"', 'nice': 'shift 2; exec "$@"', 'ionice': 'shift 2; exec "$@"',
         'setsid': 'exec "$@"', 'nohup': 'exec "$@"', 'ps': 'cat "$FAKE_PS"'}
STEPS = ['dev32_scripts', 'dev32_sizes', 'capacity', 'config_formal', 'formal_run', 'formal_check', 'formal_sizes', 'budget',
         'packages_final', 'packages_after']
items = []


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def put(p, text):
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(str(p), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)


def item(name, ok, detail=''):
    items.append(bool(ok))
    print('%s %s | %s' % ('ok  ' if ok else 'FAIL', name, detail))


put(r / 't11/DONE', '')
put(r / 't11/runs/formal/run/x.json', '{}')
put(r / 'tests_s11/dummy.py', 'pass\n')
put(r / 'tests_s11/TESTS.sha256', sha(r / 'tests_s11/dummy.py') + '  dummy.py\n')
put(r / 't33s/PART2_DONE', '')
put(r / 't33s/STOP', 'dev32_done: rc 1\n')
put(r / 't33s/out/dev32_done.txt', 'waited 15 hours\n')
(r / 'dev_33').mkdir()
(r / 'tmp').mkdir()
lines = []
for t in ('m_sizes.py', 't33_check11.py', 'm_config33.py', 'm_run.py', 't33_check.py'):
    put(r / 'tests_s12' / t, TOOL)
    lines.append('%s  %s' % (sha(r / 'tests_s12' / t), t))
put(r / 'tests_s12/TESTS.sha256', '\n'.join(lines) + '\n')
for k, v in STUBS.items():
    put(root / 'stub' / k, '#!/bin/bash\n' + v + '\n')
put(root / 'ps.txt', 'ARGS\n')
env = dict(os.environ, PATH=str(root / 'stub') + os.pathsep + os.environ['PATH'], FAKE_PS=(root / 'ps.txt').as_posix(),
           R_OVERRIDE=r.as_posix(), PY_OVERRIDE=pathlib.Path(sys.executable).as_posix())


def run(script):
    p = subprocess.run([BASH, (S / 'remote' / script).as_posix()], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env,
                       timeout=300)
    return p.returncode, p.stdout.decode('utf-8', 'replace')


print('r21', sha(S / 'remote/r21_deploy_part3.sh'), '| r22', sha(S / 'remote/r22_launch_part3.sh'))
rc, out = run('r21_deploy_part3.sh')
print(out)
item('deploy rc 0', rc == 0, rc)
for n in ('master33_part3.sh', 'launch33_part3.sh', 'TESTS_PART3.sha256'):
    item('deployed %s equals the local file' % n, sha(r / 'tests_s12b' / n) == sha(S / 'remote/part3' / n))
rc, out = run('r21_deploy_part3.sh')
print(out)
item('second deploy refuses (rc 3), tests_s12b unchanged', rc == 3 and 'STOP: exists' in out
     and sha(r / 'tests_s12b/master33_part3.sh') == sha(S / 'remote/part3/master33_part3.sh'))
rc, out = run('r22_launch_part3.sh')
print(out)
for _ in range(120):
    if (r / 't33s/DONE_PART3').exists() or (r / 't33s/STOP_PART3').exists():
        break
    time.sleep(1)
log = (r / 't33_part3.log').read_text(encoding='utf-8', errors='replace')
print('-- t33_part3.log\n' + log)
item('launch: launcher rc 0', 'launcher rc 0' in out)
item('master ran the ten steps in order, all rc 0, DONE_PART3, no STOP_PART3',
     [l.split()[2] for l in log.split('\n') if ' end ' in l] == STEPS and all(l.endswith('rc 0') for l in log.split('\n')
                                                                              if ' end ' in l)
     and (r / 't33s/DONE_PART3').exists() and not (r / 't33s/STOP_PART3').exists())
rc, out = run('r22_launch_part3.sh')
print(out)
item('second launch refuses (launcher rc 3, NOT STARTED)', 'launcher rc 3' in out and 'NOT STARTED' in out)
print('## deploy and launch rehearsal: compared %d, failed %d' % (len(items), items.count(False)))
sys.exit(1 if False in items else 0)
