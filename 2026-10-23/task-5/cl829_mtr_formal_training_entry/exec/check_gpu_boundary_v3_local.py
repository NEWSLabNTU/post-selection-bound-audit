"""Run v2 regressions and new synthetic cases against the packaged v3 auditor."""
import hashlib
import importlib
import json
import runpy
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
bundle = here / 'prepared_gpu_boundary_v3'
manifest = json.loads((bundle / 'manifest.json').read_bytes())
assert all(hashlib.sha256((bundle / name).read_bytes()).hexdigest() == sha for name, sha in manifest.items())
from audit_gpu_boundary_v2 import audit as audit_v2
sys.path.insert(0, str(bundle))
sys.modules.pop('gpu_boundary_v2_layout', None)
module = importlib.import_module('audit_gpu_boundary_v3')
assert Path(module.__file__).resolve().parent == bundle
audit = module.audit
sys.modules['audit_gpu_boundary_v2'] = module
sys.argv = [str(here / 'check_gpu_boundary_v2_local.py'), str(bundle)]
runpy.run_path(sys.argv[0], run_name='__main__')

p = '/dev/shm/review-owned'
alias = '/dev/shm/review-alias'
start = 'execve("/usr/bin/python", ["python"], 0x0) = 0'
end = '+++ exited with 0 +++'
create = f'openat(AT_FDCWD, "{p}", O_RDWR|O_CREAT|O_EXCL, 0600) = 5<{p}>'
remove = f'unlink("{p}") = 0'
mapped = f'mmap(NULL, 4096, PROT_READ|PROT_WRITE, MAP_SHARED, 5<{p} (deleted)>, 0) = 0x70000000'
resize = f'ftruncate(5<{p}>, 4096) = 0'
device = 'openat(AT_FDCWD, "/dev/nvidia1", O_RDWR) = 6</dev/nvidia1<char 195:1>>'


def trace(lines):
    return '\n'.join(f'{pid} 1700000000.{i:06} {row}' for i, item in enumerate(lines)
                     for pid, row in [item if isinstance(item, tuple) else (1, item)])


count = 0


def case(name, rows, expected, implementation=audit):
    global count
    result = implementation(trace(rows))
    observed = 'REFUSE' if result['errors'] else 'ACCEPT'
    print('GPU_V3_CASE', json.dumps({'case': name, 'observed': observed, 'expected': expected,
          'errors': result['errors'], 'device_attempts': result.get('device_non_io_attempts', [])}, sort_keys=True))
    if observed != expected:
        raise AssertionError(name)
    count += 1
    return result


original = [start, create, resize, remove, mapped, end]
permission = [start, device, 'fchmod(6</dev/nvidia1<char 195:1>>, 0666) = 0', end]
case('v2 preserved false refusal', original, 'REFUSE', audit_v2)
case('v2 preserved false acceptance', permission, 'ACCEPT', audit_v2)
case('v3 owned object after unlink', original, 'ACCEPT')
case('unknown descriptor with same deleted path', [start, create, resize, remove, mapped.replace('5<', '7<'), end], 'REFUSE')
case('same-name new generation', [start, create, remove, create.replace('5<', '7<'),
                                  mapped.replace(' (deleted)', ''), remove, end], 'REFUSE')
case('foreign deleted path', [start, create, remove, mapped.replace(p, '/dev/shm/external'), end], 'REFUSE')
case('closed descriptor', [start, create, remove, f'close(5<{p} (deleted)>) = 0', mapped, end], 'REFUSE')
case('close range invalidates', [start, create, remove, 'close_range(5, 9, 0) = 0', mapped, end], 'REFUSE')
case('ordinary reopen invalidates previous IPC fd',
     [start, create, remove, 'close(5) = 0', 'openat(AT_FDCWD, "/dev/null", O_RDWR) = 5</dev/null>', mapped, end], 'REFUSE')
case('duplicated fd survives source close', [start, create, f'dup(5<{p}>) = 7<{p}>',
     'close(5) = 0', remove, mapped.replace('5<', '7<'), end], 'ACCEPT')
case('alias open inherits object ownership', [start, create, f'link("{p}", "{alias}") = 0',
     f'openat(AT_FDCWD, "{alias}", O_RDWR) = 7<{alias}>', remove, f'unlink("{alias}") = 0',
     mapped.replace(p, alias).replace('5<', '7<'), end], 'ACCEPT')
case('fork child inherits original fd', [start, create, 'fork() = 2', remove, (2, mapped), (2, end), end], 'ACCEPT')
case('fork child isolated from later opens', [start, 'fork() = 2', create, remove, (2, mapped), (2, end), end], 'REFUSE')
case('CLONE_FILES observes later opens', [start, 'clone(flags=CLONE_FILES|SIGCHLD) = 2', create, remove,
     (2, mapped), (2, end), end], 'ACCEPT')
case('exec requires fresh descriptor proof', [start, create, remove, start, mapped, end], 'REFUSE')
case('registered device I/O stays for review', [start, device, 'ioctl(6</dev/nvidia1<char 195:1>>, 0xc0104601, 0x2000) = 0', end], 'ACCEPT')
for mutation in ('fchmod', 'fchown', 'ftruncate', 'fsetxattr', 'fremovexattr', 'fallocate'):
    case(mutation + ' success rejected', [start, device, f'{mutation}(6</dev/nvidia1<char 195:1>>, 0) = 0', end], 'REFUSE')
denied = case('failed device permission mutation retained',
    [start, device, 'fchmod(6</dev/nvidia1<char 195:1>>, 0666) = -1 EPERM (Operation not permitted)', end], 'ACCEPT')
assert len(denied['device_non_io_attempts']) == 1
print('GPU_V3_LOCAL PASS', count, 'additional cases, plus 21 v2 regressions, target not run')
