"""Candidate Linux-only outer guard. Standard library; invoke with -I -S -B.

No GPU/library import occurs here. Landlock ABI >= 3 is mandatory, not a fallback.
The guard protects handled regular-file/namespace operations, not all metadata,
device IOCTLs or IPC. The separately bound trace checker retains those limits.
"""

import ctypes
import hashlib
import json
import os
import platform
import stat
import subprocess
import sys
from pathlib import Path, PurePosixPath


WRITE_MASK = sum(1 << bit for bit in (1, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14))
WRITE_FILE = 1 << 1
CACHE_KEYS = ('HOME', 'TMPDIR', 'TMP', 'TEMP', 'XDG_CACHE_HOME', 'XDG_CONFIG_HOME',
              'XDG_DATA_HOME', 'MPLCONFIGDIR', 'TORCH_HOME', 'TORCH_EXTENSIONS_DIR', 'CUDA_CACHE_PATH')
HEAVY = ('numpy', 'torch', 'pytorch_lightning', 'lightning', 'h5py')


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def within(path, root):
    value, base = PurePosixPath(path), PurePosixPath(root)
    return value == base or base in value.parents


def validate_policy(policy):
    roots = policy['write_roots']
    if roots != ['/home/thsxw/mtr_formal_118/scope_recovery_v1',
                 '/home/thsxw/labdrive_home/mtr_formal/scope_recovery_v1']:
        raise ValueError('Candidate write roots differ')
    env = policy['environment']
    if set(env) != set(CACHE_KEYS) or len(set(env.values())) != len(env):
        raise ValueError('Cache environment inventory differs')
    for name, value in env.items():
        if not within(value, roots[0]) or '..' in PurePosixPath(value).parts or value == roots[0]:
            raise ValueError('Cache path leaves the fresh task-owned root: ' + name)
    if policy['entry_flags'] != ['-I', '-S', '-B'] or policy['minimum_landlock_abi'] != 3:
        raise ValueError('Early start flags or mandatory kernel constraint differ')
    if policy['forbidden_prefix'] != '/home/thsxw/.nv':
        raise ValueError('Historical forbidden prefix differs')
    if any(within(policy['forbidden_prefix'], root) for root in roots):
        raise ValueError('Forbidden prefix was allowed')
    return env


class Ruleset(ctypes.Structure):
    _fields_ = [('handled_access_fs', ctypes.c_uint64)]


class Beneath(ctypes.Structure):
    _pack_ = 1
    _fields_ = [('allowed_access', ctypes.c_uint64), ('parent_fd', ctypes.c_int32)]


class LinuxLandlock:
    def __init__(self):
        if platform.system() != 'Linux' or platform.machine() != 'x86_64':
            raise RuntimeError('This candidate is bound to Linux x86_64')
        self.libc = ctypes.CDLL(None, use_errno=True)
        self.libc.syscall.restype = ctypes.c_long

    def checked(self, number, *args):
        value = self.libc.syscall(ctypes.c_long(number), *args)
        if value < 0:
            error = ctypes.get_errno()
            raise OSError(error, os.strerror(error))
        return value

    def abi(self):
        return self.checked(444, ctypes.c_void_p(), ctypes.c_size_t(0), ctypes.c_uint(1))

    def create(self):
        attr = Ruleset(WRITE_MASK)
        return self.checked(444, ctypes.byref(attr), ctypes.c_size_t(ctypes.sizeof(attr)), ctypes.c_uint(0))

    def add(self, ruleset, path, mask):
        descriptor = os.open(path, os.O_PATH | os.O_CLOEXEC | os.O_NOFOLLOW)
        try:
            attr = Beneath(mask, descriptor)
            self.checked(445, ctypes.c_int(ruleset), ctypes.c_int(1), ctypes.byref(attr), ctypes.c_uint(0))
        finally:
            os.close(descriptor)

    def no_new_privs(self):
        value = self.libc.prctl(ctypes.c_int(38), ctypes.c_ulong(1), ctypes.c_ulong(0), ctypes.c_ulong(0), ctypes.c_ulong(0))
        if value != 0:
            error = ctypes.get_errno()
            raise OSError(error, os.strerror(error))

    def restrict(self, descriptor):
        self.checked(446, ctypes.c_int(descriptor), ctypes.c_uint(0))

    def close(self, descriptor):
        os.close(descriptor)


def enforce(policy, backend):
    abi = backend.abi()
    if abi < policy['minimum_landlock_abi']:
        raise RuntimeError('Mandatory Landlock ABI is unavailable; no GPU start')
    descriptor = backend.create()
    try:
        for root in policy['write_roots']:
            backend.add(descriptor, root, WRITE_MASK)
        for device in policy.get('present_character_devices', []):
            backend.add(descriptor, device, WRITE_FILE)
        backend.no_new_privs()
        backend.restrict(descriptor)
    finally:
        backend.close(descriptor)
    return abi


def main():
    policy_path, expected, config_path, config_sha = sys.argv[1:]
    policy = json.loads(Path(policy_path).read_bytes())
    if digest(policy_path) != expected or digest(config_path) != config_sha:
        raise ValueError('Scope policy or actual configuration differs')
    expected_env = validate_policy(policy)
    if not sys.flags.no_site or not sys.flags.isolated or not sys.dont_write_bytecode:
        raise RuntimeError('Outer guard did not start before site initialization')
    if any(name in sys.modules for name in HEAVY) or len(list(Path('/proc/self/task').iterdir())) != 1:
        raise RuntimeError('Guard arrived after heavy import or thread creation')
    if any(os.environ.get(key) != value for key, value in expected_env.items()):
        raise RuntimeError('Effective pre-start environment differs')
    for root in policy['write_roots']:
        if str(Path(root).resolve(strict=True)) != root or not Path(root).is_dir():
            raise ValueError('Write root is not its bound filesystem identity')
    for path, wanted in policy['source_sha256'].items():
        if digest(path) != wanted:
            raise ValueError('Launch source differs: ' + path)
    present = []
    for path in policy['character_devices']:
        if Path(path).exists():
            if not stat.S_ISCHR(Path(path).stat().st_mode):
                raise ValueError('A device exception is not a character device')
            present.append(path)
    actual = dict(policy, present_character_devices=present)
    abi = enforce(actual, LinuxLandlock())
    record = {'schema': 'cl829-write-scope-v1', 'pid': os.getpid(), 'abi': abi,
              'policy_sha256': expected, 'config_sha256': config_sha,
              'environment': expected_env, 'source_sha256': policy['source_sha256'],
              'write_roots': policy['write_roots'], 'character_device_write_open': present,
              'no_site_before_guard': True, 'scope_guard_before_normal_site': True}
    print('CL829_SCOPE_ENFORCED', json.dumps(record, sort_keys=True), flush=True)
    probe = subprocess.run([policy['interpreter'], '-I', '-S', '-B', policy['child_probe'], policy_path],
                           env=dict(os.environ), check=False, timeout=30)
    if probe.returncode != 0:
        raise RuntimeError('Descendant write-denial or effective-environment probe refused')
    child = [policy['interpreter'], '-I', '-S', '-B', policy['launcher'], '--mode', 'segment',
             '--config', config_path, '--config-sha256', config_sha]
    os.execve(child[0], child, dict(os.environ))


if __name__ == '__main__':
    main()
