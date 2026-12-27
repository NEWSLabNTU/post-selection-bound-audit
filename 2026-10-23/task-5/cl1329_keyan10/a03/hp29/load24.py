"""Original 241 coordinator code-only storage. No release or execution."""
import hashlib
import os
from pathlib import Path
import socket
import stat
from contextlib import ExitStack

ROOT = Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
NAME = 'HP07-a03.cold.53f9bde70000fb2f'
DIR = os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC
PINS = {'accept24_split.py': '53f9bde70000fb2fdca2e8dc6b38370e88e7d067cb59e26156fe4ea9a1639ce8', 'registry24.py': '7afa63c85498bb9a711e06b948dc51418bbd25c546c3826333b785a40273db51', 'host24_r2.py': '7fef376202764ac1e2e5e47954bd8ecec801db336f4296d15a8357af28e70669', 'prepare24_split.py': 'b6cfad06422b48c5409f44ac9dc53d768622fcecf260944c0b5194cc7acb80ff', 'split24.py': '105272075885c9c8a724a715be56e30727ca0f90010f87080025b7239b61ca5e', 'bound24_r2.zip': '78d9ae1b477bcd1f8f5418cf71207983836ad58f56e9e13f1a9660c1310c1fa0'}


def need(ok):
    if not ok:
        raise RuntimeError('HP07 cold HOLD')


def verify(name, raw):
    need(type(raw) is bytes and 0 < len(raw) <= 1048576)
    need(hashlib.sha256(raw).hexdigest() == PINS[name])


def parent(stack):
    need(socket.gethostname() == 'newslab-server-241' and os.getuid() == os.geteuid() == 1000090)
    fd = os.open('/', DIR)
    stack.callback(os.close, fd)
    for part in ROOT.parts[1:]:
        fd = os.open(part, DIR, dir_fd=fd)
        stack.callback(os.close, fd)
    private(fd)
    return fd


def private(fd):
    st = os.fstat(fd)
    need(stat.S_ISDIR(st.st_mode) and st.st_uid == os.geteuid() and stat.S_IMODE(st.st_mode) == 0o700)


def load_code():
    """Only exact known cold assets. Caller authenticates this loader before use."""
    result = {}
    with ExitStack() as stack:
        root = parent(stack)
        directory = os.open(NAME, DIR, dir_fd=root)
        stack.callback(os.close, directory)
        private(directory)
        for name in PINS:
            fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_NONBLOCK, dir_fd=directory)
            with os.fdopen(fd, 'rb') as stream:
                st = os.fstat(fd)
                need(stat.S_ISREG(st.st_mode) and st.st_nlink == 1 and st.st_uid == os.geteuid())
                need(stat.S_IMODE(st.st_mode) == 0o400 and 0 < st.st_size <= 1048576)
                raw = stream.read(st.st_size+1)
                end = os.fstat(fd)
                need(end.st_ctime_ns == st.st_ctime_ns and end.st_size == st.st_size == len(raw))
                verify(name, raw)
                result[Path(name).stem] = raw
    entry = result.pop('accept24_split')
    return entry, result
