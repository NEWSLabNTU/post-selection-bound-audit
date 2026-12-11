"""Validate the mounted namespace before invoking the unchanged entry launcher."""

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from gpu_boundary_v2_layout import DEVICES, ENVIRONMENT, LEGACY, PYTHON, REPLICA, TASK, device_identity


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    config_sha, = sys.argv[1:]
    root = Path(TASK)
    policy = json.loads((root / 'policy.json').read_bytes())
    if not sys.flags.isolated or not sys.flags.no_site or not sys.dont_write_bytecode:
        raise ValueError('Guard inherited ordinary site initialization')
    if any(os.environ.get(name) != value for name, value in policy['environment'].items()):
        raise ValueError('Effective sandbox environment differs')
    if any(not Path(path).is_dir() for path in set(ENVIRONMENT.values())):
        raise ValueError('Fresh cache directory missing')
    status = Path('/proc/self/status').read_text()
    limits = dict(line.split(':', 1) for line in status.splitlines() if ':' in line)
    if int(limits['CapEff'].strip(), 16) != 0:
        raise ValueError('Effective capabilities were not dropped')
    mounts = {}
    for line in Path('/proc/self/mountinfo').read_text().splitlines():
        first, second = line.split(' - ', 1)
        fields = first.split()
        mounts[fields[4]] = (fields[3], set(fields[5].split(',')), second.split()[0])
    must_readonly = ('/', '/proc', '/dev', '/sys', '/home/thsxw/labdrive_home')
    must_write = (TASK, REPLICA, '/dev/shm')
    if any('ro' not in mounts[path][1] for path in must_readonly) or any('rw' not in mounts[path][1] for path in must_write):
        raise ValueError('Mount boundary differs')
    if not mounts['/dev/shm'][0].endswith('/private_shm'):
        raise ValueError('Shared memory does not come from the dedicated fresh backing directory')
    if set(os.listdir('/dev')) != {'shm', *(Path(path).name for path in DEVICES)}:
        raise ValueError('Sandbox character-device inventory differs')
    for row in policy['observed_devices']:
        observed = device_identity(row['path'], Path(row['path']).lstat(), policy['uvm_major'])
        if observed != row:
            raise ValueError('Sandbox device differs from host provenance')
    config = root / 'config.json'
    if sha(config) != config_sha:
        raise ValueError('Actual training configuration differs')
    expected = policy['sources']
    for name, digest in expected.items():
        if sha(Path(name)) != digest:
            raise ValueError('Actual bound source bytes differ: ' + name)
    namespaces = {name: os.readlink('/proc/self/ns/' + name) for name in ('pid', 'ipc', 'mnt')}
    if any(namespaces[name] == policy['host_namespaces'][name] for name in namespaces):
        raise ValueError('Namespace isolation did not take effect')
    print('CL829_V2_PREINIT', json.dumps({'pid': os.getpid(), 'namespaces': namespaces, 'caps': 0,
          'policy_sha256': sha(root / 'policy.json'), 'config_sha256': config_sha,
          'environment': policy['environment'], 'devices': policy['observed_devices'],
          'mounts': {name: [mounts[name][0], sorted(mounts[name][1]), mounts[name][2]]
                     for name in (*must_readonly, *must_write)}}, sort_keys=True), flush=True)
    child = [PYTHON, '-I', '-S', '-B', LEGACY + '/entry/entry_launcher.py', '--mode', 'segment',
             '--config', str(config), '--config-sha256', config_sha]
    os.execve(child[0], child, dict(os.environ))


if __name__ == '__main__':
    main()
