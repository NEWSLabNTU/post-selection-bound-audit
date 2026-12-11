nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader | head -2
echo "== swaps"; cat /proc/swaps
echo "== meminfo"; grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo
echo "== ulimit core/memlock"; ulimit -c; ulimit -l
echo "== core_pattern"; cat /proc/sys/kernel/core_pattern
echo "== df"; df -B1 /home /mnt/evo 2>/dev/null
echo "== nproc"; nproc
echo "== loadavg"; cat /proc/loadavg
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
nice -n 19 ionice -c2 -n7 $PY -I -c "
import ctypes, os, resource
libc = ctypes.CDLL(None, use_errno=True)
v = libc.syscall(252, 1, 0)
print('ioprio_get(252)', v, 'class', v >> 13, 'data', v & 0x1fff)
print('nice', os.getpriority(os.PRIO_PROCESS, 0))
print('core', resource.getrlimit(resource.RLIMIT_CORE), 'memlock', resource.getrlimit(resource.RLIMIT_MEMLOCK))
import platform; print(platform.machine(), platform.python_version())
PR_SET_DUMPABLE, PR_GET_DUMPABLE = 4, 3
print('dumpable before', libc.prctl(PR_GET_DUMPABLE, 0, 0, 0, 0))
print('set', libc.prctl(PR_SET_DUMPABLE, 0, 0, 0, 0), 'after', libc.prctl(PR_GET_DUMPABLE, 0, 0, 0, 0))
"
