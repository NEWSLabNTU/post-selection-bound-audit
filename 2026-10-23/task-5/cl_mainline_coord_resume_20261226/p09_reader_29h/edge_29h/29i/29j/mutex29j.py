"""Custodian mutex for critical29i.Custody. Never creates a file or grants authority.

Every participant must use the same authenticated, pre-existing dedicated file
in the pinned private Store on one host, with the same locking backend. Do not
fork with an open lock, replace the namespace, or mix protocols. Construct a
fresh instance per process. Lock lifetime is independent of .taken and .ok.
"""
import errno
import os
import stat
import threading
from time import sleep

from claim29i import Store
from file29 import namespace, require


def _attempt(fd):
    if os.name == 'nt':
        import msvcrt
        try:
            msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
        except OSError as exc:
            if exc.errno in (errno.EACCES, errno.EAGAIN, errno.EDEADLK):
                return False
            raise
    elif os.name == 'posix':
        import fcntl
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return False
    else:
        raise RuntimeError('unsupported lock platform')
    return True


class Mutex:
    def __init__(self, store, path, device, inode):
        require(type(store) is Store and type(path) is type(store.directory)
                and path.parent == store.directory and path.is_absolute()
                and type(device) is int and type(inode) is int and inode != 0,
                'lock registration')
        self._store, self._path, self._identity = store, path, (device, inode)
        self._pid = os.getpid()
        self._owner = threading.local()

    def _check(self, fd=None):
        root = namespace(self._store.directory).stat()
        require(root.st_ino and (root.st_dev, root.st_ino) ==
                (self._store.device, self._store.inode), 'lock directory')
        for s in ([self._path.lstat()] if fd is None else [os.fstat(fd), self._path.lstat()]):
            require(stat.S_ISREG(s.st_mode) and s.st_nlink == 1 and s.st_size >= 1
                    and (s.st_dev, s.st_ino) == self._identity, 'lock identity')

    def acquire(self, blocking=True):
        require(os.getpid() == self._pid and not hasattr(self._owner, 'fd'), 'lock owner')
        self._check()
        flags = os.O_RDWR | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_BINARY', 0)
        fd = os.open(self._path, flags)
        try:
            self._check(fd)
            while not _attempt(fd):
                if not blocking:
                    return False
                sleep(0.02)
            self._check(fd)
            self._owner.fd = fd
            fd = None
            return True
        finally:
            if fd is not None:
                os.close(fd)

    def release(self):
        require(os.getpid() == self._pid and hasattr(self._owner, 'fd'), 'lock owner')
        fd = self._owner.fd
        del self._owner.fd
        try:
            if os.name == 'nt':
                import msvcrt
                msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)
