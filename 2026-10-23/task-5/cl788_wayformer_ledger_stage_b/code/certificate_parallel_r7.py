"""Use the registered batch-one writer in parallel, then audit four windows serially."""

from collections import Counter
import ctypes
import os
from pathlib import Path
import shutil
import signal
import subprocess
import threading
import time

from gpu_rehearsal_r4 import GPURehearsal, MIG_UUID, now
from model import production_adapter
from production_ledger_r3 import predict_window, verify_previous
from wfledger.history import load_cache_index, load_window
from wfledger.ledger import Ledger
from wfledger.storage import file_sha, json_new, json_verified, npz_new


def action_count(row):
    occupied = sum(value is not None for value in row['slot_ids']) - 1
    return 1 + occupied * (1 + len(row['candidate_ids']))


def assignments(rows, count):
    groups = [[] for _ in range(count)]
    loads = [0] * count
    order = sorted(range(len(rows)), key=lambda i: (-action_count(rows[i]), i))
    for i in order:
        worker = min(range(count), key=lambda index: (loads[index], index))
        groups[worker].append(i)
        loads[worker] += action_count(rows[i])
    if not all(groups):
        raise ValueError('every certificate worker needs an actual window')
    return [sorted(group) for group in groups]


class ParallelGuard(GPURehearsal):
    def __init__(self, destination, watch, count):
        super().__init__('certificate_parallel_r7', dict(destination=str(destination), training_watch=watch))
        self.count = count
        self.children = []
        self.summaries = []
        self.failure = None
        self.lock = threading.Lock()

    def start(self, role, command, env, logfile):
        with self.lock, logfile.open('xb', buffering=0) as log:
            if self.failure:
                raise RuntimeError(self.failure)
            child = subprocess.Popen(command, env=env, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
            self.children.append((role, child))
            print(f'R7_CHILD role={role} pid={child.pid}', flush=True)

    def wait(self):
        while not self.failure:
            rows = [child.poll() for _, child in self.children]
            if any(code not in (None, 0) for code in rows):
                raise RuntimeError(f'certificate child exit codes: {rows}')
            if all(code == 0 for code in rows):
                return
            time.sleep(0.2)
        raise RuntimeError(self.failure)

    def stop_children(self):
        with self.lock:
            for _, child in self.children:
                if child.poll() is None:
                    child.terminate()
            for _, child in self.children:
                try:
                    child.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    child.kill()
                    child.wait()

    def abort(self, reason):
        self.failure = reason
        self.stop_children()

    def write_receipt(self, status, reason=None):
        calls = sum(report['new_actions'] for report in self.summaries)
        json_new(self.receipt, dict(status='hold' if self.failure else status, reason=self.failure or reason,
                  cuda_visible=MIG_UUID, concurrency=self.count, started=self.started, ended=now(),
                  wall_seconds=time.perf_counter() - self.timer, baseline=self.baseline, during=self.samples,
                  actions=calls, batch_histogram={'1': calls} if calls else {},
                  forward_seconds=sum(report['forward_seconds'] for report in self.summaries),
                  workers=[dict(role=role, pid=child.pid, rc=child.poll()) for role, child in self.children],
                  summaries=self.summaries))


class BatchOne:
    def __init__(self, adapter):
        self.adapter = adapter
        self.identity = adapter.identity
        self.calls = 0
        self.forward_seconds = 0.0

    def forward(self, arrays):
        import torch

        if len(arrays['obj_trajs']) != 1:
            raise ValueError('parallel certificate requires precisely one action per forward')
        start = time.perf_counter()
        result = self.adapter.forward(arrays)
        torch.cuda.synchronize(self.adapter.device)
        self.calls += 1
        self.forward_seconds += time.perf_counter() - start
        return result


def persist_window(destination, window, adapter, header, prior=None):
    wid = window.identity
    target = destination / (wid + '.npz')
    if prior and wid in prior['windows']:
        source = Path(prior['path'])
        row = verify_previous(source, header, window, prior)
        with (source / target.name).open('rb') as existing, target.open('xb') as out:
            shutil.copyfileobj(existing, out)
            out.flush()
            os.fsync(out.fileno())
        if file_sha(target) != row['shard_sha256']:
            raise ValueError('resumed certificate shard failed readback')
    else:
        row, outputs = predict_window(window, adapter, 'certificate')
        npz_new(target, outputs)
        row['shard_sha256'] = file_sha(target)
    receipt = destination / (wid + '.json')
    json_new(receipt, row)
    return dict(receipt_sha256=file_sha(receipt), shard_sha256=row['shard_sha256'], actions=len(row['actions']))


def assert_worker_parent(expected):
    if ctypes.CDLL(None, use_errno=True).prctl(1, signal.SIGTERM, 0, 0, 0) != 0 or os.getppid() != expected:
        raise ValueError('worker is outside its digest-bound certificate parent')
    if os.environ['CUDA_VISIBLE_DEVICES'] != MIG_UUID:
        raise ValueError('certificate worker did not inherit the formal card')


def worker(attempt, plan_sha, role, rank):
    plan = json_verified(attempt / 'PLAN.json', plan_sha)
    assert_worker_parent(plan['parent_pid'])
    import torch

    rows = load_cache_index(plan['cache'], plan['cache_sha256'])['windows']
    audit = role == 'audit'
    indices = plan['audit'] if audit else plan['assignments'][rank]
    destination = attempt / ('serial_four' if audit else 'ledger')
    header = json_verified(attempt / 'ledger/HEADER.json', plan['header_sha256'])
    bindings = json_verified(plan['bindings']['path'], plan['bindings']['sha256'])
    checkpoint = plan['third_checkpoint']
    adapter, _ = production_adapter(bindings, plan['seed'], 'cuda:0', checkpoint)
    if adapter.identity != header['model']:
        raise ValueError('certificate worker model differs from the formal ledger')
    metered = BatchOne(adapter)
    start = time.perf_counter()
    proof = {}
    recomputed = 0
    prior = None if audit else plan.get('prior')
    for pos in indices:
        row = rows[pos]
        window = load_window(plan['cache'], row)
        result = persist_window(destination, window, metered, header, prior)
        if result['actions'] != action_count(row):
            raise ValueError('certificate window count differs from the frozen action scope')
        proof[window.identity] = result
        if prior is None or window.identity not in prior['windows']:
            recomputed += result['actions']
    if metered.calls != recomputed:
        raise ValueError('physical batch-one forwards differ from recomputed action count')
    json_new(attempt / f'{role}_{rank}.json', dict(pid=os.getpid(), role=role, rank=rank, windows=proof,
             new_actions=metered.calls, logical_actions=sum(x['actions'] for x in proof.values()),
             forward_seconds=metered.forward_seconds, worker_seconds=time.perf_counter() - start,
             allocated_peak_bytes=torch.cuda.max_memory_allocated(adapter.device),
             reserved_peak_bytes=torch.cuda.max_memory_reserved(adapter.device)))


def read_worker(attempt, role, rank, pid, expected, destination):
    report = json_verified(attempt / f'{role}_{rank}.json', file_sha(attempt / f'{role}_{rank}.json'))
    if ((report['role'], report['rank'], report['pid']) != (role, rank, pid) or set(report['windows']) != set(expected)):
        raise ValueError('certificate worker receipt disagrees with the process or assigned windows')
    for wid, receipt in report['windows'].items():
        shard = destination / (wid + '.npz')
        row = json_verified(destination / (wid + '.json'), receipt['receipt_sha256'])
        if (row['window_id'], row['shard_sha256'], len(row['actions']), file_sha(shard)) != (
                wid, receipt['shard_sha256'], receipt['actions'], receipt['shard_sha256']):
            raise ValueError('durable certificate window receipt disagrees with the saved payload')
    return report


def same_shards(parallel, serial, four):
    return [dict(window_id=wid, parallel_sha256=parallel[wid]['shard_sha256'],
                 serial_sha256=serial[wid]['shard_sha256'],
                 parallel_receipt_sha256=parallel[wid]['receipt_sha256'],
                 serial_receipt_sha256=serial[wid]['receipt_sha256'],
                 receipt_identical=parallel[wid]['receipt_sha256'] == serial[wid]['receipt_sha256'],
                 identical=parallel[wid]['shard_sha256'] == serial[wid]['shard_sha256']) for wid in four]


def write_complete(destination, rows, proofs, expected_actions):
    ordered = [row['window_id'] for row in rows]
    if set(ordered) != set(proofs) or len(ordered) != len(proofs):
        raise ValueError('certificate shards do not cover the accepted window scope exactly')
    index_rows = [json_verified(destination / (wid + '.json'), proofs[wid]['receipt_sha256']) for wid in ordered]
    actions = sum(len(row['actions']) for row in index_rows)
    if actions != expected_actions:
        raise ValueError('certificate receipt action total differs from the accepted scope')
    index = destination / 'INDEX.json'
    json_new(index, dict(header_sha256=file_sha(destination / 'HEADER.json'), windows=index_rows))
    digest = file_sha(index)
    Ledger(destination, digest)
    json_new(destination / 'COMPLETE.json', dict(ledger_sha256=digest, windows=len(rows), actions=actions))
    return dict(directory=str(destination), sha256=digest)
