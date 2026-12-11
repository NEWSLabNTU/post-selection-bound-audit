"""GPU 0 MIG admission, training impact guard, and per-forward measurements."""
from collections import Counter
from datetime import datetime
from pathlib import Path
import json
import math
import os
import re
import statistics
import subprocess
import threading
import time

from wfledger.storage import json_new

MIG_UUID = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
MIG_PARENT = 'GPU-d675772b-2b14-5155-8855-14786b425f58'
TRAIN_UUID = 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'
TRAIN_RUN = 'formal-s20261008-v1'
TRAIN_DIR = Path('/tmp3/thsxw_wf/train') / TRAIN_RUN / 'runs'
DAEMON = Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json')
WINDOW_ROWS = 60
POLL_SECONDS = 2
EXCESS_RATIO = 1.10


def now():
    return datetime.now().astimezone().isoformat(timespec='milliseconds')


def nvidia(*options):
    result = subprocess.run(['nvidia-smi', *options], capture_output=True, text=True, timeout=8)
    if result.returncode or result.stderr.strip():
        raise ValueError(f'nvidia-smi {options!r}: rc={result.returncode}, stderr={result.stderr!r}')
    return result.stdout


def gpu0_admission(listing, compute_rows, visible):
    lines = listing.splitlines()
    start = next(i for i, r in enumerate(lines) if r.startswith('GPU 0:'))
    end = next(i for i, r in enumerate(lines[start + 1:], start + 1) if r.startswith('GPU '))
    instances = re.findall(r'UUID: (MIG-[a-f0-9-]+)\)', '\n'.join(lines[start + 1:end]))
    if (visible != MIG_UUID or MIG_PARENT not in lines[start] or instances != [MIG_UUID]
            or TRAIN_UUID not in lines[end] or not lines[end].startswith('GPU 1:')):
        raise ValueError('requested and observed device identity differ')
    apps = []
    for line in compute_rows.splitlines():
        if not line.strip():
            continue
        m = re.fullmatch(r'\s*((?:GPU|MIG)-[a-f0-9-]+)\s*,\s*(\d+)\s*', line)
        if not m:
            raise ValueError('cannot parse GPU process readback')
        apps.append(dict(uuid=m[1], pid=int(m[2])))
    if any(row['uuid'] in (MIG_PARENT, MIG_UUID) for row in apps):
        raise ValueError('GPU 0 MIG is occupied')
    return apps


def timing_window(path, expected_identity, floor=0):
    """Use complete positive batch_s rows, preserving their exact file offsets."""
    with Path(path).open('rb') as stream:
        st = os.fstat(stream.fileno())
        if (st.st_dev, st.st_ino) != expected_identity or not 0 <= floor <= st.st_size:
            raise ValueError('training timing source changed')
        offset = max(floor, st.st_size - 131072)
        if offset:
            stream.seek(offset - 1)
            aligned = stream.read(1) == b'\n'
            if offset == floor and not aligned:
                raise ValueError('training comparison floor splits a row')
        else:
            aligned = True
        stream.seek(offset)
        data = stream.read(st.st_size - offset)
    if not aligned:
        partial, sep, data = data.partition(b'\n')
        offset += len(partial) + len(sep)
    if not data.endswith(b'\n'):
        data = data[:data.rfind(b'\n') + 1]
    end = offset + len(data)
    lines = data.splitlines(keepends=True)[-WINDOW_ROWS:]
    values = [json.loads(line) for line in lines]
    seconds = [row['batch_s'] for row in values]
    if any(not math.isfinite(s) or s <= 0 for s in seconds):
        raise ValueError('invalid training batch duration')
    return dict(begin_offset=end - sum(map(len, lines)), end_offset=end, rows=len(values),
                median_batch_s=statistics.median(seconds) if seconds else None,
                end_epoch=values[-1]['epoch'] if values else None, source_mtime=st.st_mtime)


def guard_decision(baseline, interval):
    if interval['median_batch_s'] is None:
        return None, False
    ratio = interval['median_batch_s'] / baseline['median_batch_s']
    return ratio, ratio > EXCESS_RATIO


class MeasuredAdapter:
    def __init__(self, adapter, guard):
        self.adapter = adapter
        self.guard = guard
        self.identity = adapter.identity

    def forward(self, fields):
        import torch
        device = self.adapter.device
        torch.cuda.synchronize(device)
        torch.cuda.reset_peak_memory_stats(device)
        start = time.perf_counter()
        result = self.adapter.forward(fields)
        torch.cuda.synchronize(device)
        self.guard.forwards.append(dict(actions=len(fields['obj_trajs']),
                                        seconds=time.perf_counter()-start,
                                        peak_allocated_bytes=torch.cuda.max_memory_allocated(device),
                                        peak_reserved_bytes=torch.cuda.max_memory_reserved(device)))
        return result


