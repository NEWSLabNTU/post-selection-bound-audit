from contextlib import contextmanager
from pathlib import Path


@contextmanager
def lock(path):
    import fcntl
    with Path(path).open('a') as f:
        try:
            fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError('Diagnostic launcher already running')
        yield
