"""Read-only 118 preflight and evidence collection for the bound v4 r2 invocation."""

import base64
import csv
import hashlib
import json
import os
import signal
import stat
import subprocess
import sys
from pathlib import Path


TARGET = 'newslab-118-server'
EVIDENCE = {'policy.json': 'policy.json', 'trace.txt': 'control/trace.txt',
            'stdout.txt': 'control/stdout.txt', 'exit.json': 'control/exit.json'}
SETTINGS = 'uuid,persistence_mode,power.limit,clocks.applications.graphics,clocks.applications.memory'


def smi(kind, fields):
    return [[column.strip() for column in row] for row in csv.reader(subprocess.check_output(
        ['nvidia-smi', f'--query-{kind}={fields}', '--format=csv,noheader,nounits'],
        text=True, timeout=8).splitlines())]


def mount_rows(path):
    return json.loads(subprocess.check_output(
        ['/usr/bin/findmnt', '--json', '--list', '--target', str(path),
         '--output', 'TARGET,SOURCE,FSTYPE,OPTIONS'], timeout=8))['filesystems']


def check_mount(mount, paths):
    expected = (mount['path'], mount['source'], mount['fstype'])
    evidence = {}
    for path in paths:
        rows = mount_rows(path)
        if (len(rows) != 1 or tuple(rows[0].get(key) for key in ('target', 'source', 'fstype')) != expected
                or 'rw' not in rows[0].get('options', '').split(',')):
            raise ValueError(f'Expected writable NAS mount is absent or differs at {path}')
        evidence[str(path)] = rows[0]
    return evidence


def preflight(spec):
    if os.uname().nodename != TARGET:
        raise ValueError('Wrong target host')
    task, replica, h5 = (Path(spec[key]) for key in ('task', 'replica', 'h5'))
    for root in (task, replica):
        if os.path.lexists(root) or root.parent.resolve(strict=True) != root.parent:
            raise ValueError(f'Expected fresh root and canonical parent at {root}')
    uuid, pci, minor = spec['gpu']
    matches = [row for row in smi('gpu', 'uuid,pci.bus_id,minor_number,name') if row[0] == uuid]
    if matches != [[uuid, pci, minor, 'NVIDIA GeForce RTX 4090']]:
        raise ValueError('Assigned GPU identity differs')
    if any(row[0] == uuid for row in smi('compute-apps', 'gpu_uuid,pid')):
        raise ValueError('Assigned GPU already has a compute process')
    if os.geteuid() == 0 or os.geteuid() != os.getuid():
        raise ValueError('Unexpected privileged preflight identity')
    tools = {}
    for name in ('/usr/bin/bwrap', '/usr/bin/strace'):
        path = Path(name)
        info = path.stat()
        if (not stat.S_ISREG(info.st_mode) or info.st_mode & (stat.S_ISUID | stat.S_ISGID)
                or 'security.capability' in os.listxattr(path) or not os.access(path, os.X_OK)):
            raise ValueError(f'Required nonprivileged tool unavailable: {name}')
        tools[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    for name, digest in spec['sources'].items():
        if hashlib.sha256(Path(name).read_bytes()).hexdigest() != digest:
            raise ValueError(f'Existing source digest differs: {name}')
    if h5.resolve(strict=True) != h5 or not h5.is_file():
        raise ValueError('Bound H5 is absent or resolves elsewhere')
    mounts = check_mount(spec['mount'], (Path(spec['mount']['path']), replica.parent, h5))
    return {'host': TARGET, 'gpu': matches[0], 'tools': tools, 'mounts': mounts,
            'fresh_roots': [str(task), str(replica)], 'sources': spec['sources']}


def collect(task):
    if os.uname().nodename != TARGET or task.resolve(strict=True) != task:
        raise ValueError('Readback host or task root differs')
    files = {}
    for name, relative in EVIDENCE.items():
        path = task / relative
        if path.resolve(strict=True) != path or not stat.S_ISREG(path.lstat().st_mode):
            raise ValueError(f'Readback is not a canonical regular file: {name}')
        files[name] = base64.b64encode(path.read_bytes()).decode('ascii')
    ipc = task / 'private_shm'
    if ipc.resolve(strict=True) != ipc:
        raise ValueError('Private IPC backing resolves elsewhere')
    gpu_processes = smi('compute-apps', 'gpu_uuid,pid')
    task_gpu_processes = []
    marker = (str(task) + '/').encode()
    for row in gpu_processes:
        _, pid = row
        proc = Path('/proc') / str(int(pid))
        try:
            if proc.stat().st_uid != os.getuid():
                continue
            cmdline = (proc / 'cmdline').read_bytes()
            cwd = os.readlink(proc / 'cwd')
        except FileNotFoundError:
            continue
        if marker in cmdline or cwd == str(task) or cwd.startswith(str(task) + '/'):
            task_gpu_processes.append(row)
    return {'files': files, 'gpu_processes': gpu_processes, 'task_gpu_processes': task_gpu_processes,
            'gpu_settings': smi('gpu', SETTINGS), 'private_ipc_entries': sorted(os.listdir(ipc))}


if __name__ == '__main__':
    operation, argument, *outer = sys.argv[1:]
    if operation == 'preflight-exec' and outer and outer[1:] == ['-I', '-S', '-B', '-']:
        signal.alarm(30)
        proof = preflight(json.loads(argument))
        print('CL829_V4_R2_PREFLIGHT', json.dumps(proof, sort_keys=True), flush=True)
        signal.alarm(0)
        os.execv(outer[0], outer)
    elif operation == 'collect' and not outer:
        print(json.dumps(collect(Path(argument)), sort_keys=True), flush=True)
    else:
        raise ValueError('Unsupported read-only boundary operation')
