nvidia-smi --help >/dev/null 2>&1 || exit $?
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -IBS -X utf8 -c '
import json, os, stat, sys

plan = (
    ("home", ["home","thsxw","cl829_mtr_scoring"], ["dev0607_26"], (2065, 45482299)),
    ("evo", ["mnt","evo","thsxw"], ["cl829_mtr_scoring","dev0607_26"], (66308, 68681729)),
    ("control", ["home","thsxw","cl829_mtr_scoring","site_20261225"], ["dev0607_control","01_s06_f3"], (2065, 45501673)),
)
flags = os.O_PATH | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
held, links, bases, verified = [], [], {}, {}
phase, role, level, made = "identity", "", 0, 0

class Stop(Exception):
    pass

def need(ok, reason):
    if not ok:
        raise Stop(reason)

def stamp(s):
    return (s.st_dev, s.st_ino, s.st_uid, s.st_mode)

def at(parent, name):
    return os.stat(name, dir_fd=parent, follow_symlinks=False)

def pin(parent, name):
    before = at(parent, name)
    need(stat.S_ISDIR(before.st_mode), "NOT_DIRECTORY")
    fd = os.open(name, flags, dir_fd=parent)
    held.append(fd)
    value = stamp(os.fstat(fd))
    need(value == stamp(before) == stamp(at(parent, name)), "CHANGED")
    links.append((parent, name, fd, value))
    return fd, value

def writable(fd):
    need(os.access(".", os.W_OK | os.X_OK, dir_fd=fd, effective_ids=True), "ACCESS")

def missing(fd, name):
    try:
        at(fd, name)
    except FileNotFoundError:
        return
    raise Stop("EXISTS")

def stable():
    for parent, name, fd, saved in links:
        need(stamp(at(parent, name)) == stamp(os.fstat(fd)) == saved, "CHANGED")
    for fd in bases.values():
        writable(fd)

try:
    uid = os.geteuid()
    need(uid == os.getuid() != 0 and os.getgid() == os.getegid(), "IDENTITY")
    need(os.environ.get("USER") == "thsxw", "ACCOUNT")
    need(plan[0][3][0] == plan[2][3][0] != plan[1][3][0], "VOLUME")
    os.umask(0o077)
    phase = "preflight"
    for role, path, tail, anchor in plan:
        fd, value = pin(None, "/")
        for name in path:
            fd, value = pin(fd, name)
        need(value[:2] == anchor, "ANCHOR")
        need(value[2] == uid, "OWNER")
        need(not value[3] & stat.S_ISGID, "INHERIT")
        writable(fd)
        missing(fd, tail[0])
        bases[role] = fd
    stable()
    for role, path, tail, anchor in plan:
        missing(bases[role], tail[0])
    for role, path, tail, anchor in plan:
        fd = bases[role]
        for level, name in enumerate(tail, 1):
            phase = "before"
            stable()
            writable(fd)
            missing(fd, name)
            phase = "mkdir"
            os.mkdir(name, 0o700, dir_fd=fd)
            made += 1
            phase = "verify"
            fd, value = pin(fd, name)
            need(value[0] == anchor[0] and value[1] > 0, "VOLUME")
            need(value[2] == uid and stat.S_IMODE(value[3]) == 0o700, "PRIVATE")
            need(value[:2] not in verified.values() and all(value[:2] != p[3] for p in plan), "ALIAS")
            writable(fd)
            verified[role + str(level)] = value[:2]
    phase = "final"
    stable()
    need(made == len(verified) == 5, "COUNT")
    state, code = "CREATED", 0
except Stop as exc:
    state, code = str(exc), 1
except FileExistsError:
    state, code = "CONFLICT", 1
except OSError as exc:
    state, code = "OS_" + str(exc.errno), 1
except Exception:
    state, code = "UNKNOWN", 1
finally:
    for fd in reversed(held):
        try:
            os.close(fd)
        except OSError:
            state, code = "CLOSE", 1
frame = dict(origin="P06_29I_241_DIRS_118", state=state, phase=phase, role=role, level=level,
             made=made, verified=verified)
sys.stdout.buffer.write((json.dumps(frame,sort_keys=True,separators=(",",":"))+"\n").encode("ascii"))
sys.exit(code)
'
