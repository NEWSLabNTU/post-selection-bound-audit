"""Run one preplanned reference-backward smoke segment and verify card cleanup."""

import hashlib
import json
import os
import signal
import subprocess
import sys
from pathlib import Path


ROOT = Path('/home/thsxw/mtr_formal_118/smoke_v1')
PYTHON = '/home/thsxw/cl820/cl823/venv/bin/python'


def apps(uuid):
    raw = subprocess.check_output(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader'], text=True)
    return [row.split(',')[1].strip() for row in raw.splitlines() if row.split(',')[0].strip() == uuid]


def main():
    label, = sys.argv[1:]
    if label not in 'abc' or len(label) != 1:
        raise ValueError('Unknown fixed smoke segment')
    receipt_name = 'reference_smoke_resume.json' if label == 'c' else 'reference_smoke_prepare.json'
    receipt = json.loads((ROOT / 'control' / receipt_name).read_bytes())
    binding = receipt['configs'][label]
    config = Path(binding['path'])
    if config != ROOT / ('reference_smoke_' + label + '.json') or hashlib.sha256(config.read_bytes()).hexdigest() != binding['sha256']:
        raise ValueError('Prepared reference smoke config differs')
    uuid = receipt['card'][1]
    if apps(uuid):
        raise ValueError('Target 4090 has a compute process before launch')
    mode = 'resume' if label == 'c' else 'segment'
    launch = [PYTHON, '-B', str(ROOT / 'entry/entry_launcher.py'), '--mode', mode,
              '--config', str(config), '--config-sha256', binding['sha256']]
    if label == 'c':
        previous = receipt['resume']
        for key, option in [('checkpoint', '--resume-checkpoint'), ('sha256', '--resume-sha256'),
                            ('run_id', '--resume-run-id'), ('root_id', '--resume-root-id')]:
            launch.extend([option, previous[key]])
    environment = dict(os.environ)
    for key in ('CUDA_VISIBLE_DEVICES', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
        environment.pop(key, None)
    environment.update(TMPDIR=str(ROOT / 'tmp'), MPLCONFIGDIR=str(ROOT / 'cache'), XDG_CACHE_HOME=str(ROOT / 'cache'),
                       TORCH_HOME=str(ROOT / 'cache'), PYTHONDONTWRITEBYTECODE='1', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1')
    output = ROOT / 'control' / ('reference_smoke_' + label + '_r2_stdout.txt')
    trace = ROOT / 'control' / ('reference_smoke_' + label + '_r2_trace.txt')
    command = ['/usr/bin/timeout', '--signal=TERM', '--kill-after=10s', '1200s', '/usr/bin/strace',
               '-f', '-e', 'trace=%file', '-s', '4096', '-o', str(trace), *launch]
    with output.open('xb') as stream:
        child = subprocess.Popen(command, cwd=ROOT, env=environment, stdin=subprocess.DEVNULL,
                                 stdout=stream, stderr=subprocess.STDOUT)
        def interrupted(signum, _frame):
            if child.poll() is None:
                child.send_signal(signal.SIGTERM)
            raise SystemExit(128 + signum)
        for kind in (signal.SIGHUP, signal.SIGTERM, signal.SIGINT):
            signal.signal(kind, interrupted)
        status = child.wait(timeout=1230)
    after = apps(uuid)
    print(output.read_text(encoding='utf-8', errors='replace'), end='')
    print('REFERENCE_SMOKE_EXIT', json.dumps({'label': label, 'status': status, 'gpu_compute_after': after,
          'config_sha256': binding['sha256'], 'trace_sha256': hashlib.sha256(trace.read_bytes()).hexdigest()}, sort_keys=True), flush=True)
    if status != 0 or after:
        raise RuntimeError('Reference smoke did not exit cleanly')


if __name__ == '__main__':
    main()
