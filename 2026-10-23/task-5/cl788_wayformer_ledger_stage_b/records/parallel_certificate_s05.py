"""Compare batch-one shards from four or eight processes with the bound serial rehearsal."""
import argparse
from collections import Counter
import ctypes
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import threading
import time
from types import SimpleNamespace


ROOT = Path('/tmp3/thsxw_wf/cl788')
REHEARSAL = ROOT / 'rehearsal01_20261130_r4'
BUNDLE = REHEARSAL / 'bundle_r5'
TASK = BUNDLE / 'cl788_wayformer_ledger_stage_b'
STAGE = ROOT / 'parallel01_20261130_s05'
FULL_INPUT = ROOT / 'full01_20261130_s05/full/input_check/INPUT_PREFLIGHT.json'
CACHE = REHEARSAL / 'rehearsal/receive'
SERIAL = REHEARSAL / 'rehearsal/certificate'
CACHE_SHA = '3346ca5964a84631692acd91d5d16bf44da8f739519d9e763f9d0dbc289efa8e'
SERIAL_SHA = '5a2ef077902182696c7946da886d517f9cc0b94ccb06085c98b6e276a415d749'
CONTROL_SHA = '1193500afc4f9c7fea6751181585f0d5d0388508273ac4ec13833c959f3ed6a8'
S05_SHA = 'dbcb70cf19223d0122949c58675f860a911fd3850322ac80be02256bb098bf4c'
BINDING_SHA = 'd23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac'
CODE_SHA = '5d87e52a72f648e2e99ea97cc4cc8a953c393ee15af461c5305407e22ac89a8a'
SERIAL_COMPLETE_SHA = '8ff6d78bcf1f03d424fa68df0fa9fcecf72342e6343aefd2789e1eaa3e487ce1'
FIELDS = ('trajectory', 'probability', 'top1')
ACTION_COUNT = 7537

if Path(__file__).resolve().parent == STAGE:
    sys.path[:0] = [str(TASK / 'code'), str(BUNDLE / 'cl471_wayformer_training/cl787_stage_a')]

import numpy as np
from gpu_rehearsal_r4 import GPURehearsal, MIG_UUID, MeasuredAdapter, now
from model import production_adapter
from production_ledger_r3 import predict_window
from run_stage_b_r5 import verify_bundle
from wfledger.history import load_cache_index, load_window
from wfledger.ledger import Ledger
from wfledger.storage import digest, file_sha, json_new, json_verified, npz_new, npz_read


def partition(windows, workers):
    end = 0
    extents = []
    for window in windows:
        start, end = end, end + len(window['actions'])
        extents.append((window['window_id'], start, end))
    width, extra = divmod(end, workers)
    if width < 1:
        raise ValueError('each requested worker must have at least one action')
    assignments = []
    low = 0
    for rank in range(workers):
        high = low + width + int(rank < extra)
        parts = [dict(window_id=wid, first=max(low, a)-a, last=min(high, b)-a)
                 for wid, a, b in extents if max(low, a) < min(high, b)]
        assignments.append(parts)
        low = high
    return assignments


class WindowSlice:
    def __init__(self, base, first, last):
        self.base = base
        self.actions = base.actions[first:last]

    def __getattr__(self, name):
        return getattr(self.base, name)


class TimedAdapter(MeasuredAdapter):
    first_ns = None
    last_ns = None

    def forward(self, fields):
        if len(fields['obj_trajs']) != 1:
            raise ValueError('certificate worker received more than one action')
        if self.first_ns is None:
            self.first_ns = time.perf_counter_ns()
        result = super().forward(fields)
        self.last_ns = time.perf_counter_ns()
        return result


