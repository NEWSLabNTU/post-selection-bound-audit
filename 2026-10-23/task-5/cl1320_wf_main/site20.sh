nvidia-smi -i 0 --query-gpu=index,uuid,name,driver_version,memory.free --format=csv,noheader || exit 11
set -eu
date -Is
echo "expected GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f; required empty at release; snapshot only"
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv,noheader
echo "host $(hostname) $(id -un) $(id -u) expected newslab-server-241 thsxw 1000090"
test "$(hostname)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
cd /
umask 077
ulimit -c 0
p=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
pin=$(sha256sum "$p" | cut -d' ' -f1)
echo "production SHA $pin expected 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8"
test "$pin" = 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8
env -i HOME=/home/thsxw PATH=/usr/bin:/bin LC_ALL=C.UTF-8 CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 nice -n 19 "$p" -I -B - <<'PY'
from pathlib import Path
from importlib import metadata
import os,sys,resource
print("interpreter",sys.executable,sys.version_info[:3],"expected original 3.10.22")
try:
 d=metadata.distribution("scipy")
 print("scipy",d.version,"expected installed",d.locate_file("scipy/stats/__init__.py").is_file(),"expected True")
except metadata.PackageNotFoundError:print("scipy absent expected installed")
m=int(next(x.split()[1] for x in Path("/proc/meminfo").read_text().splitlines() if x.startswith("MemAvailable:")))*1024
home=Path("/home/thsxw")
s=os.statvfs(home)
print("home_available",s.f_bavail*s.f_frsize,s.f_favail,"expected >=10737418240 >=18000 for O at start")
print("MemAvailable",m,"expected observation for phase budgeting")
print("fd_soft",resource.getrlimit(resource.RLIMIT_NOFILE)[0],"entries_including_observer",len(os.listdir("/proc/self/fd")),"expected administrative snapshot")
root=Path("/sys/fs/cgroup")
for line in Path("/proc/self/cgroup").read_text().splitlines():
 if line.startswith("0::/") and ".." not in Path(line[3:]).parts:
  p=root/line[4:]
  while p.is_relative_to(root):
   if (p/"memory.max").is_file():
    print("memory_cgroup",*( (p/k).read_text().strip() for k in ("memory.current","memory.high","memory.max")),"expected current high max")
   p=p.parent
PY
date -Is
