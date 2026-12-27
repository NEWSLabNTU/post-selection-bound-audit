# Research 11, 241, READ-ONLY survey for the DenseTNT K6 new number. Creates nothing, starts nothing,
# stops nothing. Names and sizes only inside the a02 root and the journal folder; no record is opened.
set -u
date '+%Y-%m-%d %H:%M:%S %z'
hostname
id -un
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "== interpreter"
readlink -f $PY
sha256sum "$(readlink -f $PY)"
/usr/bin/python3 --version
echo "== compiler and C library"
gcc --version | head -1
ldd --version | head -1
ls -l /usr/lib/x86_64-linux-gnu/libgomp.so.1*
echo "== cpu"
grep -m1 'model name' /proc/cpuinfo
nproc
grep -m1 -o -w avx2 /proc/cpuinfo
grep -m1 -o -w avx512f /proc/cpuinfo
grep -m1 -o -w fma /proc/cpuinfo
echo "== memory"
grep -E 'MemTotal|MemAvailable|SwapTotal' /proc/meminfo
cat /proc/sys/vm/overcommit_memory
cat /proc/self/cgroup
echo "== load"
uptime
ps -eo pid,user,pcpu,pmem,rss,etime,comm --sort=-pcpu | head -12
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
df -B1 --output=avail,target /home | tail -1
echo "== womd_recv_v1"
ls -la /home/thsxw/womd_recv_v1/
echo "== a02 root (names)"
ls -la /home/thsxw/womd_recv_v1/DenseTNT_CL1324_E9_a02/
echo "== a02 restricted (names, first 12, count)"
ls /home/thsxw/womd_recv_v1/DenseTNT_CL1324_E9_a02/restricted | head -12
ls /home/thsxw/womd_recv_v1/DenseTNT_CL1324_E9_a02/restricted | wc -l
echo "== journal folder (mode, names)"
stat -c '%a %U %n' /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB
ls /home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB | head -120
echo "== tmux servers of this account"
tmux ls 2>&1 | head -20
echo "== own folders"
ls -d /home/thsxw/k11* 2>&1
echo "== numeric environment under the a02 interpreter"
CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 $PY -IB - <<'PY'
import sys, os, hashlib, sysconfig
from pathlib import Path
print('python', sys.version.replace('\n', ' '))
print('soabi', sysconfig.get_config_var('SOABI'))
import numpy
p = Path(numpy.__file__).resolve()
print('numpy', numpy.__version__, hashlib.sha256(p.read_bytes()).hexdigest())
print('numpy core', hashlib.sha256((p.parent / '_core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so').read_bytes()).hexdigest())
import torch
print('torch', torch.__version__)
print('affinity', len(os.sched_getaffinity(0)), sorted(os.sched_getaffinity(0))[:4], sorted(os.sched_getaffinity(0))[-2:])
PY
date '+%Y-%m-%d %H:%M:%S %z'
