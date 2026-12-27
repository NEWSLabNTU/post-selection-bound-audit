"""PC, temporary folder. The mount goes away for DOWN seconds in the middle of a lock-step transfer.
usage: python outage_pc.py DRIVE_PY DOWN_SECONDS LIMIT_SECONDS
Every file call of the module fails with ENOTCONN during the outage, on both ends.
Expected with the corrected drive.py: both ends finish, content equal.
Expected with the version before the correction: neither end finishes before LIMIT, both only wait."""
import hashlib
import importlib.util
import json
import os
import struct
import sys
import tempfile
import threading
import time
from pathlib import Path

src, down, limit = Path(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
spec = importlib.util.spec_from_file_location('drive_under_test', src)
drive = importlib.util.module_from_spec(spec)
spec.loader.exec_module(drive)
outage = [None, None]
lost = [0]


def gone():
    if outage[0] is not None and outage[0] <= time.monotonic() < outage[1]:
        lost[0] += 1
        raise OSError(107, 'Transport endpoint is not connected')


class Mount:
    """os for the module under test. Two names that Windows lacks are filled in."""
    O_NOFOLLOW = getattr(os, 'O_NOFOLLOW', getattr(os, 'O_BINARY', 0))

    def __getattr__(self, name):
        if name == 'getuid':
            return getattr(os, 'getuid', lambda: 0)
        f = getattr(os, name)
        if name in ('lstat', 'open', 'makedirs', 'mkdir'):
            def call(*a, **k):
                gone()
                return f(*a, **k)
            return call
        return f


def fopen(*a, **k):
    gone()
    return open(*a, **k)


drive.os, drive.open = Mount(), fopen
tmp = Path(tempfile.mkdtemp(prefix='wf_outage_'))
drive.MOUNT = tmp
base = drive.base_for('outage', '0' * 64)
until = time.time_ns() + int(limit * 1e9)
FRAMES, CUT = 40, 12
frames = [struct.pack('>IBQ', 5000 + i, 4, i) + os.urandom(5000 + i + 16) for i in range(FRAMES)]
res, got = {}, []


def side(name, job):
    try:
        res[name] = job()
    except BaseException as e:
        res[name] = '%s: %s' % (type(e).__name__, e)


def take(rx, n):
    out = b''
    while len(out) < n:
        b = rx.read(n - len(out))
        if not b:
            raise RuntimeError('end')
        out += b
    return out


def sender():
    tx, rx = drive.DriveTx(base, '142', until, tmp / 'cancel'), drive.DriveRx(base, '241', until, tmp / 'cancel')
    ends['sender'] = (tx, rx)
    for i, f in enumerate(frames):
        if i == CUT:
            outage[0] = time.monotonic()
            outage[1] = outage[0] + down
        tx.write(f)
        tx.flush()
        take(rx, 61)
    return 'finished'


def receiver():
    tx, rx = drive.DriveTx(base, '241', until, tmp / 'cancel'), drive.DriveRx(base, '142', until, tmp / 'cancel')
    ends['receiver'] = (tx, rx)
    for i in range(FRAMES):
        got.append(take(rx, len(frames[i])))
        tx.write(struct.pack('>IBQ', 32, 5, i) + b'r' * 48)
        tx.flush()
    return 'finished'


ends = {}
t0 = time.monotonic()
sys.stdout = open(os.devnull, 'w')
threads = [threading.Thread(target=side, args=x) for x in (('sender', sender), ('receiver', receiver))]
[t.start() for t in threads]
[t.join() for t in threads]
sys.stdout = sys.__stdout__
equal = hashlib.sha256(b''.join(got)).hexdigest() == hashlib.sha256(b''.join(frames)).hexdigest()
names = sorted(p.name for p in (base / 'from142/0000').iterdir() if p.name.startswith('%06d.' % CUT))
print('JSON ' + json.dumps(dict(drive_sha256=hashlib.sha256(src.read_bytes()).hexdigest(), down_s=down, limit_s=limit, ends=res,
                                frames_received=len(got), frames=FRAMES, content_equal=equal, refused_calls=lost[0],
                                files_of_the_cut_frame=names, seconds=round(time.monotonic() - t0, 1))))
