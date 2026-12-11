"""Observe GPU occupancy and stop only the owned bounded timing group on drift."""

import json
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

from supp04_train_241 import CARD, gpu_state, smi


def applications():
    rows = smi('--query-compute-apps=gpu_uuid,pid,used_gpu_memory', '--format=csv,noheader,nounits')
    result = []
    for raw in rows:
        uuid, pid, used = (field.strip() for field in raw.split(','))
        owner = subprocess.run(['ps', '-p', pid, '-o', 'user:28='], capture_output=True, text=True, timeout=5)
        if owner.returncode or owner.stderr or not owner.stdout.strip():
            raise ValueError(f'GPU application owner unavailable for PID {pid}')
        result.append({'uuid': uuid, 'pid': int(pid), 'used_mib': used, 'owner': owner.stdout.strip()})
    return result


def log(name, value):
    print(name, json.dumps(value, sort_keys=True), flush=True)


def verify_apps(rows, other, leader):
    observed = {(r['uuid'], r['pid']) for r in rows if r['uuid'] != CARD}
    if observed != other:
        raise ValueError('Non-target compute process identities changed')
    if any(r['uuid'] == CARD and os.getpgid(r['pid']) != leader for r in rows):
        raise ValueError('A foreign compute process appeared on the target card')


def run():
    mode, info = sys.argv[1:]
    before = gpu_state()
    seen = applications()
    other = {(r['uuid'], r['pid']) for r in seen if r['uuid'] != CARD}
    verify_apps(seen, other, None)
    log('SUPP04_241_SEGMENT_BEFORE', {'gpu': before, 'apps': seen, 'mode': mode})
    if shutil.which('fincore'):
        cache = subprocess.run(['fincore', '--bytes', '--noheadings', '--output', 'RES,SIZE', 'sample1024/0.h5'],
                               capture_output=True, text=True, timeout=8)
        log('SUPP04_241_CACHE_BEFORE', {'code': cache.returncode, 'output': cache.stdout.strip(),
                                       'error': cache.stderr.strip()})
    else:
        log('SUPP04_241_CACHE_BEFORE', {'status': 'fincore absent'})
    process = subprocess.Popen([sys.executable, '-B', 'supp04_train_241.py', mode, info],
                               stdin=subprocess.DEVNULL, start_new_session=True)
    try:
        end = time.monotonic() + 1180
        while process.poll() is None:
            if time.monotonic() > end:
                raise TimeoutError('Bounded training process exceeded 1180 seconds')
            verify_apps(applications(), other, process.pid)
            time.sleep(1)
    finally:
        if process.poll() is None:
            os.killpg(process.pid, signal.SIGTERM)
            try:
                process.wait(timeout=8)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                process.wait(timeout=8)
        after = gpu_state()
        final_apps = applications()
        log('SUPP04_241_SEGMENT_AFTER', {'gpu': after, 'apps': final_apps, 'mode': mode, 'child_exit': process.returncode})
        verify_apps(final_apps, other, None)
    if process.returncode:
        raise SystemExit(process.returncode)
    output = Path(f'train_{mode}/trial_result.json')
    if not output.is_file():
        raise ValueError('Bounded training did not produce its result')
    subprocess.run(['sha256sum', str(output)], check=True)


if __name__ == '__main__':
    run()
