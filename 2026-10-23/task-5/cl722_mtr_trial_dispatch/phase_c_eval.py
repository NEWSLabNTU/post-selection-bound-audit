"""Measure synchronized full native forward across independent CUDA processes."""

import argparse
import contextlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

from phase_c_run import cuda_setup, sampler_fields
from trial_guard import TASK, WF_CACHE, active_wayformer, read_bound
from trial_run_r5 import NvidiaPeak, outputs, require_files
from timing_windows import snapshot


TOTAL_ROWS = 384
WINDOW_S = 24
WARMUP = 8
NS = 10**9


def read_json(path):
    return json.loads(path.read_bytes())


def signal(root, requested):
    pending = root / 'go_pending.json'
    outputs(root, pending.name, requested)
    os.link(pending, root / 'go.json')


def wait_for_start(root):
    path = root / 'go.json'
    deadline = time.monotonic() + 165
    while not path.is_file() and time.monotonic() < deadline:
        time.sleep(0.05)
    if not path.is_file():
        raise TimeoutError('No coordinator start within the startup cap')
    return read_json(path)


def worker(root, mode, count, index, plan_sha):
    plan = read_bound(TASK / 'trial_input_plan.json', plan_sha)
    if os.environ.get('CUDA_VISIBLE_DEVICES') != plan['mig_uuid'] or root.resolve(strict=True) != root or root.parent != TASK:
        raise ValueError('Child process task or MIG binding differs')
    activity = active_wayformer()
    manifest = require_files(plan, mode)
    torch, cls, cfg, seed = cuda_setup(plan, mode, activity)
    if torch.cuda.get_device_properties(0).total_memory != 42406903808:
        raise ValueError('Child observed incorrect MIG capacity')
    from trial_data import ExistingTrainingCache
    from trial_eval import to_gpu

    source = TASK if mode == 'MTR' else WF_CACHE
    data = ExistingTrainingCache(source, manifest, '0.h5', cfg['max_num_roads'])
    if len(data) < TOTAL_ROWS:
        raise ValueError('Batch 0001 cannot supply the disjoint preload')
    indices = range(index, TOTAL_ROWS, count)
    try:
        cached = [data[i] for i in indices]
    finally:
        data.close_files()
    result = {'worker': index, 'pid': os.getpid(), 'preload_first': index, 'preload_stride': count,
              'preload_records': len(cached), 'seed': seed, 'events': [], 'status': 'startup_failure',
              'torch_mig_total_bytes': torch.cuda.get_device_properties(0).total_memory}
    torch.cuda.reset_peak_memory_stats()
    phase = 'startup'
    try:
        model = cls(cfg).cuda().eval()
        with torch.no_grad():
            def forward(row):
                batch = to_gpu(data.collate_fn([row]))
                value = model(batch)
                torch.cuda.synchronize()
                del value

            for i in range(WARMUP):
                forward(cached[i % len(cached)])
            outputs(root, f'worker_{index}_ready.json', {'worker': index, 'pid': os.getpid()})
            schedule = wait_for_start(root)
            if schedule.get('aborted'):
                result['status'] = 'aborted_before_timed_loop'
            else:
                start, stop = schedule['start_ns'], schedule['stop_ns']
                while time.monotonic_ns() < start:
                    time.sleep(min(0.01, max(0, (start - time.monotonic_ns()) / NS)))
                phase = 'timed_loop'
                result['loop_enter_ns'] = time.monotonic_ns()
                while (began := time.monotonic_ns()) < stop:
                    forward(cached[len(result['events']) % len(cached)])
                    result['events'].append([began, time.monotonic_ns()])
                result['loop_exit_ns'] = time.monotonic_ns()
                result['status'] = 'complete'
    except torch.cuda.OutOfMemoryError as exc:
        result.update(status='oom', phase=phase, error=str(exc))
    except (RuntimeError, TimeoutError) as exc:
        if phase != 'startup':
            raise
        result.update(status='startup_failure', phase=phase, error=str(exc))
    finally:
        result['peak_allocated_bytes'] = torch.cuda.max_memory_allocated()
        outputs(root, f'worker_{index}_result.json', result)


