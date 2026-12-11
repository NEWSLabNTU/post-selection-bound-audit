"""Check the CL722 process, device and input bindings before a trial segment."""
import hashlib
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

from trial_stats import check_mig


TASK = Path('/tmp3/thsxw_cl722_mtr_trial_20261128')
STATE = Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json')
RID = 'formal-s20261008-v1'
SOURCE = Path('/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch')
WF_CACHE = Path('/tmp3/thsxw_wf/repack/lzf/train-s02-batch-0001-wayformer-full-a2')


def command(*args):
    return subprocess.run(args, capture_output=True, check=True, text=True, timeout=8).stdout


def file_sha(path):
    result = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(2**20), b''):
            result.update(block)
    return result.hexdigest()


def confined(path, root):
    real = path.resolve(strict=True)
    if real != path or root not in real.parents:
        raise ValueError(f'path lies outside its canonical root: {path}')
    return real


def read_bound(path, expected):
    content = path.read_bytes()
    actual = hashlib.sha256(content).hexdigest()
    if actual != expected:
        raise ValueError(f'{path.name} SHA-256 expected={expected} observed={actual}')
    return json.loads(content)


def file_facts(path):
    status = path.stat()
    return {key: getattr(status, f'st_{key}') for key in ('size', 'dev', 'ino', 'mtime_ns', 'ctime_ns')}


def check_training_product(path, certificate, expected_digest):
    if certificate['sha256'] != expected_digest or certificate['facts'] != file_facts(path):
        raise ValueError(f'published SHA-256 or verified file identity changed for {path.name}')


def active_wayformer():
    state = json.loads(STATE.read_text(encoding='utf-8'))
    current = state['runs'][RID]
    if current['state'] != 'running' or current['card'] != 'gpu1':
        raise ValueError(f'Wayformer identity must be running on gpu1, observed={current["state"]}/{current["card"]}')
    pid = current['pid']
    if not isinstance(pid, int) or Path(f'/proc/{pid}').stat().st_uid != os.getuid():
        raise ValueError('the pinned Wayformer trainer is not an active process of this account')
    return {'run_identity': RID, 'pid': pid, 'state': current['state'], 'card': current['card'],
            'config': current['config'], 'config_sha256': current['config_sha256']}


def require_idle_mig(required_uuid):
    lines = command('nvidia-smi', '-L').splitlines()
    if not lines or not lines[0].startswith('GPU 0: '):
        raise ValueError('GPU 0 is absent from nvidia-smi -L')
    parents = re.findall(r'UUID: (GPU-[^)]+)', lines[0])
    gpu_zero_lines = lines[1:next((i for i, line in enumerate(lines[1:], 1) if line.startswith('GPU ')), len(lines))]
    instances = [value for line in gpu_zero_lines for value in re.findall(r'UUID: (MIG-[^)]+)', line)]
    if len(parents) != 1 or len(instances) != 1:
        raise ValueError(f'expected one GPU 0 parent and one MIG, observed={parents}/{instances}')
    check_mig(instances[0], required_uuid)
    rows = command('nvidia-smi', '--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader').splitlines()
    applications = [line.strip() for line in rows if line.partition(',')[0].strip() in (parents[0], required_uuid)]
    if applications:
        raise ValueError(f'GPU 0 MIG already has compute applications: {applications}')
    smi = command('nvidia-smi', '-i', '0')
    lines = smi.partition('MIG devices:')[2].partition('Processes:')[0].splitlines()
    sizes = [int(match[1]) for line in lines if (match := re.search(r'\d+MiB /\s*(\d+)MiB', line))]
    if not sizes:
        raise ValueError('nvidia-smi did not report the MIG total memory')
    return {'uuid': required_uuid, 'nvidia_smi_mig_total_mib': sizes[0], 'occupied': False}


def resource_free():
    with open('/proc/meminfo', encoding='ascii') as source:
        ram = next(int(line.split()[1]) * 1024 for line in source if line.startswith('MemAvailable:'))
    return {'shm_free_bytes': shutil.disk_usage('/dev/shm').free, 'ram_available_bytes': ram}


def require_memory_envelope(estimated):
    actual = resource_free()
    expected_shared = estimated['shared_tensor_bound_bytes']
    if 2 * expected_shared > actual['shm_free_bytes']:
        raise ValueError(f'worker tensor envelope {expected_shared} exceeds half of available /dev/shm {actual["shm_free_bytes"]}')
    return {**estimated, **actual}
