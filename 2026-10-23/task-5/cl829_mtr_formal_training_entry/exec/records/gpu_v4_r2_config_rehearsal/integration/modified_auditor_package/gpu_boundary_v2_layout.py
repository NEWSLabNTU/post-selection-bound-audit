"""Prepare the exact namespace layout for a proposed attended 118 smoke."""

import os
import stat
from pathlib import PurePosixPath


TASK = '/home/thsxw/mtr_formal_118/scope_recovery_v2'
REPLICA = '/home/thsxw/labdrive_home/mtr_formal/scope_recovery_v2'
LEGACY = '/home/thsxw/mtr_formal_118/smoke_v1'
PYTHON = '/home/thsxw/cl820/cl823/venv/bin/python'
GPU_UUID = 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
GPU_PCI = '00000000:41:00.0'
DEVICES = {
    '/dev/null': ('standard null stream', 1, 3),
    '/dev/zero': ('standard zero stream', 1, 5),
    '/dev/random': ('standard random stream', 1, 8),
    '/dev/urandom': ('standard random stream', 1, 9),
    '/dev/nvidia1': ('assigned RTX 4090 compute device', 195, 1),
    '/dev/nvidiactl': ('NVIDIA driver-wide control channel', 195, 255),
    '/dev/nvidia-uvm': ('CUDA unified virtual memory', None, 0),
    '/dev/nvidia-uvm-tools': ('CUDA unified virtual memory tools', None, 1),
}
ENVIRONMENT = {
    name: TASK + '/isolation/' + directory
    for name, directory in (
        ('HOME', 'home'), ('TMPDIR', 'tmp'), ('TMP', 'tmp'), ('TEMP', 'tmp'),
        ('XDG_CACHE_HOME', 'cache'), ('XDG_CONFIG_HOME', 'config'), ('XDG_DATA_HOME', 'data'),
        ('MPLCONFIGDIR', 'matplotlib'), ('TORCH_HOME', 'torch'),
        ('TORCH_EXTENSIONS_DIR', 'extensions'), ('CUDA_CACHE_PATH', 'cuda'),
    )
}
READONLY_MOUNTS = ('/usr', '/lib', '/lib64', '/etc', '/sys',
                   '/home/thsxw/cl820', LEGACY, '/home/thsxw/labdrive_home')
TRACE_SET = ('%file,%process,%ipc,ioctl,write,writev,pwrite64,pwritev,pwritev2,close,close_range,dup,dup2,dup3,fcntl,unshare,'
             'fchmod,fchown,fsetxattr,fremovexattr,ftruncate,fallocate,'
             'sendfile,copy_file_range,splice,vmsplice,tee,prctl,mmap,mprotect')


def within(path, root):
    path, root = PurePosixPath(path), PurePosixPath(root)
    return path.is_absolute() and '..' not in path.parts and (path == root or root in path.parents)


def device_identity(path, info, uvm_major):
    use, major, minor = DEVICES[path]
    if major is None:
        major = uvm_major
    if not stat.S_ISCHR(info.st_mode) or (os.major(info.st_rdev), os.minor(info.st_rdev)) != (major, minor):
        raise ValueError('Device node is not the named character-device identity: ' + path)
    return {'path': path, 'major': major, 'minor': minor, 'purpose': use,
            'opening': 'read or read-write existing device; never create or truncate'}


def command(environment, config_sha, devices):
    if any(environment.get(name) != path for name, path in ENVIRONMENT.items()):
        raise ValueError('Effective startup paths differ')
    if environment.get('CUDA_VISIBLE_DEVICES') != GPU_UUID or set(devices) != set(DEVICES):
        raise ValueError('Device inventory or UUID differs')
    args = ['/usr/bin/bwrap', '--unshare-user', '--unshare-pid', '--unshare-ipc',
            '--unshare-net', '--die-with-parent', '--cap-drop', 'ALL', '--clearenv']
    for path in READONLY_MOUNTS:
        args += ['--ro-bind', path, path]
    args += ['--bind', TASK, TASK, '--bind', REPLICA, REPLICA,
             '--proc', '/proc', '--remount-ro', '/proc',
             '--tmpfs', '/dev', '--bind', TASK + '/private_shm', '/dev/shm']
    for path in sorted(devices):
        args += ['--dev-bind', path, path]
    args += ['--remount-ro', '/dev', '--remount-ro', '/', '--chdir', TASK]
    for name, value in sorted(environment.items()):
        args += ['--setenv', name, value]
    return args + ['--', '/usr/bin/strace', '--kill-on-exit', '-f', '-ttt', '-yy', '-s', '4096',
                   '-e', 'trace=' + TRACE_SET, '-o', TASK + '/control/trace.txt',
                   PYTHON, '-I', '-S', '-B', TASK + '/code/gpu_boundary_v2_probe.py', config_sha]
