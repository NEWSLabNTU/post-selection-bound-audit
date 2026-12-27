"""NDPNet S5 E9, research 11 PC candidate 2026-12-22. Administrative recorder of one lane.
Every handle this lane will ever write is created exclusively in prepare(), before the process opens any input
(on 241 before Landlock isolation): its log, its state line, one use record per own bucket, and for every own
non-zero bucket an empty packet file and its completion line.  A second run of the same bucket, by any lane or a
restart, therefore stops at prepare() before any input is read.  Afterwards the lane only writes into these handles,
reads the state lines of the other lanes, and (bucket-0 lane) reads the packets of all buckets.
Records hold administrative values only: stage names, group keys, times, CPU time, peak memory, digests."""
import json, os, time
from pathlib import Path


def need(ok, what='S5 recorder'):
    if not ok:
        raise ValueError(what)


def exclusive(p):
    fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_BINARY', 0), 0o600)
    f = os.fdopen(fd, 'wb')
    if os.name == 'posix':
        d = os.open(p.parent, os.O_DIRECTORY)
        try:
            os.fsync(d)
        finally:
            os.close(d)
    return f


def line(f, obj):
    raw = (json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()
    f.write(raw)
    f.flush()
    os.fsync(f.fileno())


class Recorder:
    POLL_S = 30

    def __init__(self, root, lane, lanes, context):
        self.root, self.lane, self.lanes, self.context = Path(root), lane, lanes, context
        self.admin, self.packets = self.root / 'admin', self.root / 'restricted' / 'packets'
        self.own = tuple(lanes[lane])
        self.stopped_peer = None
        self.state_written = False
        self.claimed = []

    def prepare(self):
        if hasattr(self, 'log_f'):
            return True                      # already prepared by this object (entry5 prepares before isolation)
        need(self.admin.is_dir() and self.packets.is_dir(), 'run folders')
        self.log_f = exclusive(self.admin / (self.lane + '.log.jsonl'))
        self.state_f = exclusive(self.admin / (self.lane + '.state'))
        self.used = {j: exclusive(self.admin / ('b%02d.used' % j)) for j in self.own}
        self.out = {j: (exclusive(self.packets / ('b%02d.pkl' % j)), exclusive(self.packets / ('b%02d.done' % j)))
                    for j in self.own if j}
        return True

    def log(self, kind, **kv):
        line(self.log_f, dict(kv, t=kind, lane=self.lane, at_ns=time.time_ns()))

    def claim(self, j):
        need(j in self.used and j not in self.claimed, 'bucket claim')
        self.claimed.append(j)
        line(self.used[j], dict(bucket=j, lane=self.lane, pid=os.getpid(), context=self.context, at_ns=time.time_ns()))
        self.log('claim', bucket=j)

    def put_packet(self, j, raw):
        import hashlib
        need(j in self.out and j in self.claimed, 'packet owner')
        f, done = self.out.pop(j)
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
        f.close()
        h = hashlib.sha256(raw).hexdigest()
        line(done, dict(bucket=j, sha256=h, bytes=len(raw), lane=self.lane, context=self.context))
        done.close()
        self.log('packet', bucket=j, sha256=h, bytes=len(raw))

    def stop(self, lane, kind, reason):
        if not self.state_written:
            self.state_written = True
            line(self.state_f, dict(lane=lane, state=kind, reason=reason, at_ns=time.time_ns()))

    def fault(self, record):
        self.log('fault', **record)

    def peer_stopped(self, lane):
        if self.stopped_peer:
            return True
        for other in self.lanes:
            if other == lane:
                continue
            try:
                raw = (self.admin / (other + '.state')).read_bytes()
            except FileNotFoundError:
                continue
            if raw.strip():
                self.stopped_peer = other
                return True
        return False

    def wait_packets(self, lane_obj, js):
        js = tuple(js)
        have = {}
        while True:
            for j in js:
                if j in have:
                    continue
                try:
                    raw = (self.packets / ('b%02d.done' % j)).read_bytes()
                except FileNotFoundError:
                    continue
                if not raw.endswith(b'\n'):
                    continue
                d = json.loads(raw)
                need(d['bucket'] == j and d['context'] == self.context, 'completion line')
                have[j] = d['sha256']
            if len(have) == len(js):
                break
            lane_obj.guard()
            time.sleep(self.POLL_S)
        self.log('peers', buckets=len(have))
        return [(j, (self.packets / ('b%02d.pkl' % j)).read_bytes(), have[j]) for j in js]