class GPURehearsal:
    """The watchdog acts on this process only and never writes to the trainer."""
    def __init__(self, op, request):
        self.op = op
        self.output = Path(request['destination'])
        self.watch = request['training_watch']
        self.receipt = Path(self.watch['gpu_receipt'])
        self.before = self.receipt.with_suffix('.before.json')
        self.samples = []
        self.forwards = []
        self.done = threading.Event()
        self.thread = None

    def __enter__(self):
        listing = nvidia('-L')
        apps = gpu0_admission(listing, nvidia('--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader'),
                              os.environ.get('CUDA_VISIBLE_DEVICES'))
        self.started, self.timer = now(), time.perf_counter()
        self.baseline = None
        train = json.loads(DAEMON.read_bytes())['runs'][TRAIN_RUN]
        if train.get('state') == 'running':
            if train.get('card') != 'gpu1' or {'uuid': TRAIN_UUID, 'pid': train.get('pid')} not in apps:
                raise ValueError('training process is not verified on GPU 1')
            self.path = Path(self.watch['timing']).resolve()
            if self.path.name != 'timing_rank0.jsonl' or TRAIN_DIR.resolve() != self.path.parent.parent:
                raise ValueError('training timing file is outside the pinned run')
            if train['pid'] != self.watch['training_pid']:
                raise ValueError('training process changed since step-one probe')
            self.identity = self.watch['timing_device'], self.watch['timing_inode']
            self.baseline = timing_window(self.path, self.identity)
            if self.baseline['rows'] != WINDOW_ROWS or time.time() - self.baseline['source_mtime'] > 60:
                raise ValueError('not enough live timing rows for the guard baseline')
        elif (train.get('state') != 'finished'
              or (train.get('result') or {}).get('completed_epochs') != 150):
            raise ValueError('training state is neither confirmed running nor finished')
        json_new(self.before, dict(step=self.op, pid=os.getpid(), time=self.started, cuda_visible=MIG_UUID,
                                  apps=apps, trainer=train.get('state'), baseline=self.baseline,
                                  concurrency=1, threshold_ratio=EXCESS_RATIO))
        if self.baseline is not None:
            self.thread = threading.Thread(target=self.monitor, daemon=True)
            self.thread.start()
        return self

    def measure(self, adapter):
        return MeasuredAdapter(adapter, self)

    def observed(self):
        window = timing_window(self.path, self.identity, self.baseline['end_offset'])
        if time.time() - window['source_mtime'] > 60:
            raise ValueError('training timing stream went stale')
        ratio, exceeded = guard_decision(self.baseline, window)
        row = {**window, 'time': now(), 'ratio': ratio, 'guard_exceeded': exceeded}
        self.samples.append(row)
        return exceeded

    def monitor(self):
        while not self.done.wait(POLL_SECONDS):
            try:
                exceeded = self.observed()
            except Exception as exc:
                self.abort(f'timing monitor failed: {type(exc).__name__}: {exc}')
                return
            if exceeded:
                self.abort('training batch median exceeded 110% of the pre-step median')
                return

    def abort(self, reason):
        try:
            self.write_receipt('hold', reason)
            print(reason, flush=True)
        finally:
            os._exit(75)

    def write_receipt(self, status, reason=None):
        batches = list(self.forwards)
        forwards_seconds = sum(row['seconds'] for row in batches)
        counts = Counter(r['actions'] for r in batches)
        disk = None
        if self.op in ('formal', 'certificate') and self.output.is_dir():
            disk = sum(p.stat().st_size for p in self.output.iterdir() if p.is_file())
        json_new(self.receipt, dict(step=self.op, status=status, reason=reason, cuda_visible=MIG_UUID,
                                    concurrency=1, started=self.started, ended=now(),
                                    wall_seconds=time.perf_counter()-self.timer,
                                    baseline=self.baseline, during=self.samples, batch_histogram=dict(counts),
                                    actions=sum(r['actions'] for r in batches), forward_seconds=forwards_seconds,
                                    forward_batches=batches, output_logical_bytes=disk))

    def __exit__(self, exc_type, error, traceback):
        self.done.set()
        if self.thread:
            self.thread.join()
        if error is not None:
            self.write_receipt('failed', f'{exc_type.__name__}: {error}')
            return False
        try:
            exceeded = self.baseline is not None and self.observed()
        except Exception as exc:
            self.write_receipt('hold', f'last training observation failed: {exc}')
            raise
        if exceeded:
            self.write_receipt('hold', 'terminal training median exceeded the 10% guard')
            raise RuntimeError('terminal training median exceeded the 10% guard')
        self.write_receipt('pass')
        return False
