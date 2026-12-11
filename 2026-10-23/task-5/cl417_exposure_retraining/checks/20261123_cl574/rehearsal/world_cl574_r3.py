"""CL574: one rehearsal case of the 241 query, inside its own user, mount and PID namespace (WSL only; nothing here runs on 241).

Started by wsl_run_cl574.sh as PID 1 of a new PID namespace, as root of a new user namespace that maps to this WSL account, after the
driver has put private tmpfs at /home, /mnt, /tmp, /var/tmp, /dev/shm and /run, made / read-only and bound the harness read-only at
/mnt/harness.  This script then:
  1. builds the 241 paths the query reads, in those tmpfs: v3's three installed scripts and the 15 rebuild_cl526_01 files (real bytes,
     copied from the harness folder), mx_r2/code/job, a stand-in interpreter at the env's python path (a venv over /usr/bin/python3 with a
     stand-in torch module), and a stand-in nvidia-smi first on PATH;
  2. starts stand-in processes for M_X's job and entry at PIDs 3011940 and 3012027 (by writing ns_last_pid, which root of the namespace's
     own user namespace may do), the entry with loader-worker children that carry its argv;
  3. applies the case's change;
  4. remounts every tmpfs read-only, so that any write by the query fails and shows in its stderr;
  5. runs the query's bytes as 241's ssh_log.py does (bash --noprofile --norc -s, the script on stdin), as this namespace's root (r2:
     a nested namespace cannot read the stand-ins' environ, diag_world_01), with the case's environment, and prints one OBS line.
When this script exits the namespace ends and the kernel ends the stand-ins.  Nothing outside the namespace is written or signalled.

r3 (FIX_r3_REASON.md): runs the query r2; also records the mount lines in order.  Supersedes world_cl574_r2.py, which stays.

usage: python3 -I -B world_cl574.py CASE      (inside the namespace)
       python3 -I -B world_cl574.py --list    (prints the case names; no namespace needed)"""
import json, os, shutil, subprocess, sys, time

HARNESS = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HARNESS, 'cases_cl574.json'), encoding='utf-8') as f:
    CASES = json.load(f)
if sys.argv[1] == '--list':
    print('\n'.join('%s %s' % (c['name'], c.get('home_size', '200g')) for c in CASES['cases']))
    sys.exit(0)
case = [c for c in CASES['cases'] if c['name'] == sys.argv[1]][0]
H = '/home/thsxw/cl417_exposure'
MXCODE = H + '/mx_r2/code'
ENVDIR = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
PY = ENVDIR + '/bin/python'
V3 = {'my': 'cl417-my-s20261007-v1', 'b2': 'cl417-my-smokeb2-s20261007-v1', 'b3': 'cl417-my-smokeb3-s20261007-v1'}
SHELL_ENV = dict(CASES['shell_env'])
JOB_ENV = dict(SHELL_ENV, **CASES['job_env_add'])
ENTRY_ENV = dict(JOB_ENV, **CASES['entry_env_add'])
SHELL_ENV.update(case.get('shell_env_add', {}))
JOB_ENV.update(case.get('job_env_add', {}))
SLEEP = 'import time\ntime.sleep(300)\n'
obs = {'case': case['name'], 'notes': []}


def put(path, data, mode=0o644):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'xb') as f:
        f.write(data if isinstance(data, bytes) else data.encode())
    os.chmod(path, mode)


