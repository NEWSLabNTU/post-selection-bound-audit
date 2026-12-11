"""CL133 process guard (sys.addaudithook).

Every network event, every file write / create / delete / rename / link outside the allowed roots, and every process
launch other than the two read-only probes seen in the 241 import test (`uname -p` from platform, `fc-list` from the
matplotlib font cache) is a REFUSED event: recorded, and in strict mode raised (the operation does not happen).
Allowed process probes are recorded as ALLOWED events.  Paths given relative to a dir_fd are resolved through
/proc/self/fd; other relative paths resolve against the current directory (launchers cd into the work dir).
Python-level events only (C-level I/O inside extensions is not audited).

rev2 (2026-11-11): rev1 judged dir_fd-relative removes by the bare name (filelock's TemporaryDirectory link probe under
TMPDIR showed up as 'probe-source') and refused every process launch.
"""
import os
import sys

NET_EVENTS = {'socket.connect', 'socket.getaddrinfo', 'socket.gethostbyname', 'socket.bind', 'urllib.Request',
              'http.client.connect', 'ftplib.connect', 'smtplib.connect'}
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC
# event -> list of (path_arg_index, dir_fd_arg_index or None)
PATH_EVENTS = {'os.remove': [(0, 1)], 'os.rmdir': [(0, 1)], 'os.mkdir': [(0, 2)], 'os.chmod': [(0, 2)],
               'os.utime': [(0, 3)], 'os.truncate': [(0, None)], 'os.symlink': [(1, 2)],
               'os.rename': [(0, 2), (1, 3)], 'os.link': [(0, 2), (1, 3)], 'shutil.rmtree': [(0, None)],
               'shutil.copyfile': [(1, None)], 'shutil.move': [(0, None), (1, None)]}
PROC_EVENTS = {'subprocess.Popen', 'os.system', 'os.exec', 'os.posix_spawn', 'os.fork', 'os.forkpty', 'os.spawn'}
ALLOWED_PROBES = {'uname', 'fc-list'}


def _resolve(p, dir_fd):
    if isinstance(p, int):
        return None
    p = os.fsdecode(p)
    if not os.path.isabs(p) and isinstance(dir_fd, int) and dir_fd >= 0:
        p = os.path.join(os.readlink('/proc/self/fd/%d' % dir_fd), p)
    return os.path.realpath(p)


def install(allowed_roots, strict, deny_read=()):
    # CL992-S3 copy: (1) separator-aware root test so the same file runs on the PC stand-ins (os.sep is '/' on the
    # servers, where the test is the original one); (2) deny_read: any open under these roots, also for reading, is
    # refused (the WOMD evaluation tree on 241).
    allowed = tuple(os.path.realpath(r).rstrip('/' + os.sep) + os.sep for r in allowed_roots)
    denied = tuple(os.path.realpath(r).rstrip('/' + os.sep) + os.sep for r in deny_read)
    events = []

    def ok(rp):
        return rp is None or (rp + os.sep).startswith(allowed) or rp == '/dev/null'

    def denied_read(rp):
        return bool(denied) and rp is not None and (rp + os.sep).startswith(denied)

    def hook(event, args):
        verdict = None
        try:
            if event in NET_EVENTS:
                verdict = ('REFUSED', event, repr(args)[:200])
            elif event == 'open':
                path, mode, flags = (list(args) + [None, None, None])[:3]
                writing = (isinstance(mode, str) and any(c in mode for c in 'wax+')) or \
                          (mode is None and isinstance(flags, int) and flags & WRITE_FLAGS)
                if writing and not ok(_resolve(path, None)):
                    verdict = ('REFUSED', event, repr(path)[:200], mode, flags)
                elif denied_read(_resolve(path, None)):
                    verdict = ('REFUSED', 'open-denied-root', repr(path)[:200], mode, flags)
            elif event in PATH_EVENTS:
                for pi, fi in PATH_EVENTS[event]:
                    if pi < len(args) and isinstance(args[pi], (str, bytes, os.PathLike)):
                        rp = _resolve(args[pi], args[fi] if fi is not None and fi < len(args) else None)
                        if not ok(rp):
                            verdict = ('REFUSED', event, rp)
                            break
            elif event in PROC_EVENTS:
                exe = os.path.basename(os.fsdecode(args[0])) if args and isinstance(args[0], (str, bytes, os.PathLike)) else repr(args)[:80]
                verdict = ('ALLOWED' if exe in ALLOWED_PROBES and event == 'subprocess.Popen' else 'REFUSED',
                           event, repr(args)[:200])
        except Exception as exc:  # an unresolvable event is refused, never silently passed
            verdict = ('REFUSED', event, 'guard_error %s: %s' % (type(exc).__name__, exc), repr(args)[:200])
        if verdict is not None:
            events.append(verdict)
            if strict and verdict[0] == 'REFUSED':
                raise PermissionError('CL133 guard refused: %r' % (verdict,))

    sys.addaudithook(hook)
    return events
