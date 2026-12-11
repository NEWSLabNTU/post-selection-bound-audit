import json
import os
import pwd
import shutil
import socket
import stat
import subprocess
from datetime import datetime
from pathlib import Path


HOME = Path("/home/thsxw/labdrive_home")
TARGET = HOME / "cl815_readtest"
MOUNTS = {
    str(HOME): "thsxw@140.112.28.100:/home",
    "/home/thsxw/labdrive_lab": "thsxw@140.112.28.100:/lab",
    "/home/thsxw/labdrive": "thsxw@140.112.28.100:/",
}


def record(event, **values):
    print(json.dumps({"event": event, "time": datetime.now().astimezone().isoformat(), **values}), flush=True)


def check(name, observed, expected):
    record("check", name=name, observed=observed, expected=expected, match=observed == expected)
    if observed != expected:
        raise RuntimeError(name)


record("system", os_release=os.uname().release, nodename=os.uname().nodename)
check("hostname", socket.gethostname(), "newslab-118-server")
account = pwd.getpwuid(os.geteuid())
check("account", account.pw_name, "thsxw")
matches = {}
for fields in (line.split() for line in Path("/proc/mounts").read_text().splitlines()):
    if fields[1] in MOUNTS:
        matches.setdefault(fields[1], []).append(fields)
for mountpoint, source in MOUNTS.items():
    observed = matches.get(mountpoint, [])
    check(f"{mountpoint} source and FS", [[row[0], row[2]] for row in observed], [[source, "fuse.sshfs"]])
    record("mount", fields=observed[0])
    check(f"{mountpoint} FUSE owner", f"user_id={account.pw_uid}" in observed[0][3].split(","), True)

check("home mount type and traverse/write", HOME.is_dir() and not HOME.is_symlink() and os.access(HOME, os.W_OK | os.X_OK), True)
space = os.statvfs(HOME)
available = space.f_bavail * space.f_frsize
record("capacity", path=str(HOME), total_bytes=space.f_blocks * space.f_frsize,
       available_bytes=available, minimum_bytes=2**40, planned_test_bytes=32 * 2**30)
check("free space at least 1 TiB", available >= 2**40, True)
check("exclusive target path absent", os.path.lexists(TARGET), False)
check("eno1 receive byte counter", Path("/sys/class/net/eno1/statistics/rx_bytes").is_file(), True)
check("O_DIRECT and preadv", hasattr(os, "O_DIRECT") and hasattr(os, "preadv"), True)
check("ping executable", shutil.which("ping") is not None, True)

processes = subprocess.run(["ps", "-u", account.pw_name, "-o", "pid=,ppid=,comm="], capture_output=True, text=True, check=True)
for pid, ppid, name in (line.split() for line in processes.stdout.splitlines() if line.strip()):
    if name != "sshfs":
        continue
    try:
        args = Path(f"/proc/{pid}/cmdline").read_bytes().split(b"\0")
    except FileNotFoundError:
        continue
    mounted = [path for path in MOUNTS if os.fsencode(path) in args]
    if mounted:
        record("sshfs_process", pid=int(pid), ppid=int(ppid), mounted=mounted)
record("preflight_complete", result="PASS", nas_host_fingerprint_source="dispatch owner observation, no direct NAS SSH")
