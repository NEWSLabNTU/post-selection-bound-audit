"""Load by verified digest inside the dedicated research-10 registrar on 241.
No shell entry, service, socket, producer of slot facts or synthetic lease.
Use project(...) before the original scheduling commitment. Bind the callback
from that original commitment. Delivery accepts precisely two byte strings.
"""
import hashlib
import os
import stat
import types
from pathlib import Path

HERE = Path('/home/thsxw/cl131/cl1005_multiobj/heldout/HP07-a05.link.1fd03f4dae39b8b2')
PIN = '349463915209c239e16d12117f93842f5680f3ca2a7603e46007e78689b28a1a'
AUTHORITY = '01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
_consumed = False


def need(x):
    if not x:
        raise RuntimeError('retain HP07 original')


def _holder():
    need(os.getuid() == os.geteuid() == 1000090)
    need(HERE.resolve(strict=True) == HERE)
    mode = os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC
    folder = os.open(HERE,mode|os.O_DIRECTORY)
    try:
        st = os.fstat(folder)
        need(st.st_uid == os.getuid() and stat.S_IMODE(st.st_mode) == 0o700)
        fd = os.open('custody24.py',mode|os.O_NONBLOCK,dir_fd=folder)
        with os.fdopen(fd,'rb') as f:
            st = os.fstat(fd)
            need(stat.S_ISREG(st.st_mode) and st.st_nlink == 1 and st.st_uid == os.getuid())
            need(stat.S_IMODE(st.st_mode) == 0o400)
            raw = f.read(st.st_size+1)
            end = os.fstat(fd)
            need(st.st_size == end.st_size == len(raw) and st.st_ctime_ns == end.st_ctime_ns)
            need(hashlib.sha256(raw).hexdigest() == PIN)
    finally:
        os.close(folder)
    module = types.ModuleType('custody24')
    exec(compile(raw,'custody24.py','exec',dont_inherit=True),vars(module))
    return module


def project(site, schedule, costs):
    """Unsigned, immutable inputs for the registrar to authenticate and bind."""
    need(not _consumed)
    return _holder().project(site, schedule, costs)


def bind(lease, site_pin, schedule_pin):
    """Only the actual registrar may supply its existing, live original lease.
    The original scheduler keeps exclusive assignment through receipt. Neither
    the token nor either independent pin can be supplied by the event sender.
    """
    parent = os.getpid()
    need(not _consumed and lease.parent == parent and lease.authority == AUTHORITY)
    need(callable(lease.confirmed))
    for h in (site_pin,schedule_pin):
        need(type(h) is str and len(h) == 64 and int(h,16) > 0)
    def deliver(site_raw, schedule_raw):
        global _consumed
        need(not _consumed and os.getpid() == parent)
        _consumed = True
        need(type(site_raw) is bytes and type(schedule_raw) is bytes)
        need(hashlib.sha256(site_raw).hexdigest() == site_pin)
        need(hashlib.sha256(schedule_raw).hexdigest() == schedule_pin)
        return _holder().on_release(lease,site_raw,schedule_raw,site_pin,schedule_pin)
    return deliver
