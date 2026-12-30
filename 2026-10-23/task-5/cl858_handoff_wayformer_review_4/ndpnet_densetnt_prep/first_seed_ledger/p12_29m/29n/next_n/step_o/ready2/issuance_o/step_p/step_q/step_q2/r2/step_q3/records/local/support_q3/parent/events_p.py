"""NDPNet observer side only. No launcher, ambient subscription or issuer.
One serialized stream from the authorized per-attempt boundary. No file contents.
The owner must authenticate both the event channel and the accounting barriers.
"""
from dataclasses import dataclass
import time
import os
import stat

COUNTERS = ('unlisted', 'label_calls', 'reservations', 'usage_delta')
ROLES = ('native', 'cache', 'features') + tuple(
    kind + '/' + seed for seed in ('20261006', '20261007', '20261008')
    for kind in ('manifest', 'stream'))


def need(ok, why):
    if not ok:
        raise ValueError(why)


def number(x, lo=0):
    return type(x) is int and x >= lo


def identity(x):
    return type(x) is tuple and len(x) == 4 and all(type(i) is int for i in x)


@dataclass(frozen=True)
class Event:
    serial: int                # one-based within this attempt, assigned before transport
    kind: str                  # birth / open / close / exit
    process: tuple             # (pid, non-reusable incarnation)
    parent: tuple = ()         # birth only
    role: str = ''
    handle: int = -1           # open-instance handle within process
    file_id: tuple = ()        # actual (dev, ino, size, mtime_ns) from handle
    readonly: bool = False
    error: int = 0             # failing call or process exit status


def process_key(k):
    return (type(k) is tuple and len(k) == 2 and number(k[0], 1)
            and number(k[1], 1))


class Ledger:
    """Folds independent operations. No authority or completeness inferred here."""
    def __init__(self, root, files):
        need(process_key(root) and set(files) == set(ROLES), 'scope')
        self.ids = {k: tuple(v['id']) for k, v in files.items()}
        need(all(identity(v) for v in self.ids.values()) and
             len({v[:2] for v in self.ids.values()}) == len(ROLES), 'inventory')
        self.root = root
        self.born, self.live = set(), set()
        self.handles, self.members, self.closed = {}, {}, {}
        self.serial, self.failed, self.exited = 0, False, False

    def apply(self, e):
        need(not self.failed and not self.exited, 'stopped')
        self.failed = True
        need(type(e) is Event and number(e.serial, 1) and
             e.serial == self.serial + 1, 'gap')
        k = e.process
        need(process_key(k) and type(e.error) is int, 'process')
        need(e.error == 0, 'failed-' + e.kind)
        if e.kind == 'birth':
            need(k not in self.born and all(k[0] != v[0] for v in self.live), 'reuse')
            if not self.born:
                need(k == self.root and e.parent == (), 'root')
            else:
                need(process_key(e.parent) and e.parent in self.live, 'foreign-child')
            self.born.add(k)
            self.live.add(k)
        else:
            need(k in self.live and e.parent == (), 'foreign-process')
            if e.kind == 'exit':
                need(not any(h[0] == k for h in self.handles), 'dangling')
                if k == self.root:
                    need(self.live == {k}, 'child-tail')
                    self.complete()
                    self.exited = True
                self.live.remove(k)
            else:
                need(e.kind in ('open', 'close') and k == self.root, 'not-worker')
                need(e.role in self.ids and number(e.handle), 'unlisted')
                h = (k, e.handle)
                if e.kind == 'open':
                    need(e.readonly is True and identity(e.file_id)
                         and e.file_id == self.ids[e.role], 'identity')
                    need(h not in self.handles and e.role not in self.members, 'repeat')
                    self.handles[h] = e.role
                    self.members[e.role] = 1
                else:
                    need(self.handles.get(h) == e.role, 'unmatched')
                    del self.handles[h]
                    self.closed[e.role] = 1
        self.serial = e.serial
        self.failed = False

    def complete(self):
        need(self.members == self.closed and set(self.closed) == set(ROLES)
             and not self.handles, 'incomplete')

    def barrier(self, through, lost, alive):
        need(not self.failed and number(through, 1) and through == self.serial
             and type(lost) is int and lost == 0, 'loss')
        need(type(alive) is tuple and all(process_key(k) for k in alive)
             and len(alive) == len(self.live) and set(alive) == self.live, 'tree')


def checked_counter(key, source):
    v = source.get(key)
    need(type(v) is int and v == 0, key)
    return v


def counters(source):
    # All four are explicit external facts. Never fill a missing channel.
    result = {}
    for key in COUNTERS:
        result[key] = checked_counter(key, source)
    return result


