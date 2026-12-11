"""Keep the bounded CL829 118 segment attached and verify GPU cleanup."""

import hashlib
import json
import os
import signal
import subprocess
import sys
from pathlib import Path


ROOT = Path('/home/thsxw/mtr_formal_118/smoke_v1')
PYTHON = Path('/home/thsxw/cl820/cl823/venv/bin/python')


def apps(uuid):
    raw = subprocess.check_output(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader'], text=True)
    return [row.split(',')[1].strip() for row in raw.splitlines() if row.split(',')[0].strip() == uuid]


def main():
    receipt = json.loads((ROOT / 'prepare_resume_receipt_supp05.json').read_bytes())
    raw = receipt['config']
    config = Path(raw['path'])
    if config != ROOT / 'configs/resume_b_supp05.json' or hashlib.sha256(config.read_bytes()).hexdigest() != raw['sha256']:
        raise ValueError('Bound smoke config differs')
    uuid = receipt['card'][1]
    if apps(uuid):
        raise ValueError('Target 4090 has a compute process before launch')
    if not receipt['strace_path']:
        raise RuntimeError('No strace for continuous access evidence')
    environ = dict(os.environ)
    for key in ('CUDA_VISIBLE_DEVICES', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
        environ.pop(key, None)
    environ.update(TMPDIR=str(ROOT / 'tmp'), MPLCONFIGDIR=str(ROOT / 'cache'), XDG_CACHE_HOME=str(ROOT / 'cache'),
                   TORCH_HOME=str(ROOT / 'cache'), PYTHONDONTWRITEBYTECODE='1', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1')
    launch = [str(PYTHON), '-B', str(ROOT / 'entry/entry_launcher.py'), '--mode', 'resume',
              '--config', str(config), '--config-sha256', raw['sha256'], '--resume-checkpoint', receipt['resume']['checkpoint'], '--resume-sha256', receipt['resume']['sha256'], '--resume-run-id', receipt['resume']['run_id'], '--resume-root-id', receipt['resume']['root_id']]
    trace = [receipt['strace_path'], '-f', '-e', 'trace=%file', '-s', '4096', '-o', str(ROOT / 'control/trace_b_supp05.txt')]
    bounded = ['/usr/bin/timeout', '--signal=TERM', '--kill-after=10s', '400s', *trace, *launch]
    with (ROOT / 'control/resume_b_supp05_stdout.txt').open('xb') as out:
        child = subprocess.Popen(bounded, cwd=ROOT, env=environ, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT)

        def interrupted(signum, _frame):
            if child.poll() is None:
                child.send_signal(signal.SIGTERM)
            raise SystemExit(128 + signum)

        for kind in (signal.SIGHUP, signal.SIGTERM, signal.SIGINT):
            signal.signal(kind, interrupted)
        try:
            status = child.wait(timeout=420)
        except subprocess.TimeoutExpired:
            child.send_signal(signal.SIGTERM)
            status = child.wait(timeout=25)
            raise RuntimeError(f'Bound smoke exceeded its wrapper deadline. Exit {status}')
    after = apps(uuid)
    output = (ROOT / 'control/resume_b_supp05_stdout.txt').read_text(encoding='utf-8', errors='replace')
    print(output, end='')
    print(json.dumps({'kind': 'CL829_SMOKE_SEGMENT_EXIT', 'status': status, 'gpu_compute_after': after,
                     'bounded_config_sha256': raw['sha256']}, sort_keys=True), flush=True)
    if status != 0 or after:
        raise RuntimeError('Smoke did not reach a clean successful exit')


if __name__ == '__main__':
    main()



