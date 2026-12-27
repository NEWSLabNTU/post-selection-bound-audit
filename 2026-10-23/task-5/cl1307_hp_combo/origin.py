"""HP07-a01 private combo origin. No command entry or general-purpose path input."""
from contextlib import ExitStack, contextmanager
from hashlib import sha256
import os
import stat
from types import SimpleNamespace

from .combo import ComboInputs, RUN, SIZE, need


_ROOT = "/home/thsxw/cl131/cl1005_multiobj/heldout/prelabel/a1"


class _SingleRead:
    def __init__(self, stream, expected):
        self.stream = stream
        self.expected = expected
        self.complete = False

    def writable(self):
        return self.stream.writable()

    def read(self, limit):
        need(limit == SIZE + 1 and self.stream is not None)
        stream, self.stream = self.stream, None
        raw = stream.read(limit)
        need(len(raw) == SIZE and sha256(raw).hexdigest() == self.expected)
        self.complete = True
        return raw


class Origin:
    """Construct once on the serial H parent. Site is already bound to grant."""
    def __init__(self, site, common, grant, roster, pins):
        self.inputs = ComboInputs(grant, roster, pins)
        self.site = site
        self.common = common
        self.seen = set()
        self.inodes = set()

    @contextmanager
    def _consume(self, run, grant, seed, basename, expected):
        pin = self.inputs.pins[seed]
        need((run, grant, basename, expected) ==
             (RUN, pin.grant, f"prelabel_{pin.seed}.npz", pin.package_sha256))
        need(seed not in self.seen)
        self.seen.add(seed)
        path = _ROOT + "/" + basename
        self.common.guard_path(path)
        closed = verified = False
        with self.site.member(RUN, "H", f"combo_{seed}", path, expected) as ticket:
            need(ticket.authorized_before_open() is True)
            with ExitStack() as stack:
                flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC

                def hold(part, parent, extra):
                    fd = os.open(part, flags | extra, dir_fd=parent)
                    stack.callback(os.close, fd)
                    return fd

                parent = hold("/", None, os.O_DIRECTORY)
                for part in _ROOT.split("/")[1:]:
                    parent = hold(part, parent, os.O_DIRECTORY)
                fd = hold(basename, parent, os.O_NONBLOCK)
                before = os.fstat(fd)
                key = before.st_dev, before.st_ino
                need(stat.S_ISREG(before.st_mode) and stat.S_IMODE(before.st_mode) == 0o600)
                need(before.st_size == SIZE and before.st_uid == os.geteuid())
                need(key not in self.inodes and ticket.accept_descriptor(fd, before) is True)
                self.inodes.add(key)
                with os.fdopen(fd, "rb", closefd=False) as f:
                    one = _SingleRead(f, expected)
                    yield one
                    need(one.complete)
                end = os.fstat(fd)
                need(end.st_size == SIZE and before.st_ctime_ns == end.st_ctime_ns)
                need(ticket.verified() is True)
                verified = True
            closed = True
        need(verified and closed and ticket.closed_and_recorded() is True)

    def attach(self, seed, m, shared, singles, decisions, verified_a1_sha256):
        """Use only previously authenticated resident inputs from this seed."""
        need(len(singles) == len(shared))
        def join():
            for w, (h, side) in zip(shared, singles):
                need(side["window_id"] == w.key and side["cache_npz_sha256"] == w.cache_hash)
                need(all(side[k] == w.meta[k] for k in ("slot_ids", "cand_ids")))
                yield SimpleNamespace(system=seed, key=w.key, rec=w.rec, day=w.day, L=w.L,
                                      meta=w.meta, cache_hash=w.cache_hash, cache=w.cache,
                                      speed=w.speed, ctx18=w.ctx18, single=h, side=side,
                                      kind=h["a_type"])
        s, n6 = decisions
        return self.inputs.take(seed, m, join(), s, n6, verified_a1_sha256, self._consume)
