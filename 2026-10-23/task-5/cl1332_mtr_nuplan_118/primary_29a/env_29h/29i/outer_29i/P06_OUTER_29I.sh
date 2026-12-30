nvidia-smi --help >/dev/null 2>&1 || exit $?
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -IBS -X utf8 -c '
import hashlib, json, os, stat, sys

roots = ("/home/thsxw/cl131/cl149_gate", "/home/thsxw/cl131/formal_s20261007/code")
names = ("cl149_gate", "cl131", "cl131.common", "cl131.scoring")
dirs = os.O_PATH | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_DIRECTORY
files = os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_NONBLOCK | os.O_NOCTTY
held, chain, negatives = [], [], []

class Stop(Exception):
    pass

def need(ok, why):
    if not ok:
        raise Stop(why)

def info(fd, part):
    return os.stat(part, dir_fd=fd, follow_symlinks=False)

def identity(s):
    return (s.st_dev, s.st_ino, s.st_mode)

def revision(s):
    return identity(s) + (s.st_nlink, s.st_size, s.st_mtime_ns, s.st_ctime_ns)

def descend(parent, part, before):
    need(stat.S_ISDIR(before.st_mode), "NOT_DIRECTORY")
    fd = os.open(part, dirs, dir_fd=parent)
    held.append(fd)
    key = identity(before)
    need(identity(os.fstat(fd)) == key == identity(info(parent, part)), "CHANGED")
    chain.append((parent, part, fd, key))
    return fd

def root(path):
    fd = descend(None, "/", info(None, "/"))
    for part in path.split("/")[1:]:
        fd = descend(fd, part, info(fd, part))
    return fd

def candidate(base, path):
    parts = path.split("/")
    fd = base
    for i, part in enumerate(parts):
        try:
            s = info(fd, part)
        except FileNotFoundError:
            negatives.append((fd, part))
            return None
        need(not stat.S_ISLNK(s.st_mode), "LINK")
        if i + 1 == len(parts):
            need(stat.S_ISREG(s.st_mode) and s.st_nlink == 1 and s.st_ino > 0 and s.st_size >= 0, "NOT_SINGLE_SOURCE")
            return (fd, part, revision(s))
        fd = descend(fd, part, s)

def check_paths():
    for parent, part, fd, key in chain:
        need(identity(os.fstat(fd)) == key == identity(info(parent, part)), "CHANGED")
    for fd, part in negatives:
        try:
            info(fd, part)
        except FileNotFoundError:
            continue
        raise Stop("CHANGED")

def inspect():
    bases = [root(r) for r in roots]
    need(identity(os.fstat(bases[0]))[:2] != identity(os.fstat(bases[1]))[:2], "ROOT_ALIAS")
    selected = []
    for name in names:
        hits = []
        for r, base in enumerate(bases):
            for f, suffix in enumerate((".py", "/__init__.py")):
                pick = candidate(base, name.replace(".", "/") + suffix)
                if pick is not None:
                    hits.append((r, f, pick))
        need(len(hits) > 0, "MISSING")
        need(len(hits) == 1, "AMBIGUOUS")
        selected.append(hits[0])
    need(selected[1][1] == 1 and selected[1][0] == selected[2][0] == selected[3][0], "PARENT")
    need(len({pick[2][:2] for r, f, pick in selected}) == 4, "ALIAS")
    check_paths()
    results = []
    handles = []
    for r, f, (fd, part, rev) in selected:
        need(revision(info(fd, part)) == rev, "CHANGED")
        src = os.open(part, files, dir_fd=fd)
        held.append(src)
        need(revision(os.fstat(src)) == rev, "CHANGED")
        handles.append((fd, part, src, rev))
        left = rev[4]
        h = hashlib.sha256()
        while left:
            b = os.read(src, min(65536, left))
            need(bool(b), "SHORT")
            left -= len(b)
            h.update(b)
        need(not os.read(src, 1), "LONG")
        results.append([r, f, rev[4], h.hexdigest()])
    check_paths()
    for fd, part, src, rev in handles:
        need(revision(info(fd, part)) == rev == revision(os.fstat(src)), "CHANGED")
    return results

try:
    records = inspect()
    state, rc = "SOURCE_BYTES", 0
except Stop as exc:
    records, state, rc = None, str(exc), 1
except OSError:
    records, state, rc = None, "OS_ERROR", 1
except Exception:
    records, state, rc = None, "UNKNOWN", 1
finally:
    for fd in reversed(held):
        try:
            os.close(fd)
        except OSError:
            records, state, rc = None, "CLOSE", 1
reply = dict(origin="P06_29I_241_OUTER_118", state=state, records=records)
sys.stdout.buffer.write((json.dumps(reply,sort_keys=True,separators=(",",":"))+"\n").encode("ascii"))
sys.exit(rc)
'
