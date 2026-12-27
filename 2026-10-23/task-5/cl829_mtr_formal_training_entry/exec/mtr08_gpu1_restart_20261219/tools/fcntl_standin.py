"""PC only: run a server program on Windows with a stand-in for the fcntl module (flock through a lock file opened exclusively).
usage: python -B fcntl_standin.py PROGRAM.py ARGS..."""
import msvcrt
import runpy
import sys
import types

m = types.ModuleType('fcntl')
m.LOCK_EX, m.LOCK_NB = 2, 4


def flock(f, flags):
    fd = f if isinstance(f, int) else f.fileno()
    msvcrt.locking(fd, msvcrt.LK_NBLCK if flags & 4 else msvcrt.LK_LOCK, 1)


m.flock = flock
sys.modules['fcntl'] = m
if __name__ == '__main__':
    sys.argv = sys.argv[1:]
    runpy.run_path(sys.argv[0], run_name='__main__')
