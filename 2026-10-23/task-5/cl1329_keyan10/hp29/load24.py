"""Original 241 coordinator code-only storage. No release or execution."""
import hashlib
import os
from pathlib import Path
import socket
import stat
from contextlib import ExitStack

ROOT = Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
NAME = 'HP07-a01.cold.a6716d46ab7a8a4d'
DIR = os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC
PINS = {'accept24_split.py': 'a6716d46ab7a8a4d3c2eed5ce3699d22dd4b38a93850b7566c16f870ebacfb0e', 'registry24.py': '4214bfd7b4b0e39b78aba056e4447587cd512173b0d69fa58517755c6fddccfc', 'host24_r2.py': 'd3e8c24f856fa88e31d3fbdc276617aaca01231ae84b2b86517c3b5d5d2eeeed', 'prepare24_split.py': 'b6cfad06422b48c5409f44ac9dc53d768622fcecf260944c0b5194cc7acb80ff', 'split24.py': 'c37edea1a79c7a92766f63961beee75d7a248f5ac1f324a6320412ecf1346ff6', 'bound24_r2.zip': '507e6421aa5f2d09f1f5a4c4cb61561b67eb68f41e7de17fb7fc512fdcf4291f'}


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