def at_pid(target, argv, env, cwd):
    with open('/proc/sys/kernel/ns_last_pid', 'w') as f:
        f.write(str(target - 1))
    p = subprocess.Popen(argv, env=env, cwd=cwd, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if p.pid != target:
        raise SystemExit('HARNESS FAULT: stand-in got PID %d, not %d' % (p.pid, target))
    return p


# 1. the 241 paths
for tag, run in V3.items():
    with open(os.path.join(HARNESS, 'v3', tag, 'start_241.sh'), 'rb') as f:
        data = f.read()
    if case.get('alter_v3') == tag:
        data = data + b'\n'
    put('%s/ctl/watch3/scripts/00000000_04_00.0/%s/start_241.sh' % (H, run), data, 0o444)
for root, _, files in os.walk(os.path.join(HARNESS, 'rebuild')):
    for name in files:
        rel = os.path.relpath(os.path.join(root, name), os.path.join(HARNESS, 'rebuild'))
        with open(os.path.join(root, name), 'rb') as f:
            data = f.read()
        if case.get('alter_rebuild') == rel.replace(os.sep, '/'):
            data = data + b' '
        put('%s/rebuild_cl526_01/%s' % (H, rel), data)
os.makedirs(MXCODE + '/job')
os.makedirs(H + '/smoke')
os.makedirs(H + '/ctl/watch3/state', exist_ok=True)
if case.get('terminal'):
    put(MXCODE + '/job/terminal.json', '{"state": "completed_finished"}\n')
for p in case.get('make_dirs', []):
    os.makedirs('%s/%s' % (H, p))
put(ENVDIR + '/pyvenv.cfg', 'home = /usr/bin\ninclude-system-site-packages = false\nversion = 3.10.12\n')
os.makedirs(ENVDIR + '/bin')
os.symlink('/usr/bin/python3', PY)
torch_src = {'normal': "__version__ = '2.11.0+cu128'\n", 'avx512': "__version__ = '2.11.0+cu128'\n", 'fail': 'raise SystemExit(3)\n'}[case.get('probe', 'normal')]
cap = 'AVX512' if case.get('probe') == 'avx512' else 'AVX2'
torch_src += ('import types as _t\nbackends = _t.SimpleNamespace(cpu=_t.SimpleNamespace(get_cpu_capability=lambda: %r))\n' % cap)
put(ENVDIR + '/lib/python3.10/site-packages/torch/__init__.py', torch_src)
put('/mnt/fakebin/nvidia-smi', '''#!/bin/bash
case "$*" in
  '') echo "Mon Nov 23 13:30:00 2026"; echo "| NVIDIA-SMI stand-in for the CL574 rehearsal |";;
  *--query-gpu=index,pci.bus_id,memory.used,memory.total*) echo "0, 00000000:02:00.0, 20000, 32607"; echo "1, 00000000:04:00.0, 24085, 32607";;
  *--query-compute-apps=gpu_bus_id,pid,used_memory*) printf '%s\\n' "00000000:04:00.0, 3011940, 10258" "00000000:04:00.0, 777777, 3034" "00000000:02:00.0, 888888, 5000";;
  *) echo "stand-in nvidia-smi: unknown arguments $*" >&2; exit 9;;
esac
''', 0o755)

# 2. stand-in processes
procs = {}
if not case.get('no_job'):
    procs['job'] = at_pid(3011940, [PY, '-B', '-I', '-S', '-c', SLEEP, MXCODE + '/job_formal_local.py', MXCODE + '/job/job_payload.json',
                                    '6ea5b9af' * 8, MXCODE + '/job/job.json', '0' * 64], JOB_ENV, MXCODE)
workers = case.get('workers', 2)
entry_code = 'import os, time\nfor _ in range(%d):\n    if os.fork() == 0:\n        time.sleep(300)\n        os._exit(0)\ntime.sleep(300)\n' % workers
procs['entry'] = at_pid(3012027, [PY, '-B', '-c', entry_code, MXCODE + '/train_entry.py', '--mode', 'train', '--config',
                                  MXCODE + '/configs/cl417-mx-s20261007-v2.json'], ENTRY_ENV, MXCODE)
if case.get('watcher'):
    procs['watcher'] = subprocess.Popen(['/usr/bin/python3', '-c', SLEEP, H + '/ctl/watch4/watch_241_v4.py'], env=SHELL_ENV, cwd='/',
                                        stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
deadline = time.time() + 10
while time.time() < deadline:
    with open('/proc/3012027/task/3012027/children') as f:
        kids = f.read().split()
    if len(kids) >= workers:
        break
    time.sleep(0.05)
obs['entry_children'] = kids
obs['standin_pids'] = {k: p.pid for k, p in procs.items()}

# 4. read-only
for m in ('/home', '/mnt', '/tmp', '/var/tmp', '/dev/shm', '/run'):
    subprocess.run(['/usr/bin/mount', '-o', 'remount,bind,ro', m], check=True)
obs['ro_mounts'] = sorted(ln.split()[1] + ':' + ln.split()[3].split(',')[0] for ln in open('/proc/self/mounts')
                          if ln.split()[1] in ('/', '/home', '/mnt', '/tmp', '/var/tmp', '/dev/shm', '/run', '/mnt/harness'))
# r3: the same lines in /proc/self/mounts order; the last line for a path is the mount that is visible there
obs['mounts_in_order'] = [ln.split()[1] + ':' + ln.split()[3].split(',')[0] for ln in open('/proc/self/mounts')
                          if ln.split()[1] in ('/', '/home', '/mnt', '/tmp', '/var/tmp', '/dev/shm', '/run', '/mnt/harness')]

# 5. the query, as 241's wrapper runs it (r3: the query r2)
with open(os.path.join(HARNESS, 'query_cl574_241_r2.sh'), 'rb') as q:
    r = subprocess.run(['/bin/bash', '--noprofile', '--norc', '-s'],
                       stdin=q, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=SHELL_ENV, cwd='/home/thsxw', timeout=150,
                       preexec_fn=(lambda: os.nice(case['nice'])) if case.get('nice') else None)
obs['rc'] = r.returncode
obs['stdout'] = r.stdout.decode('utf-8', 'replace')
obs['stderr'] = r.stderr.decode('utf-8', 'replace')
obs['alive_after'] = {k: os.path.isdir('/proc/%d' % p.pid) for k, p in procs.items()}
print('OBS ' + json.dumps(obs, sort_keys=True), flush=True)
