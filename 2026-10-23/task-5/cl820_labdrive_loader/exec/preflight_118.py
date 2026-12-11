import importlib.util
import json
import os
import pwd
import shutil
import socket
import sys
from datetime import datetime
from pathlib import Path


HOME_MOUNT = Path("/home/thsxw/labdrive_home")
SOURCE = "thsxw@140.112.28.100:/home"
LOCAL = Path("/home/thsxw/cl820")
NAS = HOME_MOUNT / "cl820_sample1024"


def record(event, **data):
    print(json.dumps({"event": event, "time": datetime.now().astimezone().isoformat(), **data}, separators=(",", ":")), flush=True)


def check(name, observed, expected):
    record("check", name=name, observed=observed, expected=expected, match=observed == expected)
    if observed != expected:
        raise ValueError(name)


def free(path):
    stat = os.statvfs(path)
    return stat.f_bavail * stat.f_frsize


check("hostname", socket.gethostname(), "newslab-118-server")
check("account", pwd.getpwuid(os.geteuid()).pw_name, "thsxw")
check("CUDA visibility", os.environ.get("CUDA_VISIBLE_DEVICES"), "")
matches = [line.split() for line in Path("/proc/mounts").read_text().splitlines() if line.split()[1] == str(HOME_MOUNT)]
check("owned SSHFS mount identity", [[m[0], m[2]] for m in matches], [[SOURCE, "fuse.sshfs"]])
check("owned SSHFS UID", f"user_id={os.geteuid()}" in matches[0][3].split(","), True)
record("mount", fields=matches[0])
check("owned SSHFS access", os.access(HOME_MOUNT, os.R_OK | os.W_OK | os.X_OK), True)
for target in (LOCAL, NAS):
    try:
        target.lstat()
    except FileNotFoundError:
        exists = False
    else:
        exists = True
    check(f"exclusive target absent {target}", exists, False)
capacities = {
    "local_available": free(LOCAL.parent), "lab_available": free(HOME_MOUNT), "shm_available": free("/dev/shm"),
}
record("capacity", availability_bytes=capacities, cap_local_written_bytes=15 * 2**30)
check("local capacity at least dispatch cap", capacities["local_available"] >= 15 * 2**30, True)
check("lab capacity for original subset", capacities["lab_available"] >= 427007604, True)
reference_bytes_per_row = 1_957_464
loader_shm_budget = 2 * 2 * 64 * 8 * 2 * reference_bytes_per_row
record("two_loader_budget", shm_bytes=loader_shm_budget, available_bytes=capacities["shm_available"])
check("SHM reference budget feasible", capacities["shm_available"] >= loader_shm_budget, True)
check("eno1 byte counter", Path("/sys/class/net/eno1/statistics/rx_bytes").is_file(), True)
record("runtime", python=sys.version, prefix=sys.prefix, kernel=os.uname().release,
       tools={name: shutil.which(name) for name in ("python3", "pip3", "curl", "fincore", "strace")},
       modules={name: importlib.util.find_spec(name) is not None for name in ("venv", "ensurepip", "pip")})
record("preflight_complete", status="PASS")
