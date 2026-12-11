#!/bin/sh
set -eu
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free,memory.total --format=csv,noheader,nounits -i 1
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
date -Is
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B -S - <<'PY'
import base64
import hashlib
import json
import os
import stat
from pathlib import Path

SOURCE = Path("/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch")
FILES = {
    "unitraj/models/autobot/autobot.py": "ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431",
    "unitraj/models/base_model/base_model.py": "86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65",
}
H = Path("/home/thsxw/cl417_exposure")


def emit(stage, **fields):
    print(json.dumps({"stage": stage, **fields}, sort_keys=True), flush=True)


def owned_source(relative, expected):
    path = SOURCE / relative
    try:
        if path.resolve(strict=True) != path:
            emit("candidate_source", path=str(path), status="noncanonical path")
            return
        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW), "rb") as stream:
            info = os.fstat(stream.fileno())
            if not stat.S_ISREG(info.st_mode) or not 0 < info.st_size <= 131072:
                emit("candidate_source", path=str(path), status="unexpected file type or size", size=info.st_size)
                return
            raw = stream.read(info.st_size + 1)
        actual = hashlib.sha256(raw).hexdigest()
        emit("candidate_source", path=str(path), relative=relative, expected=expected, observed=actual,
             bytes=len(raw), uid=info.st_uid, match=actual == expected,
             source_base64=base64.b64encode(raw).decode() if actual == expected else None)
    except OSError as exc:
        emit("candidate_source", path=str(path), errno=exc.errno, reason=exc.strerror)


def state(path):
    try:
        info = path.lstat()
        return {"mode": stat.filemode(info.st_mode), "uid": info.st_uid, "gid": info.st_gid,
                "real": str(path.resolve()), "user_can_write": os.access(path, os.W_OK),
                "mount_readonly": bool(os.statvfs(path).f_flag & os.ST_RDONLY)}
    except OSError as exc:
        return {"errno": exc.errno, "reason": exc.strerror}


def isolation():
    line = Path("/proc/self/cgroup").read_text().strip()
    prefix = Path("/sys/fs/cgroup/user.slice/user-1000090.slice")
    if line.startswith("0::/user.slice/user-1000090.slice/"):
        leaf = Path("/sys/fs/cgroup") / line.split("::", 1)[1].lstrip("/")
        paths = [prefix, prefix / "cgroup.procs", prefix / "cgroup.subtree_control",
                 leaf, leaf / "cgroup.procs", leaf / "cgroup.subtree_control"]
    else:
        paths = [prefix, prefix / "cgroup.procs", prefix / "cgroup.subtree_control"]
    emit("cgroup_permissions", current=line,
         paths={str(path): state(path) for path in paths})
    try:
        fd = os.pidfd_open(os.getpid())
        os.close(fd)
        emit("pidfd", own_readonly_open=True, signal_api=hasattr(__import__("signal"), "pidfd_send_signal"))
    except (AttributeError, OSError) as exc:
        emit("pidfd", own_readonly_open=False, reason=str(exc))
    emit("shadow_parent", path=str(H / "ab_shadow"), current=state(H / "ab_shadow"), account_parent=state(H))
    emit("native_cpu_root", path=str(H / "ab_cpu_retest_241_r2"), current=state(H / "ab_cpu_retest_241_r2"))


isolation()
for relative, expected in FILES.items():
    owned_source(relative, expected)
PY
