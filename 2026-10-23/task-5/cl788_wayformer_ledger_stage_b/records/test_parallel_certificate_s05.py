"""Exercise ordered shard assembly and detect a one-value change before using the GPU."""
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from gpu_rehearsal_r4 import guard_decision
from parallel_certificate_s05 import FIELDS, ProcessGuard, complete_windows, partition
from wfledger.storage import file_sha, npz_new


def expect(name, actual, reference):
    print(f'{name} observed={actual!r} expected={reference!r}')
    if actual != reference:
        raise ValueError(name)


def data_for(n):
    return dict(trajectory=np.arange(n*720, dtype=np.float32).reshape(n, 6, 60, 2),
                probability=np.full((n,6), 1/6, dtype=np.float32), top1=np.zeros(n, dtype=np.int32))


base = Path(__file__).parent / 's05_parallel_fixture_01'
base.mkdir()
reference = base / 'serial'
reference.mkdir()
windows, arrays = [], {}
for i, n in enumerate((17,5,8,6)):
    wid = f'window_{i}'
    data = data_for(n)
    shard = reference / (wid+'.npz')
    npz_new(shard, data)
    windows.append(dict(window_id=wid, key=dict(anchor_us=i), actions=list(range(n)), shard_sha256=file_sha(shard)))
    arrays[wid] = data

serial = SimpleNamespace(directory=reference, windows=windows)
for count, mutate in [(4, False), (8, False), (8, True)]:
    directory = base / f'workers_{count}_{mutate}'
    directory.mkdir()
    assignments = partition(windows, count)
    expect(f'{count} processes', len(assignments), count)
    receipts = []
    for rank, assigned in enumerate(assignments):
        folder = directory / f'worker_{rank}'
        folder.mkdir()
        pieces = []
        for piece in assigned:
            wid = piece['window_id']
            data = {key: arrays[wid][key][piece['first']:piece['last']].copy() for key in FIELDS}
            if mutate and rank == 0:
                data['probability'][0,0] += np.float32(0.01)
            shard = folder / (wid+'.npz')
            npz_new(shard, data)
            pieces.append({**piece, 'sha256':file_sha(shard)})
        receipts.append(dict(rank=rank, pieces=pieces))
    rows = complete_windows(directory, serial, receipts)
    expect(f'{count} processes exact assembled shards (mutated={mutate})', [r['identical'] for r in rows], [not mutate, True, True, True])
    expect(f'{count} processes output action count', sum(r['actions'] for r in rows), 36)


class Child:
    def __init__(self, rc):
        self.rc, self.terminations = rc, 0

    def poll(self):
        return self.rc

    def terminate(self):
        self.terminations += 1
        self.rc = -15

    def wait(self, timeout=None):
        return self.rc


guard = ProcessGuard(base, dict(gpu_receipt=str(base/'UNUSED.json')), 4)
guard.children = [Child(None), Child(0), Child(None), Child(0)]
guard.stop_children()
expect('guard stops active child processes only', [p.terminations for p in guard.children], [1,0,1,0])
expect('guard refuses admission of later workers', guard.stopping, True)
expect('unchanged step-time guard permits an 8% increase', guard_decision({'median_batch_s':1.0},{'median_batch_s':1.08})[1], False)
expect('unchanged step-time guard stops an 11% increase', guard_decision({'median_batch_s':1.0},{'median_batch_s':1.11})[1], True)
