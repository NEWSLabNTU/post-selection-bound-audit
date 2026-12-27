"""Lab Drive byte pipe for one encrypted transfer. Ciphertext only.

channel30.Pipe needs read(n), write, flush, close. One Pipe.put = one write + one
flush = one frame = one data file, followed by an empty marker file:

    CL1331_WF_<label>_<pair>/from142/0000/000000.00.bin   ciphertext frame
    CL1331_WF_<label>_<pair>/from142/0000/000000.00.ok    empty marker
    CL1331_WF_<label>_<pair>/from142/0000/000007.end      this side has closed

File pattern follows cl1323_dense/b3/AB/vault.py (numbered file, then empty marker,
strict lstat checks on read). Two differences: no fsync (1.24 s a round against 0.12 s
measured 2026-12-22) and a poll interval of 10 ms instead of 0.8 s. Integrity rests on
the frame length, the AES-GCM tag and the hash chain of channel30, not on the disk.

An OSError on the mount is retried for GRACE seconds. A retry writes the same
ciphertext bytes, so no nonce ever covers two plaintexts. The try number moves on only when
the data file of that number exists, so an outage of any length costs at most one number.
The reader accepts every number the writer can use.
Nothing is deleted or overwritten here.
"""
import os
import stat
import struct
import time
from pathlib import Path

MOUNT = Path('/home/thsxw/labdrive_home')
CAP = (4 << 20) + 29
HEAD = struct.Struct('>IBQ')
PER = 1000
GRACE = 900
TRIES = 100


class DriveHold(RuntimeError):
    pass


def need(ok, why):
    if not ok:
        raise DriveHold(why)


def base_for(label, pair):
    need(label.replace('-', '').isalnum() and len(pair) == 64, 'drive name')
    return MOUNT / ('CL1331_WF_%s_%s' % (label, pair))


