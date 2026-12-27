"""Original 241 coordinator code-only storage. No release or execution."""
import hashlib
import os
from pathlib import Path
import socket
import stat
from contextlib import ExitStack

ROOT = Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
NAME = 'HP07-a05.cold.74542e758dce3efa'
DIR = os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC
PINS = {'accept24_split.py': '74542e758dce3efae7766d9009e43618e63f6e8c7bd3ad3539d6f85ebe537743', 'registry24.py': 'aa6e2b32f3341a538ce7a7b6856b9d9940ac49b1983433f757121ac28a8976e4', 'host24_r2.py': '99a898e3b6a4abba892e626f37724a9e1fb9e039dcc753d657a6a48dd3a5cefa', 'prepare24_split.py': 'b6cfad06422b48c5409f44ac9dc53d768622fcecf260944c0b5194cc7acb80ff', 'split24.py': 'efca7a4247fd9e869f6f71f0af8be47bc8a113685ee6cd3977028607c2d11650', 'bound24_r2.zip': 'cced78fdeaac0926324ec7b53ef6a0588581c3106ed96a9ef68e805774a55f11'}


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
