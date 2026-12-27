"""Review only. Stand-ins that let the POSIX branches of the programs run on Windows: owner and mode are kept in an alternate data
stream of each file or folder, umask 0022, O_DIRECTORY and O_NOFOLLOW, rename that overwrites, wait4, flock, resource, /proc."""
import builtins, errno, io, msvcrt, os, subprocess, sys, types
from types import SimpleNamespace as NS
UID, UMASK = 1000090, int(os.environ.get('STANDIN_UMASK', '22'), 8)
R = NS(open=os.open, stat=os.stat, lstat=os.lstat, mkdir=os.mkdir, fsync=os.fsync, close=os.close, bopen=builtins.open, Popen=subprocess.Popen)
os.O_DIRECTORY, os.O_NOFOLLOW, os.WNOHANG = 1 << 24, 1 << 25, 1
dirs, procs = set(), {}


def setmode(path, mode):
    with R.bopen(os.fspath(path) + ':mode', 'w') as f:
        f.write('%o' % mode)


def getmode(path, isdir):
    try:
        with R.bopen(os.fspath(path) + ':mode') as f:
            return int(f.read(), 8)
    except (OSError, ValueError):
        return 0o777 & ~UMASK if isdir else 0o666 & ~UMASK


class St:
    def __init__(self, real, path):
        self.real, self.st_uid = real, UID
        d = real.st_mode & 0o170000 == 0o040000
        self.st_mode = real.st_mode & 0o170000 | getmode(path, d)

    def __getattr__(self, k):
        return getattr(self.real, k)


def opn(path, flags, mode=0o777, **k):
    if flags & os.O_NOFOLLOW and os.path.islink(path):
        raise OSError(errno.ELOOP, 'link')
    if flags & os.O_DIRECTORY:
        if not os.path.isdir(path):
            raise NotADirectoryError(path)
        fd = R.open(os.devnull, os.O_RDWR)
        dirs.add(fd)
        return fd
    new = not os.path.lexists(path)
    fd = R.open(path, flags & ~(os.O_NOFOLLOW | os.O_DIRECTORY) | os.O_BINARY, 0o600, **k)
    if flags & os.O_CREAT and new:
        setmode(path, mode & ~UMASK)
    return fd


def mkdir(path, mode=0o777, **k):
    R.mkdir(path, 0o777)
    setmode(path, mode & ~UMASK)


def st(path, **k):
    x = R.stat(path, **k)
    return x if isinstance(path, int) else St(x, path)


def close(fd):
    dirs.discard(fd)
    R.close(fd)


def openfile(file, *a, **k):
    name = os.fspath(file).replace('\\', '/') if isinstance(file, (str, os.PathLike)) else ''
    if name == '/proc/meminfo':
        return io.StringIO('MemTotal:  131000000 kB\nMemAvailable:   85000000 kB\n')
    if name == '/proc/self/status':
        return io.StringIO('Name:\tpython\nVmRSS:\t  %d kB\n' % rss())
    return R.bopen(file, *a, **k)


def rss():
    import ctypes

    class C(ctypes.Structure):
        _fields_ = [('cb', ctypes.c_ulong), ('faults', ctypes.c_ulong)] + [(k, ctypes.c_size_t) for k in ('peak', 'now', 'a', 'b', 'c', 'd', 'e', 'f')]
    c = C()
    c.cb = ctypes.sizeof(c)
    ctypes.windll.kernel32.GetCurrentProcess.restype = ctypes.c_void_p
    ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.c_void_p(ctypes.windll.kernel32.GetCurrentProcess()), ctypes.byref(c), c.cb)
    return c.peak // 1024


class Popen(R.Popen):
    def __init__(self, *a, preexec_fn=None, start_new_session=False, **k):
        if preexec_fn:
            preexec_fn()                                 # that its names resolve; the values go to `asked`
        super().__init__(*a, **k)
        procs[self.pid] = self


def wait4(pid, flags):
    import _winapi
    h = procs[pid]._handle
    if _winapi.WaitForSingleObject(h, 0) != _winapi.WAIT_OBJECT_0:
        return 0, 0, NS(ru_maxrss=0)
    return pid, (_winapi.GetExitCodeProcess(h) & 255) << 8, NS(ru_maxrss=204800)


def flock(f, how):
    f.seek(0)
    msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)


asked = []
os.open, os.mkdir, os.stat, os.lstat, os.close, os.wait4 = opn, mkdir, st, lambda p, **k: St(R.lstat(p, **k), p), close, wait4
os.fsync = lambda fd: None if fd in dirs else R.fsync(fd)
os.rename = os.replace                                   # POSIX: the target is overwritten without a word
os.getuid = os.geteuid = lambda: UID
os.nice = lambda n: asked.append(('nice', n))
builtins.open = io.open = openfile
subprocess.Popen = Popen
sys.modules['resource'] = NS(RLIMIT_CORE=4, RUSAGE_SELF=0, setrlimit=lambda *a: asked.append(a), getrusage=lambda w: NS(ru_maxrss=rss()))
sys.modules['fcntl'] = NS(LOCK_EX=2, LOCK_NB=4, flock=flock)
