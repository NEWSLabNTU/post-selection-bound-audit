set -eu
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
import datetime
import hashlib
import json
import os
from pathlib import Path
import runpy
import socket
import stat


TASK = Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20')
SOURCE = TASK.with_name(TASK.name + '_short01') / 'control'
DIRECTORIES = ('history', 'audit', 'capture', 'control', 'tmp', 'cache')
PINS = {
    'formal_serial_controller.py': '8775e2267bc12f00f8ba36c68493f88793cf46a85f2b1f425758982371079006',
    'a_control.py': '1ec245985b8daa5bc77c0a20211080c4cc1b27c53a8fc3077eaf0f76b8ce46f7',
    'build_a_release.py': 'ddc7f12a99eb4f1ff850fc0acbb82c736a891e70b8ec43429a6f0a21df2ef34f',
}
ABSENT = ('run-root', 'control/admission.lock', 'control/ADMISSION.jsonl')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def directory(path, device):
    info = path.lstat()
    require(stat.S_ISDIR(info.st_mode) and path.resolve(strict=True) == path and info.st_dev == device,
            'directory identity: ' + str(path))
    return info


def file_bytes(path, device):
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and path.resolve(strict=True) == path and info.st_dev == device,
            'file identity: ' + str(path))
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), 'rb') as stream:
        opened = os.fstat(stream.fileno())
        require((opened.st_dev, opened.st_ino) == (info.st_dev, info.st_ino), 'opened file identity: ' + str(path))
        return stream.read()


def sync_dir(path):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def check_mounts():
    with Path('/proc/self/mountinfo').open(encoding='utf-8') as stream:
        for line in stream:
            mount = Path(line.split(' - ', 1)[0].split()[4])
            require(mount != TASK and TASK not in mount.parents, 'nested task mount: ' + str(mount))


def absent_paths():
    return {rel: not os.path.lexists(TASK / rel) for rel in ABSENT}


host = socket.gethostname()
require(host == 'newslab-server-241', 'host identity')
home_device = Path('/home').stat().st_dev
evo_device = Path('/mnt/evo').stat().st_dev
require(home_device != evo_device, 'home and EVO devices coincide')
directory(TASK, home_device)
directory(SOURCE, home_device)
check_mounts()

before = absent_paths()
require(all(before.values()), 'run or admission already occupied')
dirs = {name: TASK/name for name in DIRECTORIES}
existing_dirs = {name: os.path.lexists(path) for name, path in dirs.items()}
for name, exists in existing_dirs.items():
    if exists:
        directory(dirs[name], home_device)

data = {}
existing = {}
for name, expected in PINS.items():
    data[name] = file_bytes(SOURCE/name, home_device)
    observed = sha(data[name])
    require(observed == expected,
            f'short file digest: {name}; expected {expected}; observed {observed}')
    target = dirs['control']/name
    existing[name] = os.path.lexists(target)
    if existing[name]:
        observed = sha(file_bytes(target, home_device))
        require(observed == expected,
                f'formal file differs: {name}; expected {expected}; observed {observed}')

for name, path in dirs.items():
    if not existing_dirs[name]:
        path.mkdir(mode=0o700)
    directory(path, home_device)
sync_dir(TASK)

for name, raw in data.items():
    if not existing[name]:
        target = dirs['control']/name
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW
        with os.fdopen(os.open(target, flags, 0o600), 'wb') as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
sync_dir(dirs['control'])

files = {}
for name, expected in PINS.items():
    target = dirs['control']/name
    raw = file_bytes(target, home_device)
    observed = sha(raw)
    require(observed == expected, f'formal readback: {name}; expected {expected}; observed {observed}')
    files[name] = {'source': str(SOURCE/name), 'target': str(target), 'expected_sha256': expected,
                   'observed_sha256': observed, 'bytes': len(raw),
                   'disposition': 'retained_identical' if existing[name] else 'created_exclusive'}

controller_path = dirs['control']/'formal_serial_controller.py'
controller = runpy.run_path(str(controller_path), run_name='cl436_formal_layout_static')
require(controller['FORMAL'] == TASK and Path(controller['__file__']) == controller_path, 'loaded controller identity')
controller['check_layout'](TASK, TASK/'run-root')
after = absent_paths()
require(all(after.values()), 'run or admission path appeared during staging')

print(json.dumps({
    'host': host,
    'sampled_at_taipei': datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='seconds'),
    'task_root': str(TASK), 'home_device': home_device, 'evo_device': evo_device, 'nested_task_mounts': 0,
    'directories': {name: {'path': str(path), 'resolved': str(path.resolve(strict=True)),
                           'device': path.stat().st_dev,
                           'disposition': 'retained' if existing_dirs[name] else 'created'}
                    for name, path in dirs.items()},
    'controller_files': files,
    'layout': {'function': 'check_layout', 'module': str(controller_path),
               'module_sha256': files[controller_path.name]['observed_sha256'], 'result': 'pass'},
    'absent_before': before, 'absent_after': after,
}, sort_keys=True))
PY
