from contextlib import contextmanager
from pathlib import Path


@contextmanager
def lock(path):
    import fcntl
    with Path(path).open('a') as handle:
        try:
            fcntl.flock(handle,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError('Another process already holds this r2 lock: '+str(path))
        yield
