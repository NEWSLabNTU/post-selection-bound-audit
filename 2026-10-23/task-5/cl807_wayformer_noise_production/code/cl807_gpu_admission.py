"""Use the established CL788 GPU/training monitor with the CL807 volume floor."""

from contextlib import contextmanager
import json
import os
from pathlib import Path
import time

from cl807_artifacts import disk_guard
from gpu_rehearsal_r4 import (DAEMON, GPURehearsal, MIG_UUID, TRAIN_DIR, TRAIN_RUN, WINDOW_ROWS,
                              guard_decision, nvidia, timing_window)
from wfledger.storage import json_new, json_read


FULL02 = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')


def alive(receipt):
    if not receipt.is_file():
        return False
    value = json_read(receipt)
    try:
        with (Path('/proc') / str(int(value['pid'])) / 'cmdline').open('rb') as stream:
            actual = stream.read().split(b'\x00')
    except FileNotFoundError:
        return False
    command = value['command']
    return actual[:len(command)] == [x.encode() for x in command]


def bound_certificates():
    active = []
    for seed in (20261006, 20261007, 20261008):
        source = FULL02 / f'seed_{seed}'
        for launch in (source / 'certificate_r7_a01/launch.json', source / 'serial.launch.json'):
            if alive(launch):
                active.append(str(launch))
    return active


def training_watch():
    data = json_read(DAEMON)['runs'][TRAIN_RUN]
    state = data['state']
    if state == 'finished':
        if (data.get('result') or {}).get('completed_epochs') != 150:
            raise ValueError('third seed finished without the registered epoch count')
        return {}, None
    if state != 'running':
        raise ValueError(f'third seed state is {state}')
    lineage = TRAIN_DIR.parent / 'RUN_LINEAGE.jsonl'
    with lineage.open('rb') as stream:
        rows = stream.read().splitlines()
    run_id = json.loads(rows[-1])['run_id']
    path = (TRAIN_DIR / run_id / 'timing_rank0.jsonl').resolve()
    if path.parent.parent != TRAIN_DIR.resolve():
        raise ValueError('third seed timing path outside the active run')
    info = path.stat()
    base = timing_window(path, (info.st_dev, info.st_ino))
    if base['rows'] != WINDOW_ROWS or time.time() - base['source_mtime'] > 60:
        raise ValueError('third seed has no fresh 60-step baseline')
    return dict(training_pid=data['pid'], timing=str(path), timing_device=info.st_dev, timing_inode=info.st_ino), base


class CPUFloor:
    def __init__(self, work):
        self.work = work
        self.watch, self.base = training_watch()
        json_new(work / 'records/cpu_training_baseline.json', dict(baseline=self.base, monitor=self.watch))
        self.maximum = 1.
        self.samples = 0

    def check(self):
        disk_guard(self.work)
        if self.base is None:
            return
        live = json_read(DAEMON)['runs'][TRAIN_RUN]
        if live['state'] == 'finished' and (live.get('result') or {}).get('completed_epochs') == 150:
            return
        if live['state'] != 'running' or live['pid'] != self.watch['training_pid']:
            raise ValueError('third seed changed while CPU gates were running')
        rows = timing_window(Path(self.watch['timing']), (self.watch['timing_device'], self.watch['timing_inode']),
                             self.base['end_offset'])
        if time.time() - rows['source_mtime'] > 60:
            raise ValueError('third seed timing stream went stale')
        ratio, exceeded = guard_decision(self.base, rows)
        self.samples += 1
        if ratio is not None:
            self.maximum = max(self.maximum, ratio)
        if exceeded:
            raise ValueError(f'CPU 10% training guard failed: ratio={ratio}, baseline={self.base}, live={rows}')


class CL807GPU(GPURehearsal):
    def __init__(self, purpose, work, request):
        super().__init__(purpose, request)
        self.work = work

    def observed(self):
        disk_guard(self.work)
        active = bound_certificates()
        if active:
            raise ValueError(f'CL788 certificate occupies the same bound card: {active}')
        return super().observed()

    def measure(self, adapter):
        bound = super().measure(adapter)
        work = self.work

        class Meter:
            def forward(self, fields):
                disk_guard(work)
                return bound.forward(fields)

        return Meter()


@contextmanager
def guarded(purpose, work):
    listing = nvidia('-L')
    active = bound_certificates()
    watch, base = training_watch()
    root = work / 'records'
    tag = purpose if not (root / (purpose + '.gpu.json')).exists() else purpose + '_resume'
    json_new(root / (tag + '_admission.json'), dict(devices=listing, certificate_processes=active,
             cuda_visible=os.environ.get('CUDA_VISIBLE_DEVICES'), baseline=base, disk_free=disk_guard(work)))
    if active or os.environ.get('CUDA_VISIBLE_DEVICES') != MIG_UUID:
        raise ValueError('certificate overlap or unbound GPU prevents CL807 admission')
    request = dict(destination=str(work), training_watch={**watch, 'gpu_receipt': str(root / (tag + '.gpu.json'))})
    with CL807GPU(purpose, work, request) as monitor:
        yield monitor
