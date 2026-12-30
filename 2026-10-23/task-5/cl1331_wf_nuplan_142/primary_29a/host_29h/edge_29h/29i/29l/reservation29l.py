"""P09 29L. Source-side reservation before the unmodified 29K acquire.

The custodian supplies the same short mutex to all participants, the one
pre-existing private source directory for this issue, and authenticated
observe/reserve/head callbacks. No reader store or credential is created.
"""
from contextlib import contextmanager
from os import getpid

import cursor29k
from file29 import namespace, once, require, stable, token


def bind(order, scope, *, mutex, source_root, observe, reserve, head, from_live):
    """Return the acquire argument of producer29i.Run.run_once.

    source_root = (absolute path, device, inode), independently pinned per issue.
    observe() -> (original binding, authenticated calling writer, still authorized).
    Its True includes the same live source owner and generation, not just a date.
    The owner's bounded source callbacks run *inside* the same mutex as withdrawal.
    They must not reacquire it, wait for a reader or push into the host.
    """
    pid = getpid()
    directory, device, inode = source_root
    issued = order.binding
    identity = token(issued)
    require(type(device) is type(inode) is int and inode != 0, 'source root pin')
    require(type(issued.generation) is int and type(scope.generation) is int
            and scope.generation == issued.generation, 'source generation')

    @contextmanager
    def short():
        require(getpid() == pid and mutex.acquire() is True, 'source mutex')
        try:
            yield
        finally:
            mutex.release()

    def verify(first=False):
        seen, principal, current = observe()
        require(type(seen) is type(issued) and type(seen.generation) is int
                and seen == order.binding == issued and token(seen) == identity
                and token(order.binding) == identity, 'source binding')
        require(type(principal) is str and principal.strip()
                and principal == issued.writer_id != issued.reader_id, 'source identity')
        require(current is True, 'withdrawn')
        root = namespace(directory)
        loc = root.stat()
        require((loc.st_dev, loc.st_ino) == (device, inode), 'source directory')
        mark = root / 'p09.source.reserved'
        if first:
            # Never undo this even on a partial write, death, withdrawal or handback.
            once(mark, identity)
        require(stable(mark) == identity, 'source reservation')

    class Held:
        def __init__(self, assigned):
            self.raw = reserve(assigned)
            require(self.raw is not None, 'source unknown')

        @property
        def binding(self):
            return self.raw.binding

        @property
        def start(self):
            return self.raw.start

        def valid(self, assigned):
            with short():
                verify()
                return assigned is order and self.raw.valid(order) is True

        def release(self):
            # Cleanup only. Withdrawal must not prevent giving the source back.
            with short():
                return self.raw.release() is True

    def guarded_head(lease, assigned):
        def fresh():
            verify()
            require(assigned is order, 'source order')
            cursor29k._live(lease.raw, assigned)

        with short():
            fresh()
            header = head(lease.raw, assigned)
            require(type(header) is tuple and len(header) == 5 and callable(header[4]),
                    'source header')

        def read():
            # 29K checked slot and window first. Close the last revocation gap
            # with an independent, under-lock check and one synchronous take.
            with short():
                fresh()
                return header[4]()
        return header[:4] + (read,)

    original = cursor29k.bind(order, scope, reserve=Held, head=guarded_head,
                              from_live=from_live)

    def acquire(assigned):
        require(assigned is order, 'source order')
        with short():
            verify(first=True)
            return original(assigned)
    return acquire
