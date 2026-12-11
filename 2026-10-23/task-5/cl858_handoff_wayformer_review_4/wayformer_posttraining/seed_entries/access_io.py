"""Bind the input before reserving an access and keep the post-open hash on its descriptor."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import socket
from contextlib import contextmanager
from datetime import datetime

import h5py
from cl131.common import check_split
from cl131.scoring import H5Truth
from wfledger.storage import file_sha, json_new, json_verified

from f3_inputs import require

ROOT = Path('/home/thsxw/cl812_s07_s08_rehearsal_01')
PLAN_SHA = '405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e'
REAL_H5 = Path('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5')
REAL_SHA = 'b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560'


def pinned(ref):
    return json_verified(ref['path'], ref['sha256'])


def inside(path, root):
    path = Path(path)
    require(path.is_absolute() and root in path.parents and '..' not in path.parts and
            root.resolve() == root and path.resolve() == path,
            'path outside the dedicated root or contains a link')
    return path


def unlocks(request, purpose):
    require(socket.gethostname().split('.')[0] == 'newslab-server-241', 'H5 access requires host 241')
    synthetic = request['split'] == 'synthetic'
    require(synthetic or request['split'] == 'dev', 'unregistered split')
    root = inside(request['run_root'], ROOT) if synthetic else Path(request['run_root'])
    for name in dict.fromkeys(('minimum_usability_gate', purpose)):
        ref = request['unlocks'][name]
        if synthetic:
            inside(ref['path'], root)
        unlock = pinned(ref)
        require(unlock.get('seed') == request['seed'], 'wrong unlock seed')
        if synthetic:
            inside(unlock['registration_path'], root)
            require(unlock['registration_sha256'] != PLAN_SHA, 'real registration in rehearsal')
        else:
            require(unlock['registration_sha256'] == PLAN_SHA, 'wrong Wayformer registration')
            require(unlock.get('draft') is not True, 'unsigned unlock draft')
        check_split('dev', name, unlock)
    path = Path(request['h5_path'])
    if synthetic:
        require(inside(path, root) == root/'synthetic.h5', 'rehearsal H5 path differs')
        require(stat.S_ISREG(path.lstat().st_mode) and path.stat().st_nlink == 1, 'synthetic H5 must be a private file')
        require(request['h5_sha256'] != REAL_SHA, 'real H5 digest in rehearsal')
        require(inside(request['log'], root) == root/'ACCESS_LOG.md', 'rehearsal log path differs')
    else:
        require(path == REAL_H5 and request['h5_sha256'] == REAL_SHA, 'real H5 binding differs')
        require(not request.get('fault') and not request.get('rehearsal_list'), 'rehearsal controls on dev')
    return root, unlock


def log_row(request, purpose, event, number=None):
    with Path(request['log']).open('r+', encoding='utf-8') as stream:
        fcntl.flock(stream, fcntl.LOCK_EX)
        existing = stream.read()
        if number is None:
            # The original table has eight fields. Subsequent numbered entries use headings.
            table = re.findall(r'^\|\s*(\d+)\s*\|[^\n]*\|[^\n]*\x60(?:scoring|minimum_usability_gate)\x60', existing, re.M)
            heads = re.findall(r'^#{1,6}\s*第\s*(\d+)\s*条', existing, re.M)
            number = max(map(int, table + heads), default=0) + 1
            stream.write(f'\n## 第 {number} 条（CL812，{purpose}）\n')
        row = dict(number=number, timestamp=datetime.now().astimezone().isoformat(), event=event, purpose=purpose,
                   split=request['split'], formal_sha256=request['formal']['sha256'])
        if purpose == 'scoring':
            row['certificate_sha256'] = request['certificate']['sha256']
        stream.write(json.dumps(row, sort_keys=True) + '\n')
        stream.flush()
        os.fsync(stream.fileno())
    return number


class Reader(H5Truth):
    def __init__(self, handle, group_map, gate):
        self.f, self.group, self.gate = handle, group_map, gate
        self.read_ids = set()

    def get(self, wid):
        if wid in self.read_ids:
            raise ValueError('label window requested more than once')
        key = self.group[wid]
        require(isinstance(key, str) and key and '/' not in key and not key.startswith('.'), 'invalid group identity')
        require(isinstance(self.f.get(key, getlink=True), h5py.HardLink), 'external group')
        group = self.f[key]
        for field in ('center_gt_trajs', 'center_gt_trajs_mask'):
            require(isinstance(group.get(field, getlink=True), h5py.HardLink), 'nonlocal label link')
            dataset = group[field]
            require(isinstance(dataset, h5py.Dataset) and not dataset.is_virtual and not dataset.external,
                    'external label storage')
        self.read_ids.add(wid)
        return super().get(wid)


@contextmanager
def open_access(request, purpose, unlock, groups, destination):
    gate = check_split(request['split'], purpose, unlock)
    number = log_row(request, purpose, 'reserved_before_open')
    opened = False
    end = 'open_failed'
    try:
        fd = os.open(request['h5_path'], os.O_RDONLY | os.O_NOFOLLOW)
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
            valid = digest == request['h5_sha256']
            json_new(destination/'ACCESS.json', dict(number=number, opened=True, purpose=purpose,
                     h5_sha256=digest, expected_sha256=request['h5_sha256'], usable=valid,
                     formal_sha256=request['formal']['sha256'],
                     certificate_sha256=request.get('certificate', {}).get('sha256')))
            end = 'digest_mismatch_unusable' if not valid else 'interrupted_after_open'
            if not valid:
                raise ValueError('whole H5 digest differs; access unusable')
            reader = Reader(handle, groups, gate)
            try:
                yield reader
            finally:
                json_new(destination/'READ_COUNTS.json', dict(count=len(reader.read_ids), windows=sorted(reader.read_ids)))
            end = 'closed'
    finally:
        log_row(request, purpose, end if opened else 'open_failed', number)
