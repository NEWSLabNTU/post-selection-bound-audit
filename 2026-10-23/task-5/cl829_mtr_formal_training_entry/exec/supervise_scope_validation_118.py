"""PROPOSED attended 118 validation. Do not send before the separate authorization.

This controller uses the standard library only. The first CUDA-capable Python
process is traced from exec and installs the mandatory guard before normal site.
"""

import base64
import hashlib
import json
import os
import signal
import subprocess
import time
from pathlib import Path


ROOT = Path('/home/thsxw/mtr_formal_118/scope_recovery_v1')
REPLICA = Path('/home/thsxw/labdrive_home/mtr_formal/scope_recovery_v1')


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def write(path, raw):
    with path.open('xb') as handle:
        handle.write(raw)


def gpu_pids(uuid):
    raw = subprocess.check_output(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader'], text=True)
    return [row.split(',')[1].strip() for row in raw.splitlines() if row.split(',')[0].strip() == uuid]


def run(packet):
    if os.uname().nodename != 'newslab-118-server':
        raise ValueError('Target host differs')
    subprocess.run(['nvidia-smi'], check=True)
    if packet['write_roots'] != [str(ROOT), str(REPLICA)] or packet['max_seconds'] != 400:
        raise ValueError('Review-bound scope or time limit differs')
    if gpu_pids(packet['gpu_uuid']):
        raise RuntimeError('Bound GPU is occupied; no launch')
    for path in (ROOT, REPLICA, Path(packet['denied_probe'] + '_1'), Path(packet['denied_probe'] + '_2')):
        if os.path.lexists(path):
            raise ValueError('Fresh validation or probe path exists; preserve it and stop')
    for path, expected in packet['preexisting_sha256'].items():
        if sha(Path(path).read_bytes()) != expected:
            raise ValueError('Existing bound source differs: ' + path)
    decoded = {}
    for name, item in packet['files'].items():
        if '/' in name or '\\' in name:
            raise ValueError('Packet file leaves its own directory')
        raw = base64.b64decode(item['base64'], validate=True)
        if sha(raw) != item['sha256']:
            raise ValueError('Proposed packet bytes differ')
        decoded[name] = raw
    policy = json.loads(decoded['policy.json'])
    expected_env = policy['environment']
    if any(os.environ.get(key) != value for key, value in expected_env.items()):
        raise ValueError('Cache environment was not applied before controller startup')
    ROOT.mkdir(mode=0o700)
    REPLICA.mkdir(mode=0o700)
    for directory in ('code', 'control', 'runs'):
        (ROOT / directory).mkdir()
    for path in expected_env.values():
        Path(path).mkdir(parents=True, exist_ok=False)
    for name, raw in decoded.items():
        parent = ROOT if name.endswith('.json') else ROOT / 'code'
        write(parent / name, raw)
    environment = dict(os.environ)
    environment.pop('MKL_NUM_THREADS', None)
    environment.update(packet['science_environment'])
    command = ['/usr/bin/strace', '-f', '-qq', '-ttt', '-yy', '-s', '4096', '-e',
               'trace=%file,%process,fchmod,fchown,fsetxattr,fremovexattr,ftruncate,fallocate',
               '-o', str(ROOT / 'control/trace.txt'), policy['interpreter'], '-I', '-S', '-B',
               str(ROOT / 'code/recovery_scope_guard.py'), str(ROOT / 'policy.json'),
               packet['files']['policy.json']['sha256'], str(ROOT / 'config.json'),
               packet['files']['config.json']['sha256']]
    active = None
    interrupted = []

    def stop_owned_group(kind):
        if active is not None and active.poll() is None:
            os.killpg(active.pid, kind)

    def interrupted_handler(kind, frame):
        interrupted.append(kind)
        stop_owned_group(signal.SIGTERM)

    for kind in (signal.SIGHUP, signal.SIGINT, signal.SIGTERM):
        signal.signal(kind, interrupted_handler)
    started, timed_out, status = time.monotonic(), False, None
    try:
        with (ROOT / 'control/stdout.txt').open('xb') as output:
            active = subprocess.Popen(command, cwd=ROOT, env=environment, stdin=subprocess.DEVNULL,
                                      stdout=output, stderr=subprocess.STDOUT, start_new_session=True)
            try:
                status = active.wait(timeout=400)
            except subprocess.TimeoutExpired:
                timed_out = True
                stop_owned_group(signal.SIGTERM)
                try:
                    status = active.wait(timeout=20)
                except subprocess.TimeoutExpired:
                    stop_owned_group(signal.SIGKILL)
                    status = active.wait(timeout=10)
    finally:
        stop_owned_group(signal.SIGTERM)
    after = gpu_pids(packet['gpu_uuid'])
    receipt = {'schema': 'cl829-scope-validation-v1', 'status': status,
               'timed_out': timed_out, 'interrupted': interrupted,
               'elapsed_seconds': time.monotonic() - started, 'gpu_compute_after': after,
               'config_sha256': packet['files']['config.json']['sha256'],
               'policy_sha256': packet['files']['policy.json']['sha256'],
               'trace_sha256': sha((ROOT / 'control/trace.txt').read_bytes()),
               'stdout_sha256': sha((ROOT / 'control/stdout.txt').read_bytes())}
    write(ROOT / 'control/exit.json', (json.dumps(receipt, sort_keys=True, indent=2) + '\n').encode())
    print('CL829_SCOPE_VALIDATION_EXIT', json.dumps(receipt, sort_keys=True), flush=True)
    if status != 0 or timed_out or interrupted or after:
        raise RuntimeError('Bounded validation did not close successfully; preserve first evidence')
