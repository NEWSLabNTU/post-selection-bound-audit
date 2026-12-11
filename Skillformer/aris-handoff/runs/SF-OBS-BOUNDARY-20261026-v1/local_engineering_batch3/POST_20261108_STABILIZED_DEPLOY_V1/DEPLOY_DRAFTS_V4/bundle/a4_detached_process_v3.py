"""Process identity, absolute budgets and immutable evidence for detached A4."""
from __future__ import annotations

import json
import ctypes
import errno
import os
import platform
import re
import select
import signal
import sys
import time
from functools import lru_cache
from pathlib import Path

MARKER = "SF_A4_TASK_MARKER"
MARKER_RE = re.compile(r"a4_[a-z0-9_]+:1:[0-9a-f]{32}")
PROTECTED_CMDLINE = b"unitraj_av2_v1"
EXCLUDED_FIELDS = ("pid", "comm", "ppid", "starttime")
PROC_CAP = 2 << 20
SWEEP_ROUNDS = 6
SWEEP_SECONDS = 0.5
WRITE_SECONDS = 1
EXIT_SECONDS = 0.5


def require(ok, message):
    if not ok:
        raise ValueError(message)


def before(deadline):
    if time.monotonic() >= deadline:
        raise TimeoutError("detached absolute deadline reached")


def times(origin, original, *, rounds=SWEEP_ROUNDS):
    hard = origin + original["remote_hard"]
    result = {"inner": origin + original["inner"], "child_hard": origin + original["inner"] + 20,
              "term": hard - 10, "kill": hard - 5, "hard": hard}
    require(result["inner"] < result["child_hard"] < result["term"] < result["kill"] < hard,
            "detached deadlines out of order")
    require(type(rounds) is int and rounds > 0
            and rounds * SWEEP_SECONDS + WRITE_SECONDS + EXIT_SECONDS < hard - result["kill"],
            "detached scan/write/exit budgets exceed hard deadline")
    return result


def supported():
    """Perform a harmless syscall probe before any task root is written."""
    fd = pidfd_open(os.getpid())
    try:
        pidfd_send_signal(fd, 0)
    finally:
        os.close(fd)


def native_pidfd():
    return (callable(getattr(os, "pidfd_open", None))
            and callable(getattr(signal, "pidfd_send_signal", None)))


@lru_cache(maxsize=1)
def libc_syscall():
    syscall = ctypes.CDLL(None, use_errno=True).syscall
    syscall.argtypes = (ctypes.c_long,)
    syscall.restype = ctypes.c_long
    return syscall


def pidfd_syscall(number, *args):
    require(sys.platform == "linux" and platform.machine() == "x86_64",
            "pidfd syscall fallback requires Linux x86_64")
    result = libc_syscall()(number, *args)
    if result == -1:
        code = ctypes.get_errno()
        error = ProcessLookupError if code == errno.ESRCH else OSError
        raise error(code, os.strerror(code))
    return result


def pidfd_open(pid):
    if native_pidfd():
        return os.pidfd_open(pid)
    return pidfd_syscall(434, ctypes.c_int(pid), ctypes.c_uint(0))


def pidfd_send_signal(fd, sig):
    if native_pidfd():
        signal.pidfd_send_signal(fd, sig)
    else:
        pidfd_syscall(424, ctypes.c_int(fd), ctypes.c_int(sig), ctypes.c_void_p(), ctypes.c_uint(0))


def subreaper():
    libc = ctypes.CDLL(None, use_errno=True)
    if libc.prctl(36, 1, 0, 0, 0) != 0:  # Linux PR_SET_CHILD_SUBREAPER
        number = ctypes.get_errno()
        raise OSError(number, os.strerror(number))


def reap_adopted(except_pid, deadline):
    path = Path("/proc/self/task") / str(os.getpid()) / "children"
    if time.monotonic() >= deadline:
        return
    for token in bounded_file(path, PROC_CAP, deadline).split():
        pid = int(token)
        if pid == except_pid:
            continue
        try:
            os.waitpid(pid, os.WNOHANG)
        except ChildProcessError:
            pass


