"""Original 241 coordinator code-only storage. No release or execution."""
import hashlib
import os
from pathlib import Path
import socket
import stat
from contextlib import ExitStack

ROOT = Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
NAME = 'HP07-a01.cold.00cc7adfad332f16'
DIR = os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC
PINS = {'accept24_split.py': '00cc7adfad332f1661d7baa968a321347900b32d3ffa59fe2e838d1ea4b5c39e', 'registry24.py': '74c176a1f374d8a81100a4c7181200188acecf70e782ca3c611d8fbedea9cac3', 'host24_r2.py': '3b09f811103fd1231a99b3ddd2e9178075c727eff16beaaa37e50b6cd7a0c1d3', 'prepare24_split.py': 'b6cfad06422b48c5409f44ac9dc53d768622fcecf260944c0b5194cc7acb80ff', 'split24.py': 'c37edea1a79c7a92766f63961beee75d7a248f5ac1f324a6320412ecf1346ff6', 'bound24_r2.zip': 'a69755258250571ad2c844eee452f323c5941d00f5e6db20eb5e6d85cc077c28'}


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
