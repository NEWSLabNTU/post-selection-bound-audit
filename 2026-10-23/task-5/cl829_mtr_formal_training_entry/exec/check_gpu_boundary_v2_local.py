"""Exercise the exact candidate with synthetic PC data and trace records."""

import hashlib
import json
import stat
import sys
from pathlib import Path
from types import SimpleNamespace

from audit_gpu_boundary_v2 import audit
from gpu_boundary_v2_layout import DEVICES, ENVIRONMENT, GPU_UUID, REPLICA, TASK, command, device_identity, within
from prepare_scope_recovery import normalized


HERE = Path(__file__).resolve().parent
OWN = TASK + '/runs/out'
SHM_A = '/dev/shm/fresh-synthetic'
SHM_B = '/dev/shm/alias-synthetic'
baseline = [
    ('1', 'execve("/usr/bin/python", ["python"], 0x0) = 0'),
    ('1', 'clone(child_stack=NULL, flags=CLONE_VM|CLONE_THREAD) <unfinished ...>'),
    ('1', '<... clone resumed>) = 2'),
    ('1', 'openat(AT_FDCWD, "/proc/self/task/2/comm", O_WRONLY) = -1 EROFS (Read-only file system)'),
    ('2', 'prctl(PR_SET_NAME, "task fixture") = 0'),
    ('2', f'openat(3<{TASK}/runs>, "out", O_WRONLY|O_CREAT, 0600) = 4<{OWN}>'),
    ('2', f'write(4<{OWN}>, "test", 4) = 4'),
    ('1', f'openat(AT_FDCWD, "{SHM_A}", O_RDWR|O_CREAT|O_EXCL, 0600) = 5<{SHM_A}>'),
    ('1', f'link("{SHM_A}", "{SHM_B}") = 0'),
]
# The unfinished clone record carries the opening parenthesis and flags.
baseline[1] = ('1', 'clone(child_stack=NULL, flags=CLONE_VM|CLONE_THREAD <unfinished ...>')
baseline.extend([
    ('1', f'unlink("{SHM_A}") = 0'),
    ('1', f'unlink("{SHM_B}") = 0'),
    ('1', 'openat(AT_FDCWD, "/dev/nvidia1", O_RDWR) = 6</dev/nvidia1<char 195:1>>'),
    ('1', 'ioctl(6</dev/nvidia1<char 195:1>>, 0xc0104601, 0x1000) = 0'),
    ('1', 'openat(AT_FDCWD, "/dev/nvidia0", O_RDWR) = -1 ENOENT (No such file or directory)'),
    ('2', '+++ exited with 0 +++'),
    ('1', '+++ exited with 0 +++'),
])


def report(name, value):
    print('V2_LOCAL_CASE', name, 'expected=True', 'observed=' + str(bool(value)))
    if not value:
        raise AssertionError(name)


def check(index, old, new):
    changed = list(baseline)
    row = changed[index]
    if old not in row[1]:
        raise ValueError('Invalid synthetic mutation')
    changed[index] = row[0], row[1].replace(old, new, 1)
    return observed(changed)


def observed(rows):
    return audit('\n'.join(f'{pid} 1700000000.{i:06d} {line}' for i, (pid, line) in enumerate(rows)))


out = observed(baseline)
report('task file, fresh IPC lifecycle, own thread and exact GPU device', not out['errors'] and len(out['ipc_events']) == 4
       and len(out['opaque_driver_requests']) == 1 and len(out['blocked_own_comm']) == 1)
report('prefix-collision or symlink resolved to an outside fd', bool(check(5, f'4<{OWN}>', f'4<{TASK}_other/out>')['errors']))
report('unresolved relative write', bool(check(5, f'4<{OWN}>', '4')['errors']))
report('old external cache even with EEXIST', bool(observed(baseline[:3] + [
    ('1', 'mkdir("/home/thsxw/.nv", 0700) = -1 EEXIST (File exists)')] + baseline[3:])['errors']))
report('IPC without exclusive ownership', bool(check(7, '|O_EXCL', '')['errors']))
report('IPC unlink of unowned object', bool(check(9, SHM_A, '/dev/shm/unowned')['errors']))
report('IPC residual lifecycle', bool(observed(baseline[:10] + baseline[11:])['errors']))
report('foreign thread TID', bool(check(3, '/2/comm', '/12/comm')['errors']))
report('outside proc control write', bool(check(5, f'4<{OWN}>', '4</proc/sys/kernel/hostname>')['errors']))
report('successful unassigned device open', bool(check(13, '-1 ENOENT (No such file or directory)', '7</dev/nvidia0>')['errors']))
report('unknown driver channel successful ioctl', bool(check(12, '/dev/nvidia1', '/dev/nvidia0')['errors']))
report('missing child exit', bool(observed(baseline[:-2] + baseline[-1:])['errors']))
report('unknown syscall refusal', bool(check(6, 'write(', 'unknown_write(')['errors']))
report('task component boundary', within(TASK + '/runs/x', TASK) and not within(TASK + '_other/runs/x', TASK))

environment = {**ENVIRONMENT, 'CUDA_VISIBLE_DEVICES': GPU_UUID}
argv = command(environment, 'a' * 64, DEVICES)
report('mount isolation flags and no nvidia0 exposure', '--unshare-pid' in argv and '--unshare-ipc' in argv
       and '--kill-on-exit' in argv and '/dev/nvidia0' not in argv and '--ro-bind' in argv
       and argv[argv.index('/dev/shm')-1] == TASK + '/private_shm')
for changed in ({**environment, 'HOME': '/home/thsxw'}, {**environment, 'CUDA_VISIBLE_DEVICES': 'other'}):
    try:
        command(changed, 'a' * 64, DEVICES)
    except ValueError:
        report('host home or assigned GPU substitution refused', True)
    else:
        raise AssertionError('A changed environment passed')
wrong_node = SimpleNamespace(st_mode=stat.S_IFREG, st_rdev=0)
try:
    device_identity('/dev/nvidia1', wrong_node, 511)
except ValueError:
    report('regular-file device substitution refused', True)
else:
    raise AssertionError('Non-character node accepted')

folder = Path(sys.argv[1]).resolve(strict=True)
if folder.parent != HERE:
    raise ValueError('Fixture input must be the local task artifact directory')
base = json.loads((HERE / 'records/formal_basis_118_r2/base_config.json').read_bytes())
config = json.loads((folder / 'config.json').read_bytes())
report('full scientific projection unchanged', normalized(base) == normalized(config))
config['fields']['precision']['value'] = '16-mixed'
report('scientific change recognized', normalized(base) != normalized(config))
manifest = json.loads((folder / 'manifest.json').read_bytes())
report('exact rendered hashes', all(hashlib.sha256((folder / path).read_bytes()).hexdigest() == sha for path, sha in manifest.items()))
print('GPU_BOUNDARY_V2_LOCAL PASS cases=21 Linux_or_CUDA_executed=false')