def bounded_file(path, cap, deadline):
    before(deadline)
    with path.open("rb", buffering=0) as stream:
        raw = stream.read(cap + 1)
    before(deadline)
    require(len(raw) <= cap, "bounded file exceeds limit")
    return raw


def proc_stat(path, deadline):
    head, tail = bounded_file(path / "stat", 8192, deadline).rsplit(b")", 1)
    number, comm = head.split(b" (", 1)
    pid = int(number)
    require(pid == int(path.name), "proc stat pid differs")
    fields = tail.split()
    return {"pid": pid, "comm": comm.decode("utf-8", errors="backslashreplace"),
            "state": fields[0].decode("ascii"), "ppid": int(fields[1]),
            "session": int(fields[3]), "starttime": int(fields[19])}


def same_instance(first, second):
    return all(first[key] == second[key] for key in ("pid", "starttime"))


def owner(path, deadline):
    status = bounded_file(path / "status", 65536, deadline)
    match = re.search(rb"(?m)^Uid:\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)$", status)
    require(match is not None, "proc uid missing")
    return tuple(int(value) for value in match.groups())


def matches(env, selector):
    fields = env.split(b"\0")
    for key, value in selector.items():
        prefix = key.encode() + b"="
        if [field for field in fields if field.startswith(prefix)] != [prefix + value.encode()]:
            return False
    return True


def selector(marker=None, *, legacy_root=None):
    if marker is None:
        require(isinstance(legacy_root, str) and legacy_root.startswith("/"), "legacy task root missing")
        return {"HOME": legacy_root, "TMPDIR": legacy_root}
    require(legacy_root is None and MARKER_RE.fullmatch(marker), "task marker differs")
    return {MARKER: marker}


def scan(scope, deadline, *, proc=Path("/proc"), uid=None, session=None, task_session=None):
    """Return matches, uncertainty counts and only the stat identity of exclusions."""
    uid = os.getuid() if uid is None else uid
    rows, excluded, unreadable, unknown = [], [], 0, 0
    try:
        kernel = bounded_file(proc / "stat", PROC_CAP, deadline)
        boot = int(re.search(rb"(?m)^btime (\d+)$", kernel).group(1))
        ticks = os.sysconf("SC_CLK_TCK")
        for path in proc.iterdir():
            before(deadline)
            if not path.name.isdecimal():
                continue
            try:
                if uid not in owner(path, deadline)[:2]:
                    continue
                row = proc_stat(path, deadline)
                if session is not None and row["session"] != session:
                    continue
                try:
                    env = bounded_file(path / "environ", PROC_CAP, deadline)
                except TimeoutError:
                    raise
                except (OSError, ValueError):
                    env = None
                check = proc_stat(path, deadline)
                if not same_instance(row, check):
                    unknown += 1
                    continue
                if env is None:
                    if MARKER in scope:
                        unrelated = task_session is not None and check["session"] != task_session
                    else:
                        unrelated = not check["comm"].startswith("python")
                    if unrelated:
                        excluded.append({key: check[key] for key in EXCLUDED_FIELDS})
                    else:
                        unreadable += 1
                elif matches(env, scope):
                    started = boot + row["starttime"] / ticks
                    row.update(started_at_epoch=started, etime=max(0.0, time.time() - started))
                    rows.append(row)
                elif row["state"] == "Z":
                    # Zombies have empty environ. A same-session zombie cannot
                    # prove absence of a task instance until reaped.
                    if row["session"] in (session, task_session):
                        unknown += 1
            except TimeoutError:
                raise
            except (OSError, IndexError, ValueError):
                unknown += 1
    except (TimeoutError, OSError, AttributeError, ValueError):
        unknown += 1
    return {"matches": sorted(rows, key=lambda row: row["pid"]), "unreadable": unreadable, "unknown": unknown,
            "excluded": sorted(excluded, key=lambda row: row["pid"])}