def score_windows(results, schedule):
    first = max(schedule['start_ns'], *(row['loop_enter_ns'] for row in results))
    last = min(schedule['stop_ns'], *(row['loop_exit_ns'] for row in results))
    if first >= last:
        raise ValueError('No positive all-process timing overlap')
    for row in results:
        row['common_window_samples'] = sum(first <= start < end <= last for start, end in row['events'])
    count = sum(row['common_window_samples'] for row in results)
    if any(not row['common_window_samples'] for row in results):
        raise ValueError('A worker completed no forward fully inside the common overlap')
    return {'common_window_start_ns': first, 'common_window_end_ns': last,
            'common_window_seconds': (last - first) / NS, 'common_window_samples': count,
            'samples_per_second': count * NS / (last - first)}


def concurrent_evaluation(root, mode, count, plan_sha, timing):
    if count not in (1, 4, 8) or TOTAL_ROWS % count:
        raise ValueError('Unexpected Phase C ladder or preload partition')
    workers = []
    result = {'model': mode, 'processes': count, 'batch_size': 1, 'input_boundary': 'ram_collate_transfer',
              'forward_boundary': 'native_forward_with_loss', 'distinct_records_preloaded': TOTAL_ROWS,
              'warmup_batches_per_process': WARMUP, 'disk_during_timed_loops': False,
              'weights': 'untrained', 'status': 'startup_failure'}
    initial = snapshot(timing)
    before = initial
    ended = initial
    schedule = {'aborted': True}
    with NvidiaPeak() as sampler:
        try:
            for index in range(count):
                log = root / f'worker_{index}.log'
                argv = ['timeout', '--foreground', '-k', '5s', '230s', sys.executable, '-B', str(TASK / 'phase_c_eval.py'),
                        str(root), mode, str(count), str(index), plan_sha]
                with log.open('xb') as stream:
                    workers.append(subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=stream, stderr=stream))
            deadline = time.monotonic() + 155
            while time.monotonic() < deadline and not any(proc.poll() is not None for proc in workers):
                if all((root / f'worker_{index}_ready.json').is_file() for index in range(count)):
                    start = time.monotonic_ns() + 350_000_000
                    schedule = {'start_ns': start, 'stop_ns': start + WINDOW_S * NS}
                    before = snapshot(timing)
                    break
                time.sleep(0.1)
            signal(root, schedule)
            if 'stop_ns' in schedule:
                while time.monotonic_ns() < schedule['stop_ns']:
                    time.sleep(0.02)
                ended = snapshot(timing)
        finally:
            if workers and not (root / 'go.json').exists():
                with contextlib.suppress(FileExistsError):
                    signal(root, {'aborted': True})
            statuses = [proc.wait() for proc in workers]
            if ended == initial:
                ended = snapshot(timing)
    result.update(sampler_fields(sampler), worker_exit_codes=statuses, timed_schedule=schedule)
    records = []
    for index, rc in enumerate(statuses):
        path = root / f'worker_{index}_result.json'
        if rc and rc != 124:
            log = (root / f'worker_{index}.log').read_text(encoding='utf-8', errors='replace')
            raise RuntimeError(f'C4 worker {index} failed outside the recognized OOM/startup paths: {log[-2700:]}')
        records.append(read_json(path) if path.is_file() else {'worker': index, 'status': 'startup_timeout'})
    if len(records) == count and all(row['status'] == 'complete' for row in records):
        result.update(score_windows(records, schedule), status='complete', r7_scope='timed_loop')
    else:
        result.update(status='oom' if any(row['status'] == 'oom' for row in records) else 'startup_failure',
                      r7_scope='startup_through_worker_exit' if 'aborted' in schedule else 'timed_loop_attempt')
    result['workers'] = [{key: value for key, value in row.items() if key != 'events'} for row in records]
    return result, before, ended


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('root', type=Path)
    parser.add_argument('model', choices=('MTR', 'Wayformer'))
    parser.add_argument('count', type=int, choices=(1, 4, 8))
    parser.add_argument('index', type=int)
    parser.add_argument('plan_sha')
    args = parser.parse_args()
    worker(args.root, args.model, args.count, args.index, args.plan_sha)


if __name__ == '__main__':
    main()
