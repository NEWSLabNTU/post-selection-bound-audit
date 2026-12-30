nvidia-smi --help >/dev/null || exit 69
set -eu
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' LC_ALL=C
exec /usr/bin/python3 -IBS - <<'MT241_SOFTWARE_Q'
import os, stat, hashlib, sys

HOST = "newslab-server-241"
CHAIN = ("home", "thsxw", "cl131", "formal_s20261007", "code", "cl131")
FILES = (
    ("cache_build.py", 15357, "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"),
    ("native_rows.py", 7889, "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"),
    ("ledger.py", 11571, "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"),
    ("semantics.py", 4623, "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"),
    ("model_adapter.py", 6416, "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"),
)
DIR = os.O_RDONLY | os.O_NOFOLLOW | os.O_DIRECTORY | os.O_CLOEXEC
READ = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC
def need(ok, n, leaf=None, reason=None):
    if not ok:
        if n == 73:
            sys.stdout.write("MT241-Q3 STOP %s %s\n" % (leaf, reason))
            sys.stdout.flush()
        raise SystemExit(n)

def ident(s):
    return (s.st_dev, s.st_ino, s.st_mode)

def stamp(s):
    return ident(s) + (s.st_size, s.st_mtime_ns, s.st_ctime_ns)

def inspect():
    need(os.uname().nodename == HOST and os.getuid() == os.geteuid() == 1000090, 70)
    need(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode, 70)
    parents, opened, result = [], [], []
    try:
        parents.append(os.open("/", DIR))
        for component in CHAIN:
            parents.append(os.open(component, DIR, dir_fd=parents[-1]))
        root = parents[-1]
        for name, length, expected in FILES:
            before = os.stat(name, dir_fd=root, follow_symlinks=False)
            need(stat.S_ISREG(before.st_mode), 72)
            need(before.st_size == length, 73, name, "LENGTH")
            fd = os.open(name, READ, dir_fd=root)
            opened.append((fd, name, stamp(before)))
            need(stamp(os.fstat(fd)) == stamp(before), 74)
            left, h = length, hashlib.sha256()
            while left:
                b = os.read(fd, left)
                need(bool(b), 73, name, "EARLY_EOF")
                h.update(b)
                left -= len(b)
            need(not os.read(fd, 1), 73, name, "TRAILING")
            found = h.hexdigest()
            need(found == expected, 73, name, "SHA256")
            result.append("%s %d %s" % (name, length, found))
        for fd, name, first in opened:
            need(stamp(os.fstat(fd)) == first, 74)
            need(stamp(os.stat(name, dir_fd=root, follow_symlinks=False)) == first, 74)
        for i, name in enumerate(CHAIN):
            child = os.stat(name, dir_fd=parents[i], follow_symlinks=False)
            need(ident(child) == ident(os.fstat(parents[i+1])), 74)
    finally:
        for fd, _, _ in reversed(opened):
            os.close(fd)
        for fd in reversed(parents):
            os.close(fd)
    return "MT241 CL131-A STATIC 5\n" + "\n".join(result) + "\nEND MT241\n"

try:
    sys.stdout.write(inspect())
    sys.stdout.flush()
except OSError:
    raise SystemExit(71) from None
MT241_SOFTWARE_Q
