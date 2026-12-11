"""Bind a fresh 142 probe and the previous full input acceptance to one four-window run."""
import argparse
from hashlib import sha256
import json
from pathlib import Path


task = Path(__file__).resolve().parents[1]
t5 = task.parent
records = task / 'records'
logs = t5 / 'cl471_wayformer_training/remote/ssh142_log'
stage = '/tmp3/thsxw_wf/cl788/parallel01_20261130_s05'
mig = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'


def check(label, actual, expected):
    print(f'{label} observed={actual} expected={expected}', flush=True)
    if actual != expected:
        raise ValueError(label)


def read(number):
    directory = logs / f'{number:04d}_10.2.15.142'
    meta = json.loads((directory/'meta.json').read_bytes())
    raw = (directory/'stdout.txt').read_bytes()
    check(f'#{number} rc', meta['rc'], 0)
    check(f'#{number} stdout digest', sha256(raw).hexdigest(), meta['stdout_sha256'])
    return raw.decode().splitlines(), meta


def row(lines, tag):
    value, = [json.loads(line.split(' ',1)[1]) for line in lines if line.startswith(tag + ' ')]
    return value


def write_new(path, payload):
    with path.open('xb') as handle:
        handle.write(payload)
    return sha256(payload).hexdigest()


def main():
    p = argparse.ArgumentParser()
    p.add_argument('concurrency', type=int, choices=[4,8])
    p.add_argument('gpu_probe', type=int)
    p.add_argument('input_check', type=int)
    p.add_argument('operator_sha')
    args = p.parse_args()
    count = args.concurrency
    lines, meta = read(args.gpu_probe)
    gpu = row(lines, 'CL788_142')
    train = row(lines, 'CL788_142_TRAINING')
    check('MIG identity and idle', (gpu['gpu0_mig'], gpu['gpu0_idle'], gpu['enough_space']), (mig, True, True))
    check('training identity', train['seed'], 20261008)
    if train['state'] == 'running':
        check('training card and sample count', (train['card'], train['rows']), ('gpu1',60))
    else:
        check('training completed identity', (train['state'], train['result']['completed_epochs']), ('finished',150))
    inputs, _ = read(args.input_check)
    final = row(inputs, 'CL788_STEP_END')
    check('registered predecessor', (final['step'], final['scope'], final['host'], final['rc'], final['receipt_body']['checks']),
          ('input_check','full',142,0,'pass'))
    full_sha = final['receipt']['sha256']
    operator = records / 'parallel_certificate_s05.py'
    check('bound parallel operator', sha256(operator.read_bytes()).hexdigest(), args.operator_sha)
    out = dict(snapshot_sha256=meta['stdout_sha256'], timing=train.get('timing'), training_pid=train.get('pid'),
               timing_device=train.get('timing_device'), timing_inode=train.get('timing_inode'))
    watch_sha = write_new(records/f'watch_parallel_s05_{count}.json', (json.dumps(out, sort_keys=True)+'\n').encode())
    script = f'''#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
R='{stage}'
export CUDA_VISIBLE_DEVICES='{mig}' CUDA_DEVICE_ORDER=PCI_BUS_ID CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1
printf '%s  %s\\n' '{args.operator_sha}' "$R/parallel_certificate_s05.py" | sha256sum -c -
exec /home/thsxw/cl464/venv310/bin/python -B "$R/parallel_certificate_s05.py" parent {count} {full_sha} {watch_sha}
'''
    request_sha = write_new(records/f'run_parallel_s05_{count}_142.sh', script.encode())
    print(f'CL788_PARALLEL_REQUEST count={count} request_sha={request_sha} watch_sha={watch_sha} full_input_sha={full_sha}')


if __name__ == '__main__':
    main()
