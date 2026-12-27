"""Original 241 coordinator code-only storage. No release or execution."""
import hashlib
import os
from pathlib import Path
import socket
import stat
from contextlib import ExitStack

ROOT = Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
NAME = 'HP07-a04.cold.829c2e8498db757b'
DIR = os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC
PINS = {'accept24_split.py': '829c2e8498db757b5a9d696e0308753d65a39f9a50985889eb20e010e67acf59', 'registry24.py': 'df7fd0b9350719bec31d9d22d70111f8b4a4851d1e4080f7c8c1e2e356e35c9d', 'host24_r2.py': 'ee8513b5f50b6776752e49010110b5994a54fda0a704ee3078f28b117e6b03cd', 'prepare24_split.py': 'b6cfad06422b48c5409f44ac9dc53d768622fcecf260944c0b5194cc7acb80ff', 'split24.py': 'b47dbee09ea984110b96386d9b2c95a3d6264075aa79e7095a496d204ea4bb23', 'bound24_r2.zip': '0db9c5d4a9bbe1036b69fa68deb4f8874784cb4394b4110b9bd2e70c49ddf280'}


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