class ProcessGuard(GPURehearsal):
    def __init__(self, run, watch, count):
        super().__init__('certificate_parallel', dict(destination=str(run), training_watch=watch))
        self.count = count
        self.children = []
        self.lock = threading.Lock()
        self.stopping = False

    def start(self, command, env, log):
        with self.lock, log.open('xb') as stream:
            if self.stopping:
                raise RuntimeError('parallel certificate guard is stopping')
            process = subprocess.Popen(command, env=env, stdout=stream, stderr=subprocess.STDOUT)
            self.children.append(process)

    def wait_for_children(self):
        while True:
            results = [child.poll() for child in self.children]
            if any(rc not in (None, 0) for rc in results):
                raise RuntimeError(f'certificate worker failed: {results}')
            if all(rc == 0 for rc in results):
                return
            time.sleep(0.20)

    def stop_children(self):
        with self.lock:
            self.stopping = True
            for child in self.children:
                if child.poll() is None:
                    child.terminate()
        for child in self.children:
            try:
                child.wait(timeout=3)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()

    def abort(self, reason):
        self.stop_children()
        super().abort(reason)

    def write_receipt(self, status, reason=None):
        json_new(self.receipt, dict(status=status, reason=reason, cuda_visible=MIG_UUID, concurrency=self.count,
                 workers=[dict(pid=p.pid, rc=p.poll()) for p in self.children], started=self.started, ended=now(),
                 wall_seconds=time.perf_counter()-self.timer, baseline=self.baseline, during=self.samples,
                 actions=len(self.forwards), batch_histogram=dict(Counter(batch['actions'] for batch in self.forwards))))


def worker(directory, plan_sha, rank):
    plan = json_verified(directory / 'PLAN.json', plan_sha)
    parent = plan['parent_pid']
    if (ctypes.CDLL(None, use_errno=True).prctl(1, signal.SIGTERM, 0, 0, 0) != 0 or os.getppid() != parent
            or directory != STAGE / f"workers_{len(plan['assignments'])}" or os.environ['CUDA_VISIBLE_DEVICES'] != MIG_UUID):
        raise ValueError('worker is outside its admitted parent or device')
    destination = directory / f'worker_{rank}'
    destination.mkdir()
    bindings = json_verified(TASK / 'PRODUCTION_BINDINGS_CL788.json', BINDING_SHA)
    serial = Ledger(SERIAL, SERIAL_SHA)
    rows = {r['window_id']: r for r in load_cache_index(CACHE, CACHE_SHA)['windows']}
    original = {r['window_id']: r for r in serial.windows}
    model, _ = production_adapter(bindings, 20261007, 'cuda:0')
    if model.identity != serial.header['model']:
        raise ValueError('parallel model identity differs from the serial ledger')
    capture = SimpleNamespace(forwards=[])
    adapter = TimedAdapter(model, capture)
    completed = []
    for unit in plan['assignments'][rank]:
        wid, first, last = unit['window_id'], unit['first'], unit['last']
        window = load_window(CACHE, rows[wid])
        meta, arrays = predict_window(WindowSlice(window, first, last), adapter, 'certificate')
        if (meta['actions'] != original[wid]['actions'][first:last] or meta['input_sha256'] != original[wid]['input_sha256'][first:last]
                or meta['batches'] != [[i, i+1] for i in range(last-first)]):
            raise ValueError('worker action identity, input bytes or packing differs')
        shard = destination / (wid + '.npz')
        npz_new(shard, arrays)
        completed.append({**unit, 'sha256': file_sha(shard)})
    json_new(destination / 'RECEIPT.json', dict(pid=os.getpid(), rank=rank, model=model.identity, pieces=completed,
             first_ns=adapter.first_ns, last_ns=adapter.last_ns, batches=capture.forwards))


