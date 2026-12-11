"""Execution boundary before any access (supplement 02 finding 10; spec 41 item 5, 437-439, 503; W:130; Z:7-11).

`establish` runs first in every seed and joint process. It makes the process non-dumpable with a zero core limit,
refuses an active swap device (protected RAM must not spill), requires the single low-priority CPU worker (one numerical
thread, no visible GPU, niceness 19, lowest best-effort or idle I/O class), confines temporary files and import caches
to the task-owned root, and checks free disk (>= 70 GB kept on /mnt/evo, W:130) and available RAM against the configured
budget. Any failure stops before the provider exists. The returned record holds booleans only.
"""
import ctypes
import os
import resource
import sys
import tempfile

from .common import Stop

PR_SET_DUMPABLE, PR_GET_DUMPABLE = 4, 3
SYS_IOPRIO_GET = 252                       # x86_64
EVO, EVO_RESERVE = '/mnt/evo', 70 * 10 ** 9
THREAD_VARS = ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS')


def _inside(path, root):
    p, r = os.path.realpath(path), os.path.realpath(root)
    return p == r or p.startswith(r.rstrip(os.sep) + os.sep)


def _free(path):
    st = os.statvfs(path)
    return st.f_bavail * st.f_frsize


def reserve_for(root):
    """Bytes that must stay free on root's filesystem: 70 GB when it is /mnt/evo (W:130), else 1 GB."""
    try:
        if os.path.isdir(EVO) and os.stat(EVO).st_dev == os.stat(root).st_dev:
            return EVO_RESERVE
    except OSError:
        pass
    return 10 ** 9


def mem_available():
    with open('/proc/meminfo', encoding='ascii') as f:
        for line in f:
            if line.startswith('MemAvailable:'):
                return int(line.split()[1]) * 1024
    raise Stop('environment', 'meminfo')


def swap_active():
    with open('/proc/swaps', encoding='ascii') as f:
        return len([x for x in f.read().splitlines()[1:] if x.strip()]) > 0


def establish(cfg, root):
    if not sys.platform.startswith('linux'):
        raise Stop('environment', 'linux host required')
    libc = ctypes.CDLL(None, use_errno=True)
    # crash dumps: zero core limit (soft and hard) and a non-dumpable process
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    if libc.prctl(PR_SET_DUMPABLE, 0, 0, 0, 0) != 0 or libc.prctl(PR_GET_DUMPABLE, 0, 0, 0, 0) != 0:
        raise Stop('environment', 'process could not be made non-dumpable')
    if swap_active():
        raise Stop('environment', 'active swap device')
    # single low-priority CPU worker
    if any(os.environ.get(v) != '1' for v in THREAD_VARS):
        raise Stop('environment', 'numerical thread limit')
    if os.environ.get('CUDA_VISIBLE_DEVICES', None) != '':
        raise Stop('environment', 'GPU visible')
    if os.getpriority(os.PRIO_PROCESS, 0) < 19:
        raise Stop('environment', 'process priority')
    io = libc.syscall(SYS_IOPRIO_GET, 1, 0)
    if io < 0 or not ((io >> 13) == 3 or ((io >> 13) == 2 and (io & 0x1fff) == 7)):
        raise Stop('environment', 'I/O priority')
    if int(cfg.get('workers', 1)) != 1:
        raise Stop('environment', 'worker limit')
    # confinement of output, temporary files and import caches
    task_root = cfg.get('task_root')
    if not isinstance(task_root, str) or not os.path.isabs(task_root) or not _inside(root, task_root):
        raise Stop('environment', 'run root outside the task-owned root')
    tmp = os.environ.get('TMPDIR')
    if not tmp or not _inside(tmp, task_root) or not os.path.isdir(tmp):
        raise Stop('environment', 'temporary directory outside the task-owned root')
    tempfile.tempdir = None
    if not _inside(tempfile.gettempdir(), task_root):
        raise Stop('environment', 'temporary directory outside the task-owned root')
    if not sys.dont_write_bytecode or os.environ.get('PYTHONDONTWRITEBYTECODE') != '1':
        raise Stop('environment', 'import cache writes enabled')
    # capacity
    budget = cfg.get('budget') or {}
    disk, ram = budget.get('disk_bytes'), budget.get('ram_bytes')
    if not isinstance(disk, int) or not isinstance(ram, int) or disk <= 0 or ram <= 0:
        raise Stop('environment', 'resource budget absent')
    if _free(root) - disk < reserve_for(root):
        raise Stop('capacity', 'free disk below budget')
    if os.path.isdir(EVO) and _free(EVO) < EVO_RESERVE:
        raise Stop('capacity', 'free space on /mnt/evo below 70 GB')
    if mem_available() < ram:
        raise Stop('capacity', 'available RAM below budget')
    return {'non_dumpable': True, 'core_limit_zero': True, 'swap_inactive': True, 'single_cpu_worker': True,
            'low_priority': True, 'confined': True, 'capacity_ok': True}
