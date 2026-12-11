"""CL612 local rehearsal: query_sources_cl612_241.sh inside its own user, mount and PID namespace (WSL only; nothing runs on 241).
Started by wsl_run_query_cl612.sh as root of a new user namespace with private tmpfs at /home, /mnt, /tmp, /var/tmp, /dev/shm, /run, /
read-only and the harness bound read-only at /mnt/harness (the CL587 method).  Puts the stand-in files of cases_query_cl612.json at the
server paths, a stand-in interpreter at the payload's python path (a venv over /usr/bin/python3) and a stand-in nvidia-smi; makes every
tmpfs read-only; pipes the script's exact bytes into bash --noprofile --norc -s; prints one OBS line.

usage: python3 -I -B world_query_cl612.py   (inside the namespace)"""
import json, os, subprocess

HARNESS = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HARNESS, 'cases_query_cl612.json'), encoding='utf-8') as f:
    case = json.load(f)
ENVDIR = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'


def put(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'xb') as f:
        f.write(data.encode('utf-8'))


put(ENVDIR + '/pyvenv.cfg', 'home = /usr/bin\ninclude-system-site-packages = true\nversion = 3.10.12\n')
os.makedirs(ENVDIR + '/bin')
os.symlink('/usr/bin/python3', ENVDIR + '/bin/python')
put('/mnt/fakebin/nvidia-smi', '#!/bin/bash\necho "| NVIDIA-SMI stand-in for the CL612 local rehearsal |"\n')
os.chmod('/mnt/fakebin/nvidia-smi', 0o755)
for label, text in case['standins'].items():
    kind, rel = label.split(':', 1)
    put((case['purelib'] if kind == 'lib' else case['unitraj_root']) + '/' + rel, text)
for m in ('/home', '/mnt', '/tmp', '/var/tmp', '/dev/shm', '/run'):
    subprocess.run(['/usr/bin/mount', '-o', 'remount,bind,ro', m], check=True)
mounts = [ln.split()[1] + ':' + ln.split()[3].split(',')[0] for ln in open('/proc/self/mounts')
          if ln.split()[1] in ('/', '/home', '/mnt', '/tmp', '/var/tmp', '/dev/shm', '/run', '/mnt/harness')]
with open(os.path.join(HARNESS, 'query_sources_cl612_241.sh'), 'rb') as f:
    script = f.read()
env = {'PATH': '/mnt/fakebin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin', 'HOME': '/home/thsxw', 'LANG': 'C.UTF-8', 'SHELL': '/bin/bash'}
r = subprocess.run(['/bin/bash', '--noprofile', '--norc', '-s'], input=script, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env,
                   cwd='/home/thsxw', timeout=300)
print('OBS ' + json.dumps({'rc': r.returncode, 'stdout_latin1': r.stdout.decode('latin-1'), 'stderr': r.stderr.decode('utf-8', 'replace'),
                           'mounts_in_order': mounts}, sort_keys=True), flush=True)
