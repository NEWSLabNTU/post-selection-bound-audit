"""Read-only remote component. A request supplies the previous timing offset and 60 batches."""
import base64
import collections
import hashlib
import json
import os
from pathlib import Path
import stat
import statistics
import time
import zlib
from datetime import datetime

BASE = Path('/tmp3/thsxw_wf/cl788')
FULL = BASE/'full02_20261130_r6/seed_20261006'
PAIR = BASE/'rehearsal01_20261130_r4/rehearsal'
ROOTS = dict(pair_formal=PAIR/'formal', pair_certificate=PAIR/'certificate',
             formal=FULL/'formal', partial=FULL/'certificate_r7_a01/ledger')
TIMING = Path('/tmp3/thsxw_wf/train/formal-s20261008-v1/runs/38af0583069d4375a18e7f356c61f25f/timing_rank0.jsonl')
PER_SECOND = 8 * 1024 * 1024


def now():
    return datetime.now().astimezone().isoformat(timespec='milliseconds')


class Guard:
    def __init__(self, previous):
        self.f = TIMING.open('rb')
        ino = os.fstat(self.f.fileno()).st_ino
        if previous is None:
            self.f.seek(max(0, TIMING.stat().st_size-65536))
            self.f.readline()
            rows = list(self.new_rows())
            self.window = collections.deque((row['batch_s'] for row in rows[-60:]), maxlen=60)
            assert len(self.window) == 60
            self.baseline = statistics.median(self.window)
            self.count, self.peak = 0, self.baseline
            self.started = now()
        else:
            assert ino == previous['inode'] and TIMING.stat().st_size >= previous['offset']
            self.f.seek(previous['offset'])
            self.window = collections.deque(previous['window'], maxlen=60)
            self.baseline = previous['baseline']
            self.count, self.peak = previous['count'], previous['peak']
            self.started = previous['started']
        self.inode = ino
        self.check()

    def new_rows(self):
        while True:
            start = self.f.tell()
            line = self.f.readline()
            if not line.endswith(b'\n'):
                self.f.seek(start)
                return
            row = json.loads(line)
            assert 0 < row['batch_s'] < float('inf')
            yield row

    def check(self):
        for row in self.new_rows():
            self.window.append(row['batch_s'])
            value = statistics.median(self.window)
            self.count += 1
            self.peak = max(self.peak, value)
            if value >= self.baseline * 1.10:
                print("GUARD_STOP", json.dumps(dict(time=now(), base=self.baseline, line=self.baseline*1.10,
                      observed=value, peak=self.peak, epoch=row['epoch'], batch=row['batch_idx'],
                      checks=self.count, started=self.started)), flush=True)
                raise SystemExit(41)

    def state(self):
        return dict(inode=self.inode, offset=self.f.tell(), window=list(self.window), baseline=self.baseline,
                    threshold=self.baseline*1.10, peak=self.peak, count=self.count, time=now(), started=self.started)


def inventory():
    entries = []
    for role, root in ROOTS.items():
        assert root.resolve() == root
        for p in sorted(root.iterdir()):
            assert not p.is_symlink() and p.is_file()
            st = p.stat()
            entries.append(dict(role=role, name=p.name, size=st.st_size, mtime_ns=st.st_mtime_ns))
    return entries


if JOB['op'] == 'inventory':
    print('INVENTORY', json.dumps(inventory(), separators=(',', ':')))
else:
    guard = Guard(JOB.get('previous'))
    if JOB['op'] == 'read':
        encoded = bytearray()
        start = time.monotonic()
        total = 0
        compressor = zlib.compressobj(1)
        for role, name, offset, length, size, mtime in JOB['pieces']:
            path = ROOTS[role] / name
            assert path.parent == ROOTS[role] and path.resolve() == path
            with path.open('rb') as source:
                st = os.fstat(source.fileno())
                assert stat.S_ISREG(st.st_mode) and (st.st_size, st.st_mtime_ns) == (size, mtime)
                source.seek(offset)
                remaining = length
                while remaining:
                    guard.check()
                    block = source.read(min(remaining, 128*1024))
                    assert block
                    encoded.extend(compressor.compress(block))
                    remaining -= len(block)
                    total += len(block)
                    time.sleep(max(0, start+total/PER_SECOND-time.monotonic()))
                assert os.fstat(source.fileno()).st_mtime_ns == mtime
        encoded.extend(compressor.flush())
        guard.check()
        print('DATA', base64.b64encode(encoded).decode('ascii'), flush=True)
    guard.check()
    print('GUARD', json.dumps(guard.state(), separators=(',', ':')), flush=True)
