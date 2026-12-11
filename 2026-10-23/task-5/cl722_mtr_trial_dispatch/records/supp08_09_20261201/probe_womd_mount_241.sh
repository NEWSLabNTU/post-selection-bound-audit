nvidia-smi -L
set -euo pipefail
date -Ins
export CUDA_VISIBLE_DEVICES=''
timeout 75s nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B - <<'PY'
import hashlib
import json
import os
import socket
import subprocess
from pathlib import Path


UID = 1000090
MOUNT = '/home/thsxw/labdrive_home'
SOURCE = 'thsxw@140.112.28.100:/home'
TARGET = 'mtr_womd_lzf_v1'
PROBE = '.cl722_supp09_mount_probe_20261201'
DIR = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW


def mount():
    with open('/proc/self/mountinfo', encoding='utf-8') as stream:
        rows = [row.split() for row in stream if row.split()[4] == MOUNT]
    row, = rows
    fs, source = row[row.index('-') + 1:row.index('-') + 3]
    if (fs, source) != ('fuse.sshfs', SOURCE):
        raise OSError('The owner mount source or filesystem differs')
    return row[0], row[2]


def check(fd, identity):
    disk = os.fstat(fd).st_dev
    if mount() != identity or f'{os.major(disk)}:{os.minor(disk)}' != identity[1]:
        raise OSError('The owner mount identity changed')


if socket.gethostname() != 'newslab-server-241' or os.getuid() != UID:
    raise SystemExit('Wrong host or task account')
active = subprocess.check_output(['nvidia-smi', '--query-compute-apps=pid,gpu_uuid', '--format=csv,noheader,nounits'], text=True)
for row in active.splitlines():
    pid, _, card = row.partition(',')
    if not pid.strip().isdigit():
        continue
    process = Path('/proc') / pid.strip()
    try:
        if process.stat().st_uid != UID:
            continue
        args = (process / 'cmdline').read_bytes().decode(errors='replace').strip('\0').split('\0')
        home_paths = [a for a in args[1:] if a.startswith(('/home/thsxw/', '/mnt/evo/thsxw/'))]
        print('SUPP09_OWN_GPU_PROCESS', json.dumps({'pid': int(pid), 'gpu': card.strip(), 'cwd': str((process/'cwd').resolve()),
              'entry': args[1:3], 'task_path_arguments': home_paths}, sort_keys=True), flush=True)
    except FileNotFoundError:
        continue
ident = mount()
parent = os.open(MOUNT, DIR)
try:
    check(parent, ident)
    for known in ('cl820_sample1024', 'Drive'):
        child = os.open(known, DIR, dir_fd=parent)
        os.close(child)
    free = os.fstatvfs(parent)
    available = free.f_bavail * free.f_frsize
    print('SUPP09_MOUNT_FREE', available, 'required', 207770522588, flush=True)
    if available < 207770522588:
        raise OSError('Owner mount has insufficient available bytes')
    check(parent, ident)
    os.mkdir(TARGET, mode=0o700, dir_fd=parent)
    dest = os.open(TARGET, DIR, dir_fd=parent)
    try:
        check(dest, ident)
        data = b'CL722 Supplement 09 mount write-read verification\n' * 32
        expected = hashlib.sha256(data).hexdigest()
        with os.fdopen(os.open(PROBE, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                               0o600, dir_fd=dest), 'wb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        check(dest, ident)
        with os.fdopen(os.open(PROBE, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=dest), 'rb') as stream:
            actual = hashlib.sha256(stream.read()).hexdigest()
        if expected != actual:
            raise OSError('Mount test digest differs')
        check(dest, ident)
        os.unlink(PROBE, dir_fd=dest)
        print('SUPP09_MOUNT_PROBE_OK', json.dumps({'bytes': len(data), 'expected_sha256': expected,
              'observed_sha256': actual, 'source': SOURCE, 'mount_id': ident[0], 'device': ident[1],
              'deleted_authorized_probe': PROBE, 'destination': MOUNT + '/' + TARGET}, sort_keys=True), flush=True)
    finally:
        os.close(dest)
finally:
    os.close(parent)
PY
date -Ins
