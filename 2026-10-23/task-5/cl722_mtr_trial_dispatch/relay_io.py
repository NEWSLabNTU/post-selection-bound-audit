"""Bounded, binary-only transfer endpoints for the two CL722 training files."""
import hashlib
import json
import os
import re
import stat
import sys
import time
from pathlib import Path


SOURCE = Path('/mnt/disk1/thsxw/cl680_mtr_pilot/a/out')
TARGET = Path('/tmp3/thsxw_cl722_mtr_trial_20261128')
NAMES = ('0.h5', 'file_list.pkl')
BLOCK = 256 * 1024
CHUNK = 256 * 1024 * 1024
RATE = 16 * 1024 * 1024


def target_paths(root, name, token):
    if name not in NAMES or not re.fullmatch('[0-9a-f]{32}', token):
        raise ValueError('unbound destination name or ledger identifier')
    if root.resolve(strict=True) != root or not root.is_dir():
        raise ValueError('task root is not an existing canonical directory')
    destination = root / name
    anchor = root / f'.relay-{token}-{name}'
    for path in (destination, anchor):
        if path.resolve().parent != root or path.is_symlink():
            raise ValueError(f'path escapes task directory or is a symlink: {path}')
        if path.exists() and not stat.S_ISREG(path.lstat().st_mode):
            raise ValueError(f'path is not a regular file: {path}')
    if destination.exists() and (not anchor.exists() or not destination.samefile(anchor)):
        raise FileExistsError(f'unowned existing destination: {destination}')
    return destination, anchor


def emit(kind, **values):
    print('CL722_' + kind, json.dumps(values, sort_keys=True), file=sys.stderr, flush=True)


def serve(name, offset, size):
    hasher = hashlib.sha256()
    with (SOURCE / name).open('rb') as stream:
        stream.seek(offset)
        remaining = size
        while remaining:
            payload = stream.read(min(BLOCK, remaining))
            if not payload:
                raise IOError(f'training product ended {remaining} bytes early')
            sys.stdout.buffer.write(payload)
            hasher.update(payload)
            remaining -= len(payload)
        sys.stdout.buffer.flush()
    emit('SOURCE', offset=offset, bytes=size, sha256=hasher.hexdigest())


def digest_region(stream, offset, size):
    stream.seek(offset)
    hasher = hashlib.sha256()
    remaining = size
    while remaining:
        payload = stream.read(min(BLOCK, remaining))
        if not payload:
            raise IOError(f'file ended {remaining} bytes early during readback')
        hasher.update(payload)
        remaining -= len(payload)
    return hasher.hexdigest()


def receive(name, token, offset, size, rate):
    import fcntl

    if rate != RATE:
        raise ValueError(f'receiver rate must equal the bound value {RATE}')
    destination, anchor = target_paths(TARGET, name, token)
    if not anchor.exists():
        fd = os.open(anchor, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
        os.close(fd)
    if not destination.exists():
        os.link(anchor, destination, follow_symlinks=False)
    target_paths(TARGET, name, token)
    fd = os.open(destination, os.O_RDWR | os.O_NOFOLLOW)
    started = time.monotonic()
    with os.fdopen(fd, 'r+b', buffering=0) as stream:
        fcntl.flock(stream.fileno(), fcntl.LOCK_EX)
        if not os.path.samestat(os.fstat(stream.fileno()), anchor.stat()):
            raise IOError('destination identity changed before write')
        stream.seek(offset)
        remaining = size
        while remaining:
            payload = sys.stdin.buffer.read(min(BLOCK, remaining))
            if not payload:
                raise IOError(f'relay input ended {remaining} bytes early')
            remaining -= len(payload)
            time.sleep(len(payload) / rate)
            if stream.write(payload) != len(payload):
                raise IOError('short destination write')
        stream.flush()
        os.fsync(stream.fileno())
        digest = digest_region(stream, offset, size)
    emit('DESTINATION', offset=offset, bytes=size, sha256=digest, rate_bytes_s=rate,
         seconds=time.monotonic() - started)


def readback(name, token, size):
    import fcntl

    destination, anchor = target_paths(TARGET, name, token)
    if not destination.is_file() or not anchor.is_file():
        raise FileNotFoundError(f'expected transfer-owned destination: {destination}')
    with destination.open('rb') as stream:
        fcntl.flock(stream.fileno(), fcntl.LOCK_SH)
        observed = os.fstat(stream.fileno()).st_size
        if observed != size:
            raise IOError(f'destination bytes expected={size} observed={observed}')
        digest = digest_region(stream, 0, size)
    emit('FULL', bytes=size, sha256=digest)


def main():
    mode, name, token, raw_offset, raw_size, raw_rate = sys.argv[1:]
    offset, size, rate = int(raw_offset), int(raw_size), int(raw_rate)
    if name not in NAMES or offset < 0 or size < 0:
        raise ValueError('unbound transfer range')
    if mode in ('source', 'receive') and not (0 < size <= CHUNK and offset % CHUNK == 0):
        raise ValueError('chunk interval is not aligned or is too large')
    if mode == 'source':
        serve(name, offset, size)
    elif mode == 'receive':
        receive(name, token, offset, size, rate)
    elif mode == 'inspect':
        destination, anchor = target_paths(TARGET, name, token)
        emit('INSPECT', exists=destination.exists(), anchored=anchor.exists(),
             free_bytes=os.statvfs(TARGET).f_bavail * os.statvfs(TARGET).f_frsize)
    elif mode == 'full':
        readback(name, token, size)
    else:
        raise ValueError(f'unknown transfer endpoint: {mode}')


if __name__ == '__main__':
    main()