def active(census, excepted=()):
    return [row for row in census["matches"] if not any(same_instance(row, skip) for skip in excepted)]


def clear(census, excepted=()):
    return not active(census, excepted) and census["unreadable"] == census["unknown"] == 0


def signal_bound(fd, row, scope, sig, deadline, *, proc=Path("/proc"), uid=None):
    try:
        uid = os.getuid() if uid is None else uid
        path = proc / str(row["pid"])
        current = proc_stat(path, deadline)
        if not same_instance(row, current) or uid not in owner(path, deadline)[:2]:
            return "UNVERIFIED"
        if not matches(bounded_file(path / "environ", PROC_CAP, deadline), scope):
            return "UNVERIFIED"
        require(same_instance(row, proc_stat(path, deadline)), "signal instance changed")
        cmdline = bounded_file(path / "cmdline", PROC_CAP, deadline)
        require(cmdline and PROTECTED_CMDLINE not in cmdline, "signal target command line is empty or protected")
        before(deadline)
        pidfd_send_signal(fd, sig)
        return "SENT"
    except ProcessLookupError:
        return "EXITED"
    except (OSError, IndexError, ValueError):
        return "UNVERIFIED"


def send(row, scope, sig, deadline):
    """Signal only the exact instance opened before the final identity checks."""
    try:
        before(deadline)
        fd = pidfd_open(row["pid"])
    except ProcessLookupError:
        return "EXITED"
    except OSError:
        return "UNVERIFIED"
    try:
        return signal_bound(fd, row, scope, sig, deadline)
    finally:
        os.close(fd)


def sweep(scope, deadline, excepted, *, session=None, task_session=None, reap=lambda: None):
    rows = []
    for _ in range(SWEEP_ROUNDS):
        now = time.monotonic()
        if now >= deadline:
            break
        slot = min(now + SWEEP_SECONDS, deadline)
        reap()
        census = scan(scope, slot, session=session, task_session=task_session)
        rows.append({"at_monotonic": now, "census": census, "signals": []})
        if clear(census, excepted):
            return True, rows
        for row in active(census, excepted):
            status = send(row, scope, signal.SIGKILL, slot)
            rows[-1]["signals"].append({"pid": row["pid"], "starttime": row["starttime"], "status": status})
        time.sleep(max(0.0, slot - time.monotonic()))
    return False, rows


def canonical(value):
    return (json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("ascii")


def atomic_file(path, raw, deadline):
    before(deadline)
    pending = path.with_name(path.name + ".pending")
    with pending.open("xb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    before(deadline)
    os.replace(pending, path)
    before(deadline)


def bounded_receipt(path, value, deadline, scope):
    """Keep filesystem I/O outside the watchdog's deadline-bearing process."""
    before(deadline)
    raw = canonical(value)
    pid = os.fork()
    if pid == 0:
        try:
            atomic_file(path, raw, deadline)
        except BaseException:
            os._exit(1)
        os._exit(0)
    fd = pidfd_open(pid)
    try:
        work_deadline = deadline - 0.1
        identity = proc_stat(Path("/proc") / str(pid), deadline)
        require(identity["ppid"] == os.getpid(), "receipt writer identity differs")
        poller = select.poll()
        poller.register(fd, select.POLLIN)
        if poller.poll(max(0, int((work_deadline - time.monotonic()) * 1000))):
            waited, status = os.waitpid(pid, os.WNOHANG)
            return waited == pid and status == 0 and time.monotonic() < deadline
        signal_bound(fd, identity, scope, signal.SIGKILL, deadline)
        poller.poll(max(0, int((deadline - time.monotonic()) * 1000)))
        os.waitpid(pid, os.WNOHANG)
        return False
    finally:
        os.close(fd)
