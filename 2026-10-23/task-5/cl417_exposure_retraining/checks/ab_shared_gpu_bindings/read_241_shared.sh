nvidia-smi -i 1 --query-gpu=index,pci.bus_id,uuid,memory.used,memory.total,driver_version --format=csv,noheader,nounits || exit 3
export LC_ALL=C
date -Iseconds
hostname
id -un
id -u
nvidia-smi -i 1
nvidia-smi -i 1 --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
for p in /home/thsxw /home/thsxw/cl417_exposure /home/thsxw/cl417_exposure/ab_shadow; do
  if [ -d "$p" ]; then
    stat -c 'OUTPUT path=%n device=%d uid=%u mode=%a' "$p"
    df -B1 --output=source,avail,target "$p"
    findmnt -n -o FSTYPE,TARGET -T "$p"
  else
    printf 'OUTPUT_MISSING %s\n' "$p"
  fi
done
printf 'KERNEL '
uname -sr
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$P" -I -B -S - <<'PY'
import base64
import hashlib
import importlib.metadata
import json
import os
import stat
import subprocess
import sys
import sysconfig
from pathlib import Path

source = Path("/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch")
expected = {
    "unitraj/datasets/types.py": "ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850",
    "unitraj/utils/visualization.py": "55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80",
    "unitraj/configs/config.yaml": "d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b",
    "unitraj/configs/method/autobot.yaml": "df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82",
}
purelib = Path(sysconfig.get_path("purelib"))
print("STACK " + json.dumps({"python": sys.version.split()[0], "purelib": str(purelib),
                           "metadata_only": True}))
for name in ("h5py", "numpy", "torch", "pytorch-lightning", "lightning", "lightning-fabric",
             "omegaconf", "metadrive-simulator", "scenarionet"):
    distributions = list(importlib.metadata.Distribution.discover(name=name, path=[str(purelib)]))
    print("DIST " + json.dumps({"name": name, "versions": [d.version for d in distributions]}))

for relative, wanted in expected.items():
    path = source / relative
    row = {"path": str(path), "expected": wanted}
    try:
        if path.resolve(strict=True) != path:
            raise ValueError("path alias")
        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as f:
            info = os.fstat(f.fileno())
            if not stat.S_ISREG(info.st_mode) or info.st_size > 131072:
                raise ValueError("type or byte limit")
            raw = f.read(131073)
            later = os.fstat(f.fileno())
        if len(raw) != info.st_size or (info.st_size, info.st_mtime_ns) != (later.st_size, later.st_mtime_ns):
            raise ValueError("source changed during read")
        observed = hashlib.sha256(raw).hexdigest()
        row.update(bytes=len(raw), observed=observed, status="MATCH" if observed == wanted else "MISMATCH")
        if observed == wanted:
            row["base64"] = base64.b64encode(raw).decode()
    except (OSError, ValueError) as exc:
        row.update(status="PENDING", error=str(exc))
    print("SOURCE " + json.dumps(row, sort_keys=True))

p = subprocess.run(["nvidia-smi", "-i", "1", "--query-compute-apps=pid,gpu_uuid",
                    "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=15)
print("GPU_PID_QUERY_RC " + str(p.returncode))
for line in p.stdout.splitlines()[:128]:
    pid, _, uuid = line.partition(",")
    if not pid.strip().isdigit():
        continue
    try:
        uid = (Path("/proc") / pid.strip()).stat().st_uid
    except OSError:
        uid = None
    print("GPU_PID " + json.dumps({"pid": int(pid), "uuid": uuid.strip(),
                                   "uid": uid, "own": uid == os.getuid() if uid is not None else None}))
for name in ("pid", "mnt", "net"):
    print("NS " + name + " " + os.readlink("/proc/self/ns/" + name))
print("CGROUP " + Path("/proc/self/cgroup").read_text(encoding="ascii").strip())
PY
