nvidia-smi --help >/dev/null 2>&1 || exit 71
ulimit -c 0 || exit 72
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
exec /usr/bin/python3 -IBS - 2>/dev/null <<'W4ID_PY'
import hashlib, os, stat, sys
from contextlib import ExitStack

ORDER = 'W4ID241_1227_01'
TARGETS = (
    ("A1","/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/womdr/entry.py","aaefbc08459321f54a004c98cda12024cbecc8f9de0dc953e4c174ee2a72e17e"),
    ("A2","/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/womdr/environment.py","de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1"),
    ("A3","/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/cl298/features.py","3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3"),
    ("A4","/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/cl298/cl240_core.py","00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40"),
    ("A5","/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/cl298/cl243_core.py","5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8"),
    ("AC","/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/cl298/cl298_core.py","a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6"),
    ("N1","/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl240_core.py","beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138"),
    ("N2","/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl243_core.py","5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8"),
    ("N3","/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py","1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68"),
)

def require(ok):
    if not ok:
        raise ValueError()

def location(s):
    return (s.st_dev, s.st_ino, s.st_mode, s.st_uid, s.st_gid)

def stamp(s):
    return location(s) + (s.st_size, s.st_nlink, s.st_mtime_ns, s.st_ctime_ns)

def info(parent, name):
    return os.stat(name, dir_fd=parent, follow_symlinks=False)

def audit(path, pin):
    parts = path.split('/')[1:]
    dirs = os.O_PATH | os.O_CLOEXEC | os.O_NOFOLLOW | os.O_DIRECTORY
    with ExitStack() as stack:
        def held(fd):
            stack.callback(os.close, fd)
            return fd

        parent = held(os.open('/', dirs))
        links = []
        for name in parts[:-1]:
            try:
                x = info(parent, name)
            except FileNotFoundError:
                for p, n, ident in links:
                    require(location(info(p, n)) == ident)
                return 'MISSING'
            require(stat.S_ISDIR(x.st_mode))
            child = held(os.open(name, dirs, dir_fd=parent))
            require(location(os.fstat(child)) == location(x))
            links.append((parent, name, location(x)))
            parent = child
        leaf = parts[-1]
        try:
            x = info(parent, leaf)
        except FileNotFoundError:
            for p, n, ident in links:
                require(location(info(p, n)) == ident)
            return 'MISSING'
        require(stat.S_ISREG(x.st_mode) and x.st_nlink == 1)
        sig = stamp(x)
        flags = os.O_RDONLY | os.O_CLOEXEC | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_NOCTTY
        fd = held(os.open(leaf, flags, dir_fd=parent))
        require(stamp(os.fstat(fd)) == sig)
        for p, n, ident in links:
            require(location(info(p, n)) == ident)
        h = hashlib.sha256()
        remaining = x.st_size
        while remaining:
            chunk = os.read(fd, min(remaining, 65536))
            require(bool(chunk))
            h.update(chunk)
            remaining -= len(chunk)
        require(os.read(fd, 1) == b'')
        require(stamp(os.fstat(fd)) == sig and stamp(info(parent, leaf)) == sig)
        for p, n, ident in links:
            require(location(info(p, n)) == ident)
        return 'MATCH' if h.hexdigest() == pin else 'DIFFERENT'

def run():
    tag = 'ACCOUNT'
    try:
        require(os.environ.get('USER') == 'thsxw' and os.environ.get('HOME') == '/home/thsxw')
        require(os.geteuid() == os.getuid() and os.geteuid() != 0)
        require(os.environ.get('CUDA_VISIBLE_DEVICES') == '' and sys.dont_write_bytecode)
        for tag, path, pin in TARGETS:
            state = audit(path, pin)
            print(ORDER, tag, state, flush=True)
            if state == 'DIFFERENT':
                return 3
    except Exception:
        print(ORDER, tag, 'HOLD', flush=True)
        return 2
    print(ORDER, 'END', flush=True)
    return 0

sys.exit(run())
W4ID_PY
