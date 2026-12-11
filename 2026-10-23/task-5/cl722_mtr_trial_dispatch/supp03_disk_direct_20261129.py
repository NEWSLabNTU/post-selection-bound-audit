"""Measure task-file O_DIRECT bytes without inspecting payload buffers."""

import argparse
import fcntl
import json
import mmap
import os
import threading
import time
from concurrent.futures import ThreadPoolExecutor, wait
from pathlib import Path

from phase_c_windows import clean_pair, snapshot
from trial_guard import TASK, active_wayformer, check_training_product, confined, read_bound


CHUNK = 4 * 2**20
MAX_BYTES = 16 * 2**30
PLAN_SHA = 'b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc'


def spans(size, readers):
    length = MAX_BYTES // readers
    if readers not in (1, 8) or size < MAX_BYTES or length % CHUNK:
        raise ValueError('Invalid O_DIRECT measurement bounds')
    if readers == 1:
        return [(0, length)]
    starts = [(size - length) * i // (readers - 1) // CHUNK * CHUNK for i in range(readers)]
    if any(b - a < length for a, b in zip(starts, starts[1:])):
        raise ValueError('Eight O_DIRECT spans would overlap')
    return [(start, length) for start in starts]


def read_range(path, offset, limit, ready, cancelled, timing):
    flags = os.O_RDONLY | os.O_DIRECT | os.O_NOFOLLOW
    descriptor = os.open(path, flags)
    try:
        if not (fcntl.fcntl(descriptor, fcntl.F_GETFL) & os.O_DIRECT):
            raise ValueError('O_DIRECT is absent from the live descriptor')
        with mmap.mmap(-1, CHUNK) as buffer:
            ready.wait(timeout=8)
            nbytes = 0
            while nbytes < limit and time.monotonic() < timing['stop'] and not cancelled.is_set():
                actual = os.preadv(descriptor, [buffer], offset + nbytes)
                if actual != CHUNK:
                    raise ValueError(f'Unexpected O_DIRECT short read at offset {offset + nbytes}: {actual}')
                nbytes += actual
        return {'offset': offset, 'assigned_bytes': limit, 'read_bytes': nbytes, 'o_direct': True}
    finally:
        os.close(descriptor)


def read_measurement(path, layout, formal):
    duration = {}
    def start_clock():
        duration['start'] = time.monotonic()
        duration['stop'] = duration['start'] + 55.0

    ready = threading.Barrier(len(layout) + 1, action=start_clock)
    cancelled = threading.Event()
    cancel_reason = None
    with ThreadPoolExecutor(max_workers=len(layout), thread_name_prefix='cl722_direct_io') as pool:
        planned = [pool.submit(read_range, path, offset, limit, ready, cancelled, duration) for offset, limit in layout]
        ready.wait(timeout=8)
        while True:
            finished, pending = wait(planned, timeout=0.5)
            if not pending:
                break
            try:
                if active_wayformer() != formal:
                    raise ValueError('Formal Wayformer identity changed during O_DIRECT')
                for completed in finished:
                    if completed.exception() is not None:
                        raise completed.exception()
            except Exception as exc:
                cancel_reason = exc
                cancelled.set()
                break
    elapsed = time.monotonic() - duration['start']
    if cancel_reason is not None:
        raise cancel_reason
    performance = [job.result() for job in planned]
    total = sum(row['read_bytes'] for row in performance)
    if not (0 < total <= MAX_BYTES and 0 < elapsed <= 60):
        raise ValueError(f'Direct I/O bound differs: bytes={total}, seconds={elapsed}')
    return {'total_bytes': total, 'elapsed_s': elapsed, 'mb_s': total / elapsed / 1e6,
            'per_reader': performance, 'direct': True, 'read_block_bytes': CHUNK}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('readers', type=int, choices=(1, 8))
    parser.add_argument('--previous', type=json.loads)
    args = parser.parse_args()
    if Path.cwd() != TASK:
        raise ValueError('Working directory differs from the CL722 task')
    plan = read_bound(TASK / 'trial_input_plan.json', PLAN_SHA)
    path = confined(TASK / '0.h5', TASK)
    file_plan = plan['products']['MTR']['0.h5']
    check_training_product(path, file_plan['certificate'], file_plan['expected_sha256'])
    formal = active_wayformer()
    if formal['pid'] != 1040823:
        raise ValueError(f'Formal Wayformer changed since setup: {formal!r}')
    timing_root = Path('/tmp3/thsxw_wf/train/formal-s20261008-v1/runs')
    timing_path = confined(Path(plan['wayformer_timing_path']), timing_root)
    previous = args.previous or {'device': timing_path.stat().st_dev, 'inode': timing_path.stat().st_ino, 'offset': 0}
    before = snapshot(timing_path)
    result = read_measurement(path, spans(path.stat().st_size, args.readers), formal)
    closing = snapshot(timing_path)
    if active_wayformer() != formal:
        raise ValueError('Formal Wayformer identity changed by the end of O_DIRECT')
    timing = clean_pair(timing_path, previous, before, closing, include_median=True)
    print('CL722_DIRECT_DISK', json.dumps({'mount': '/tmp3', 'file': str(path), 'readers': args.readers,
          'formal': formal, 'observed': result, 'wayformer_timing': timing}, sort_keys=True))


if __name__ == '__main__':
    main()