def complete_windows(directory, serial, receipts):
    results = []
    for row in serial.windows:
        wid = row['window_id']
        pieces = [(receipt['rank'], piece) for receipt in receipts for piece in receipt['pieces'] if piece['window_id'] == wid]
        pieces.sort(key=lambda item: item[1]['first'])
        cursor, parts = 0, []
        for rank, piece in pieces:
            if piece['first'] != cursor or piece['last'] <= cursor:
                raise ValueError('shard pieces overlap or omit actions')
            part = npz_read(directory / f'worker_{rank}' / (wid+'.npz'), piece['sha256'])
            if any(len(part[k]) != piece['last']-cursor for k in FIELDS):
                raise ValueError('shard piece length differs')
            cursor = piece['last']
            parts.append(part)
        if cursor != len(row['actions']):
            raise ValueError('the assembled window does not cover the serial actions')
        arrays = {k: np.concatenate([part[k] for part in parts]) for k in FIELDS}
        shard = directory / (wid + '.npz')
        npz_new(shard, arrays)
        reference = serial.directory / (wid + '.npz')
        expected, actual = row['shard_sha256'], file_sha(shard)
        if file_sha(reference) != expected:
            raise ValueError(f'serial reference shard changed: {wid}')
        result = dict(window_id=wid, key=row['key'], actions=cursor, serial_sha256=expected,
                      concurrent_sha256=actual, identical=actual == expected, bytes=shard.stat().st_size)
        if actual != expected:
            original = npz_read(reference, expected)
            result['array_bytes_equal'] = {k: arrays[k].tobytes() == original[k].tobytes() for k in FIELDS}
            result['max_component_delta_m'] = float(np.max(np.abs(arrays['trajectory'].astype(float) - original['trajectory'])))
            result['max_probability_delta'] = float(np.max(np.abs(arrays['probability'].astype(float) - original['probability'])))
            result['top1_flips'] = int(np.count_nonzero(arrays['top1'] != original['top1']))
        results.append(result)
    return results


def interrupted(signum, _):
    raise KeyboardInterrupt(f'parent received signal {signum}')


