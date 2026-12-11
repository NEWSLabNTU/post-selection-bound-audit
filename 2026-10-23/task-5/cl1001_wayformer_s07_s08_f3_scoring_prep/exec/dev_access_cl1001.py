"""CL1001: one development label access for the exploratory reads (supplement 02 placebo, owner FDE ruling).
EXPLORATORY. Mirrors candidate_01/access_io.py open_access (b84aff20): check_split on 'dev' with an explicit unlock,
a log reservation before the H5 is opened, the whole-H5 digest read on the same descriptor, hard-link-only label
groups, each window read at most once, and a closing log row. Differences from access_io: the log heading names
CL1001 and the rows carry the caller's extra fields (purpose digests); the unlock is built here from the registered
Wayformer plan (no signature: owner rule 2026-12-07, development exploratory reads go through check_split + log)."""
import fcntl
import hashlib
import json
import os
import re
import sys
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

REAL_H5 = Path('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5')
REAL_SHA = 'b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560'
PLAN = Path('/home/thsxw/cl812_s06_production_01/wayformer_plan_v1_0.md')
PLAN_SHA = '405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e'
COMMON_DIR = Path('/home/thsxw/cl131/formal_s20261007/code')
COMMON_SHA = '26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa'


def require(ok, msg):
    if not ok:
        print('STOP', msg, flush=True)
        raise SystemExit(2)


def fsha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(4 << 20), b''):
            h.update(b)
    return h.hexdigest()


def log_row(log, purpose, event, extra, number=None):
    with Path(log).open('r+', encoding='utf-8') as stream:
        fcntl.flock(stream, fcntl.LOCK_EX)
        existing = stream.read()
        if number is None:
            table = re.findall(r'^\|\s*(\d+)\s*\|[^\n]*\|[^\n]*\x60(?:scoring|minimum_usability_gate)\x60', existing, re.M)
            heads = re.findall(r'^#{1,6}\s*第\s*(\d+)\s*条', existing, re.M)
            number = max(map(int, table + heads), default=0) + 1
            stream.write(f'\n## 第 {number} 条（CL1001，{purpose}）\n')
        row = dict(number=number, timestamp=datetime.now().astimezone().isoformat(), event=event, purpose=purpose,
                   split='dev')
        row.update(extra)
        stream.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + '\n')
        stream.flush()
        os.fsync(stream.fileno())
    return number


class Reader:
    def __init__(self, handle, group_map):
        import h5py
        self.h5py, self.f, self.group = h5py, handle, group_map
        self.read_ids = set()

    def get(self, wid):
        h5py = self.h5py
        require(wid not in self.read_ids, 'label window requested more than once')
        key = self.group[wid]
        require(isinstance(key, str) and key and '/' not in key and not key.startswith('.'), 'invalid group identity')
        require(isinstance(self.f.get(key, getlink=True), h5py.HardLink), 'external group')
        group = self.f[key]
        out = []
        for field in ('center_gt_trajs', 'center_gt_trajs_mask'):
            require(isinstance(group.get(field, getlink=True), h5py.HardLink), 'nonlocal label link')
            dataset = group[field]
            require(isinstance(dataset, h5py.Dataset) and not dataset.is_virtual and not dataset.external,
                    'external label storage')
            out.append(dataset[()])
        self.read_ids.add(wid)
        import numpy as np
        return np.asarray(out[0]), np.asarray(out[1])


@contextmanager
def dev_access(purpose, log, groups, destination, extra):
    """Yields a Reader on the development H5 after check_split passed and the reservation row is written."""
    require(fsha(COMMON_DIR / 'cl131' / 'common.py') == COMMON_SHA, 'registered access code digest differs')
    if str(COMMON_DIR) not in sys.path:
        sys.path.insert(0, str(COMMON_DIR))
    from cl131.common import check_split
    require(fsha(PLAN) == PLAN_SHA, 'registration file digest differs')
    unlock = dict(purpose=purpose, phrase='DEV-UNBLIND:%s:%s' % (purpose, PLAN_SHA), registration_sha256=PLAN_SHA,
                  registration_path=str(PLAN))
    gate = check_split('dev', purpose, unlock)
    print('CHECK_SPLIT_RETURN', json.dumps(gate, sort_keys=True), flush=True)
    destination = Path(destination)
    with open(destination / 'UNLOCK.json', 'x', encoding='utf-8') as fh:
        json.dump(unlock, fh, indent=1, sort_keys=True)
    with open(destination / 'CHECK_SPLIT.json', 'x', encoding='utf-8') as fh:
        json.dump(gate, fh, indent=1, sort_keys=True)
    number = log_row(log, purpose, 'reserved_before_open', extra)
    print('LOG_RESERVED', number, flush=True)
    opened = False
    end = 'open_failed'
    reader = None
    try:
        import h5py
        fd = os.open(REAL_H5, os.O_RDONLY | os.O_NOFOLLOW)
        with os.fdopen(fd, 'rb') as raw, h5py.File(raw, 'r') as handle:
            opened = True
            h = hashlib.sha256()
            offset = 0
            while True:
                block = os.pread(fd, 4 << 20, offset)
                if not block:
                    break
                h.update(block)
                offset += len(block)
            digest = h.hexdigest()
            with open(destination / 'ACCESS.json', 'x', encoding='utf-8') as fh:
                json.dump(dict(number=number, opened=True, purpose=purpose, h5_sha256=digest,
                               expected_sha256=REAL_SHA, usable=digest == REAL_SHA), fh, indent=1, sort_keys=True)
            end = 'digest_mismatch_unusable' if digest != REAL_SHA else 'interrupted_after_open'
            require(digest == REAL_SHA, 'whole H5 digest differs; access unusable')
            reader = Reader(handle, groups)
            yield reader
            end = 'closed'
    finally:
        if reader is not None:
            with open(destination / 'READ_COUNTS.json', 'x', encoding='utf-8') as fh:
                json.dump(dict(count=len(reader.read_ids)), fh)
        log_row(log, purpose, end if opened else 'open_failed', extra, number)
        print('LOG_CLOSED', number, end if opened else 'open_failed', flush=True)