class Source:
    """Adapter owned by the independent event origin, never by the worker.
    verify(raw) authenticates a closed prefix with independent coverage and
    counter evidence. Only the existing Projection can publish an active prefix.
    """
    def __init__(self, observer, grant, root, verify, publish_atomic):
        need(callable(verify) and callable(publish_atomic), 'provider')
        self.log = Ledger(root, grant['files'])
        self.verify = verify
        self.bound = (grant['epoch'], grant['request_sha'], root)
        self.start = grant['admitted_ns']
        self.end = min(grant['valid_until_ns'], self.start + 86400 * 10**9)
        self.seq = -1
        self.at = self.start
        self.failed = self.last = self.finished = False
        self.projection = observer.Projection(grant, root[0], self._active, publish_atomic)

    def _read(self, raw, phase):
        x = self.verify(raw)
        need(type(x) is dict and x['phase'] == phase and process_key(x['root'])
             and (x['epoch'], x['request_sha'], x['root']) == self.bound
             and number(x['pid'], 1) and x['pid'] == self.bound[2][0]
             and x['includes_children'] is True and x['current'] is True, 'binding')
        need(number(x['sequence']) and x['sequence'] > self.seq
             and number(x['at_ns'], 1) and number(x['expires_ns'], 1)
             and self.at <= x['at_ns'] <= time.time_ns() < x['expires_ns'] <= self.end,
             'clock')
        events = x['events']
        need(type(events) is tuple, 'events')
        for e in events:
            self.log.apply(e)
        self.log.barrier(x['through'], x['lost'], x['alive'])
        counts = counters(x)
        self.seq, self.at = x['sequence'], x['at_ns']
        return x, counts

    def _active(self, raw):
        x, c = self._read(raw, 'active')
        need(self.log.root in self.log.live and not self.log.exited, 'ended')
        out = {k: x[k] for k in ('epoch', 'request_sha', 'pid', 'current',
               'includes_children', 'sequence', 'at_ns', 'expires_ns')}
        return dict(out, members=dict(self.log.members), closed=dict(self.log.closed), **c)

    def publish(self, raw, *, final=False):
        need(not self.failed, 'stopped')
        self.failed = True
        need(not self.last and type(final) is bool, 'stopped')
        self.projection.push(raw, time.time_ns(), final)
        self.last = final
        self.failed = False

    def seal(self, raw):
        # A terminal, independently sealed drain. Never publish after actual exit.
        need(not self.failed, 'stopped')
        self.failed = True
        need(self.last and not self.finished, 'stopped')
        self._read(raw, 'terminal')
        need(self.log.exited and not self.log.live, 'tree-open')
        self.log.complete()
        self.finished = True
        self.failed = False

class Recorder:
    """For synchronous calls at the independent trusted handle boundary.
    sink retains the originals in the existing protected audit domain.
    Keep one instance for a serialized attempt, never one per notification.
    No open, retry, close, wait or process control is initiated here.
    """
    def __init__(self, sink):
        need(callable(sink), 'sink')
        self.sink = sink
        self.through = 0
        self.broken = False

    def _put(self, kind, process, **fields):
        need(not self.broken, 'sink')
        self.broken = True
        e = Event(self.through + 1, kind, process, **fields)
        need(self.sink(e) is True, 'sink')
        self.through = e.serial
        self.broken = False

    def birth(self, process, parent=()):
        self._put('birth', process, parent=parent)

    def opened(self, process, role, handle, file_id, readonly):
        self._put('open', process, role=role, handle=handle,
                  file_id=tuple(file_id), readonly=readonly)

    def local_opened(self, process, role, handle, flags):
        # Only at an actual independent broker owning this very handle.
        # Never look up a handle in a different process. No content reads.
        try:
            s = os.fstat(handle)
            forbidden = os.O_RDWR | os.O_WRONLY | os.O_APPEND | os.O_TRUNC | os.O_CREAT
            ro = type(flags) is int and not (flags & forbidden) and stat.S_ISREG(s.st_mode)
            file_id = (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns)
        except OSError as ex:
            self.failure(process, 'open', role, handle, ex.errno)
            raise
        self.opened(process, role, handle, file_id, ro)

    def closed(self, process, role, handle):
        self._put('close', process, role=role, handle=handle)

    def failure(self, process, kind, role, handle, code):
        need(kind in ('open','close') and type(code) is int and code != 0, 'error')
        self._put(kind, process, role=role, handle=handle, error=code)

    def exit(self, process, status):
        self._put('exit', process, error=status)