class _Side:
    def __init__(self, base, host, until_ns, cancel):
        need(base.parent == MOUNT and base.name.startswith('CL1331_WF_') and host in ('241', '142'), 'drive path')
        self.base, self.host, self.until, self.cancel = base, host, until_ns, Path(cancel)
        self.dir = base / ('from' + host)
        self.seq = 0
        self.stats = dict(frames=0, bytes=0, retries=0, wait_s=0.0, io_s=0.0)

    def alive(self):
        need(time.time_ns() < self.until, 'drive deadline')
        need(not os.path.lexists(self.cancel), 'cancelled on this host')

    def stem(self, seq=None):
        seq = self.seq if seq is None else seq
        return self.dir / ('%04d' % (seq // PER)) / ('%06d' % seq)

    def patient(self, job, what):
        """Run job() until it returns. Mount errors are retried, other errors are not."""
        first, turns = None, 0
        while True:
            self.alive()
            try:
                return job()
            except OSError as e:
                now = time.monotonic()
                first = first or now
                self.stats['retries'] += 1
                turns += 1
                print('drive retry %s errno=%s seq=%d' % (what, e.errno, self.seq), flush=True)
                need(now - first < GRACE, 'drive down too long: ' + what)
                time.sleep(min(10.0, 0.5 * 2 ** min(turns, 5)))


class DriveTx(_Side):
    """Written only by this host. A second use of the same pair stops at mkdir."""

    def __init__(self, base, host, until_ns, cancel):
        super().__init__(base, host, until_ns, cancel)
        self.buf = bytearray()
        self.open = True
        self.patient(lambda: os.makedirs(base, mode=0o700, exist_ok=True), 'base')
        try:
            os.mkdir(self.dir, 0o700)
        except FileExistsError:
            raise DriveHold('this pair was already used on this host') from None

    def write(self, data):
        need(self.open and len(self.buf) + len(data) <= CAP, 'frame size')
        self.buf.extend(data)
        return len(data)

    def flush(self):
        need(self.open, 'closed')
        if self.buf:
            self.publish(bytes(self.buf))
            self.buf.clear()

    def publish(self, frame):
        t = time.monotonic()
        n = HEAD.unpack_from(frame)[0]
        need(len(frame) == n + 29, 'one frame per flush')
        turn = [0]

        def job():
            k = turn[0]
            need(k < TRIES, 'drive tries')
            stem = self.stem()
            if self.seq % PER == 0 or k:
                os.makedirs(stem.parent, mode=0o700, exist_ok=True)
            try:
                f = open('%s.%02d.bin' % (stem, k), 'xb', buffering=0)
            except FileExistsError:
                turn[0] += 1  # an earlier create reached the disk although it reported an error
                raise
            turn[0] += 1
            with f:
                need(f.write(frame) == len(frame), 'short write')
            with open('%s.%02d.ok' % (stem, k), 'xb'):
                pass

        self.patient(job, 'put')
        self.seq += 1
        self.stats['frames'] += 1
        self.stats['bytes'] += len(frame)
        self.stats['io_s'] += time.monotonic() - t

    def close(self):
        if not self.open:
            return
        self.open = False
        self.buf.clear()
        stem = self.stem()
        for _ in range(5):
            try:
                os.makedirs(stem.parent, mode=0o700, exist_ok=True)
                with open(str(stem) + '.end', 'xb'):
                    return
            except FileExistsError:
                return
            except OSError:
                time.sleep(2)


class DriveRx(_Side):
    """Reads only what the other host wrote."""

    def __init__(self, base, peer, until_ns, cancel):
        super().__init__(base, peer, until_ns, cancel)
        self.buf = b''
        self.pos = 0
        self.ended = False

    def read(self, n):
        need(n > 0, 'read size')
        if self.pos == len(self.buf):
            if self.ended:
                return b''
            self.buf, self.pos = self.fetch(), 0
        out = self.buf[self.pos:self.pos + n]
        self.pos += len(out)
        return out

    def seen(self, path):
        try:
            st = os.lstat(path)
        except FileNotFoundError:
            return False
        need(stat.S_ISREG(st.st_mode) and st.st_uid == os.getuid() and st.st_size == 0, 'marker form')
        return True

    def marker(self):
        """Name of the first complete try of the next frame, or None when the peer has closed."""
        stem = self.stem()
        t0 = time.monotonic()
        late = full = t0
        while True:
            if self.patient(lambda: self.seen('%s.00.ok' % stem), 'wait'):
                break
            now = time.monotonic()
            if now - late > 2:
                late = now
                top = 12
                if now - full > 30:
                    full, top = now, TRIES
                extra = [k for k in range(1, top) if self.patient(lambda: self.seen('%s.%02d.ok' % (stem, k)), 'wait')]
                if extra:
                    self.stats['wait_s'] += now - t0
                    return '%s.%02d.bin' % (stem, extra[0])
                if self.patient(lambda: self.seen(str(stem) + '.end'), 'wait'):
                    return None
            waited = now - t0
            time.sleep(0.01 if waited < 5 else 0.05 if waited < 60 else 0.5)
        self.stats['wait_s'] += time.monotonic() - t0
        return '%s.00.bin' % stem

    def fetch(self):
        name = self.marker()
        if name is None:
            self.ended = True
            return b''
        t = time.monotonic()

        def job():
            fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW)
            with os.fdopen(fd, 'rb') as f:
                st = os.fstat(f.fileno())
                need(stat.S_ISREG(st.st_mode) and st.st_uid == os.getuid() and st.st_nlink == 1, 'data form')
                data = f.read(CAP + 1)
            if len(data) < HEAD.size or len(data) < HEAD.unpack_from(data)[0] + 29:
                raise OSError(5, 'file still short')
            need(len(data) == HEAD.unpack_from(data)[0] + 29 <= CAP, 'frame length')
            return data

        data = self.patient(job, 'get')
        self.seq += 1
        self.stats['frames'] += 1
        self.stats['bytes'] += len(data)
        self.stats['io_s'] += time.monotonic() - t
        return data

    def close(self):
        self.ended = True
        self.buf, self.pos = b'', 0
