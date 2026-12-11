nvidia-smi -i 1 --query-gpu=index,pci.bus_id,uuid,memory.used,memory.total --format=csv,noheader,nounits || exit 3
export LC_ALL=C
date -Iseconds
hostname
id -un
id -u
[ "$(hostname)" = newslab-server-241 ] && [ "$(id -un)" = thsxw ] && [ "$(id -u)" = 1000090 ] || { echo 'STOP target identity'; exit 3; }
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
H=/home/thsxw/cl417_exposure
[ -x "$P" ] && [ -d "$H" ] && [ ! -L "$H" ] && [ "$(stat -c %u "$H")" = 1000090 ] || { echo 'STOP interpreter or parent identity'; exit 3; }
for p in "$H/ab_cpu_preflight_241_r2" "$H/ab_shadow" "$H/ctl/watch5/watch.pid" "$H/mx_r3/code"; do
  if [ -e "$p" ] || [ -L "$p" ]; then
    stat -c 'EXISTS %n uid=%u type=%F' "$p"
  else
    printf 'ABSENT %s\n' "$p"
  fi
done
df -B1 --output=source,avail,target "$H"
findmnt -n -o FSTYPE,TARGET -T "$H"
for name in pid mnt net user; do printf 'PARENT_NS %s ' "$name"; readlink "/proc/self/ns/$name"; done
printf 'PARENT_CGROUP '; cat /proc/self/cgroup
if command -v unshare >/dev/null; then
  unshare --user --map-current-user --mount --net --pid --fork --mount-proc /bin/sh -c '
    printf "ISOLATED_PID %s UID " "$$"; id -u
    for name in pid mnt net user; do printf "CHILD_NS %s " "$name"; readlink "/proc/self/ns/$name"; done
    printf "CHILD_CGROUP "; cat /proc/self/cgroup
    findmnt -n -o FSTYPE,TARGET -T /home/thsxw/cl417_exposure
  '
  printf 'ISOLATION_RC %s\n' "$?"
else
  printf 'ISOLATION_UNAVAILABLE unshare\n'
fi
"$P" -I -B -S - <<'PY'
import hashlib
import json
import os
import subprocess
import sys
import sysconfig
from pathlib import Path

bindings = {
 "__editable__.metadrive_simulator-0.4.3.pth": "86a1330a188f0fd6b2e5dcbd22cf89f5ce51de77e8cbdcdeda20bed3f0079b97",
 "__editable__.scenarionet-0.0.1.pth": "95ac7af33b6c43de554f70b98cc78a02294eb8fdc58b6ddd542243b02e4cd138",
 "_cuda_bindings_redirector.pth": "28d86507e791da835cf8b9dd21fe98b579b77b3ca27e3ad27bae6239bc94f769",
 "distutils-precedence.pth": "2638ce9e2500e572a5e0de7faed6661eb569d1b696fcba07b0dd223da5f5d224",
}
purelib = Path(sysconfig.get_path("purelib"))
print("INTERPRETER " + json.dumps({"path":sys.executable,"version":sys.version.split()[0],"purelib":str(purelib)}))
found = sorted(n for n in os.listdir(purelib) if n.endswith(".pth"))
print("PTH_SET " + json.dumps({"observed":found,"expected":sorted(bindings)}))
for name, want in bindings.items():
    path = purelib / name
    try:
        raw = path.read_bytes()
    except OSError as exc:
        print("PTH " + json.dumps({"path":str(path),"error":str(exc),"expected":want}))
        continue
    got = hashlib.sha256(raw).hexdigest()
    print("PTH " + json.dumps({"path":str(path),"observed":got,"expected":want,
                               "lines":raw.decode().splitlines() if got == want else []}))
proc = subprocess.run(["nvidia-smi","-i","1","--query-compute-apps=pid,gpu_uuid","--format=csv,noheader,nounits"],
                      capture_output=True, text=True, timeout=15)
print("GPU_VISIBILITY_RC " + str(proc.returncode))
for line in proc.stdout.splitlines()[:128]:
    pid, _, uuid = line.partition(",")
    if pid.strip().isdigit():
        try:
            uid = (Path("/proc") / pid.strip()).stat().st_uid
        except OSError:
            uid = None
        print("GPU_PID_OWNER " + json.dumps({"pid":int(pid),"uuid":uuid.strip(),"uid_visible":uid is not None,"own":uid == os.getuid()}))
PY
