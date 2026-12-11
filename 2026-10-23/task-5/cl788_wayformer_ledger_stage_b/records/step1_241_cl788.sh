#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
import datetime
import json
import os
from pathlib import Path
import shutil
import subprocess

def run(*args):
    p = subprocess.run(args, capture_output=True, text=True, timeout=12)
    if p.returncode != 0 or p.stderr.strip():
        raise ValueError(f'{args!r} status={p.returncode} stdout={p.stdout!r} stderr={p.stderr!r}')
    return p.stdout

root = Path('/mnt/evo')
mount = run('findmnt', '-n', '-o', 'TARGET,SOURCE,MAJ:MIN', '--target', str(root)).strip()
before = {k: shutil.disk_usage(k).free for k in ('/mnt/evo', '/home/thsxw')}
compute = run('nvidia-smi', '--query-compute-apps=gpu_uuid,pid,used_gpu_memory', '--format=csv,noheader').splitlines()
active = []
unavailable = []
for line in run('ps', '-eo', 'pid=,user=,stat=,comm=').splitlines():
    pid, user, state, comm = line.strip().split(maxsplit=3)
    if state.startswith(('Z', 'X')) or 'I' in state or int(pid) == os.getpid():
        continue
    proc = Path('/proc') / pid
    cwd = []
    handles = 0
    inaccessible = False
    try:
        where = os.readlink(proc / 'cwd')
        if where == '/mnt/evo' or where.startswith('/mnt/evo/'):
            cwd = ['same_mount']
    except PermissionError:
        inaccessible = True
    except (FileNotFoundError, ProcessLookupError):
        pass
    try:
        for fd in (proc / 'fd').iterdir():
            try:
                linked = os.readlink(fd)
            except (FileNotFoundError, ProcessLookupError):
                continue
            except PermissionError:
                inaccessible = True
                break
            if linked.startswith('/mnt/evo/'):
                handles += 1
    except PermissionError:
        inaccessible = True
    except (FileNotFoundError, ProcessLookupError):
        pass
    being_gpu = any((', ' + pid + ',') in row for row in compute)
    if cwd or handles or being_gpu:
        active.append(dict(pid=int(pid), user=user, state=state, comm=comm,
                           cwd_under_mount=bool(cwd), open_mount_fds=handles,
                           gpu=being_gpu, proc_visibility_partial=inaccessible))
    if inaccessible:
        unavailable.append(int(pid))

print('CL788_241', json.dumps(dict(taipei=datetime.datetime.now().astimezone().isoformat(),
    mount=mount, free_bytes=before, nvidia_compute=compute, jobs_visible=active,
    proc_visibility_limited=len(unavailable), io_pressure=Path('/proc/pressure/io').read_text().splitlines()), sort_keys=True))
CL788_PY