def supervise(count, full_sha, watch_sha):
    if Path(__file__).resolve().parent != STAGE:
        raise ValueError('parallel certificate root is outside the named CL788 directory')
    if file_sha(STAGE / 'GATE_AND_SUPPLEMENT_05_CL788_AFTER_R5_r2.md') != S05_SHA:
        raise ValueError('parallel certificate release bytes differ')
    verify_bundle(BUNDLE, TASK / 'SHA256SUMS_CL788_CODE_r5.txt', CODE_SHA)
    proof = json_verified(FULL_INPUT, full_sha)
    if (proof['scope'], proof['checks'], proof['coverage']['all']['n']) != ('full', 'pass', 2915):
        raise ValueError('full cache input acceptance must precede the parallel rehearsal')
    serial = Ledger(SERIAL, SERIAL_SHA)
    completion = json_verified(SERIAL / 'COMPLETE.json', SERIAL_COMPLETE_SHA)
    header = serial.header
    if (completion != dict(ledger_sha256=SERIAL_SHA, windows=4, actions=ACTION_COUNT)
            or header['cache_sha256'] != CACHE_SHA or header['packing'] != 'certificate'
            or header['controls_sha256'] != CONTROL_SHA or not header['fixed_permutation_hold']
            or digest(header['control_record_utf8'].encode()) != CONTROL_SHA):
        raise ValueError('serial rehearsal identity or original hold differs')
    if [w['window_id'] for w in load_cache_index(CACHE, CACHE_SHA)['windows']] != [w['window_id'] for w in serial.windows]:
        raise ValueError('parallel rehearsal is restricted to the original four windows in order')

    directory = STAGE / f'workers_{count}'
    directory.mkdir()
    plan_path = directory / 'PLAN.json'
    assigned = partition(serial.windows, count)
    json_new(plan_path, dict(parent_pid=os.getpid(), seed=20261007, cache_sha256=CACHE_SHA,
                            serial_sha256=SERIAL_SHA, assignments=assigned))
    bindings = json_verified(TASK / 'PRODUCTION_BINDINGS_CL788.json', BINDING_SHA)
    env = bindings['launch']['20261007']['required_process_env']
    worker_env = dict(os.environ, PYTHONHASHSEED=env['PYTHONHASHSEED'], PYTHONPATH=env['PYTHONPATH'],
                      PYTHONDONTWRITEBYTECODE='1', PYTHONBREAKPOINT='0', CUBLAS_WORKSPACE_CONFIG=':4096:8')
    watch = json_verified(STAGE / f'watch_{count}.json', watch_sha)
    watch['gpu_receipt'] = str(directory / 'GPU.json')
    for code in (signal.SIGHUP, signal.SIGTERM, signal.SIGINT):
        signal.signal(code, interrupted)
    print('CL788_PARALLEL_START', json.dumps(dict(time=now(), processes=count, plan_sha256=file_sha(plan_path), seed=20261007)), flush=True)
    with ProcessGuard(directory, watch, count) as guard:
        try:
            for rank in range(count):
                command = [sys.executable, '-B', __file__, 'worker', str(count), file_sha(plan_path), str(rank)]
                guard.start(command, worker_env, directory / f'worker_{rank}.txt')
            guard.wait_for_children()
            receipts = [json.loads((directory / f'worker_{i}/RECEIPT.json').read_bytes()) for i in range(count)]
            for rank, receipt in enumerate(receipts):
                expected = assigned[rank]
                pieces = [{k:v for k,v in item.items() if k != 'sha256'} for item in receipt['pieces']]
                if receipt['pid'] != guard.children[rank].pid or receipt['rank'] != rank or pieces != expected:
                    raise ValueError('worker receipt does not match its process and assigned action range')
                guard.forwards.extend(receipt['batches'])
            if len(guard.forwards) != ACTION_COUNT or any(b['actions'] != 1 for b in guard.forwards):
                raise ValueError('parallel action or batch count differs')
        finally:
            guard.stop_children()

    resources = json.loads((directory / 'GPU.json').read_bytes())
    results = complete_windows(directory, serial, receipts)
    envelope = (max(r['last_ns'] for r in receipts) - min(r['first_ns'] for r in receipts))/1e9
    overlap = (min(r['last_ns'] for r in receipts) - max(r['first_ns'] for r in receipts))/1e9
    if overlap <= 0:
        raise ValueError('the measured forward intervals did not overlap across all requested workers')
    ratios = [r['ratio'] for r in resources['during'] if r['ratio'] is not None]
    step_wall = time.perf_counter() - guard.timer
    summary = dict(processes=count, seed=20261007, actions=ACTION_COUNT, serial_sha256=SERIAL_SHA,
                   gpu_sha256=file_sha(directory / 'GPU.json'), windows=results, all_identical=all(r['identical'] for r in results),
                   guard_baseline=resources['baseline'], guard_samples=len(resources['during']),
                   guard_max_ratio=max(ratios) if ratios else None,
                   forward_envelope_s=envelope, forward_actions_s=ACTION_COUNT/envelope,
                   all_workers_forward_overlap_s=overlap,
                   worker_actions_s=ACTION_COUNT/resources['wall_seconds'], gpu_wall_s=resources['wall_seconds'],
                   step_wall_s=step_wall, step_actions_s=ACTION_COUNT/step_wall,
                   sum_worker_peak_allocated_bytes=sum(max(b['peak_allocated_bytes'] for b in r['batches']) for r in receipts),
                   sum_worker_peak_reserved_bytes=sum(max(b['peak_reserved_bytes'] for b in r['batches']) for r in receipts),
                   logical_output_bytes=sum(p.stat().st_size for p in directory.rglob('*') if p.is_file()))
    json_new(directory / 'RESULT.json', summary)
    print('CL788_PARALLEL_END', json.dumps({**summary, 'time':now(), 'receipt_sha256':file_sha(directory / 'RESULT.json')}, sort_keys=True), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('role', choices=('parent','worker'))
    parser.add_argument('processes', type=int, choices=(4,8))
    parser.add_argument('first')
    parser.add_argument('second')
    args = parser.parse_args()
    if args.role == 'worker':
        worker(STAGE / f'workers_{args.processes}', args.first, int(args.second))
    else:
        supervise(args.processes, args.first, args.second)


if __name__ == '__main__':
    main()
