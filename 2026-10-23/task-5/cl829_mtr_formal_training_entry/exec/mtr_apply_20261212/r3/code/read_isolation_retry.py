"""Linux filesystem access boundary for CL965's deciding process."""

import ctypes
import os
import platform
import resource
import stat


READ_FILE, READ_DIR = 1 << 2, 1 << 3
WRITE_FILE, MAKE_REG, MAKE_DIR = 1 << 1, 1 << 8, 1 << 7
REMOVE_FILE = 1 << 5
READ = READ_FILE | READ_DIR
WRITE = WRITE_FILE | MAKE_REG | MAKE_DIR


class Ruleset(ctypes.Structure):
    _fields_ = [('handled_access_fs', ctypes.c_uint64)]


class PathRule(ctypes.Structure):
    _pack_ = 1
    _fields_ = [('allowed_access', ctypes.c_uint64), ('parent_fd', ctypes.c_int32)]


def restrict(read_roots, private_destination, runtime_scratch):
    if platform.system() != 'Linux' or platform.machine() not in ('x86_64', 'aarch64'):
        raise OSError('landlock unavailable on this platform')
    libc = ctypes.CDLL(None, use_errno=True)

    def checked(code):
        if code == -1:
            raise OSError(ctypes.get_errno(), 'landlock')
        return code

    # Drop inherited descriptors before the ruleset is built. Only standard streams remain.
    limit, _ = resource.getrlimit(resource.RLIMIT_NOFILE)
    os.closerange(3, limit)
    abi = checked(libc.syscall(444, None, 0, 1))
    if abi < 3:
        raise OSError('landlock ABI 3 required')
    rules = Ruleset((1 << 15) - 1)
    rules_fd = checked(libc.syscall(444, ctypes.byref(rules), ctypes.sizeof(rules), 0))
    try:
        destinations = [(private_destination, READ | WRITE), (runtime_scratch, READ | WRITE | REMOVE_FILE)]
        for path, rights in [*((path, READ) for path in read_roots), *destinations]:
            path_fd = os.open(path, os.O_CLOEXEC | os.O_PATH)
            try:
                if not stat.S_ISDIR(os.fstat(path_fd).st_mode):
                    rights &= READ_FILE | WRITE_FILE
                rule = PathRule(rights, path_fd)
                checked(libc.syscall(445, rules_fd, 1, ctypes.byref(rule), 0))
            finally:
                os.close(path_fd)
        checked(libc.prctl(38, 1, 0, 0, 0))  # PR_SET_NO_NEW_PRIVS
        checked(libc.syscall(446, rules_fd, 0))
    finally:
        os.close(rules_fd)
    return abi
