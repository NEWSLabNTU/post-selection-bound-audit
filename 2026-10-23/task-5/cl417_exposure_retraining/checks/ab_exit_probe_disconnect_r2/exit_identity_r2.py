"""Separate process ownership from evidence that a specific birth has disappeared."""
import os
import re
from pathlib import Path


PROC = Path("/proc")
PID_VIEW = re.compile(r"pid:\[\d+\]\Z")


def boot_id():
    return (PROC / "sys/kernel/random/boot_id").read_text(encoding="ascii").strip()


def host_view():
    view = (PROC / "self/ns/pid").readlink().as_posix()
    mounts = (PROC / "self/mountinfo").read_text(encoding="utf-8").splitlines()
    matching = [row.split(" - ", 1) for row in mounts if row.split()[4] == "/proc"]
    visible = False
    if len(matching) == 1:
        left, right = matching[0]
        fs_type, _, super_options = right.split()
        options = left.split()[5].split(",") + super_options.split(",")
        visible = (fs_type == "proc" and left.split()[3] == "/" and os.readlink(PROC / "self") == str(os.getpid())
                   and all(option in {"hidepid=0", "hidepid=off"}
                           for option in options if option.startswith("hidepid=")))
    return {"boot_id": boot_id(), "pid_view": view, "unfiltered_proc": visible and PID_VIEW.fullmatch(view) is not None}


def dir_stamp(pid):
    info = (PROC / str(pid)).stat()
    return info.st_dev, info.st_ino


def task_stat(pid):
    raw = (PROC / str(pid) / "stat").read_text(encoding="ascii")
    prefix, tail = raw.rsplit(") ", 1)
    number = int(prefix.split(" ", 1)[0])
    fields = tail.split()
    return number, int(fields[19]), int(fields[1]), int(fields[2]), int(fields[3]), fields[0]


def same_owner(original, observed):
    """A more restrictive predicate for actively claiming this exact substitute."""
    keys = ("pid", "ticks", "uid", "pidns", "boot_id", "argv", "nspid", "parent", "sid")
    return all(key in original and key in observed and original[key] == observed[key] for key in keys)


def visible_dir(pid, stat_dir):
    try:
        return stat_dir(pid)
    except FileNotFoundError:
        # Absence of the PID directory is distinct from absence of any child field.
        return None


def inspect_exit(original, expected_view, *, read_view=host_view, stat_dir=dir_stamp, read_stat=task_stat):
    """Return positive exit evidence only from a stable, same-boot host /proc view."""
    pid = original["pid"]
    result = {"pid": pid, "expected_ticks": original["ticks"], "state": "UNKNOWN"}
    try:
        if type(pid) is not int or pid <= 1 or type(original["ticks"]) is not int or original["ticks"] <= 0:
            return {**result, "reason": "unbound original birth identity"}
        before = read_view()
        result["view"] = before
        if (before != expected_view or original["boot_id"] != before["boot_id"]
                or before.get("unfiltered_proc") is not True):
            return {**result, "reason": "unbound boot or PID view"}
        first_dir = visible_dir(pid, stat_dir)
        if first_dir is None:
            second_dir = visible_dir(pid, stat_dir)
            if second_dir is None and read_view() == before:
                return {**result, "state": "gone", "pid_directory_observations": [None, None]}
            return {**result, "reason": "PID directory or view changed"}
        first = read_stat(pid)
        middle_dir = visible_dir(pid, stat_dir)
        last = read_stat(pid)
        final_dir = visible_dir(pid, stat_dir)
        end = read_view()
        result["observed_ticks"] = [first[1], last[1]]
        if first_dir != middle_dir or middle_dir != final_dir or end != before:
            return {**result, "reason": "PID directory or view changed"}
        if first[0] != pid or last[0] != pid or first[1] != last[1]:
            return {**result, "reason": "unstable PID birth sample"}
        state = "original_still_present" if first[1] == original["ticks"] else "pid_reused"
        return {**result, "state": state, "pid_directory_stamp": first_dir,
                "task_state": last[5]}
    except (OSError, ValueError, IndexError, TypeError) as exc:
        return {**result, "reason": type(exc).__name__}
