"""CL1329 ARM T_off supplement: stage, detached worker, and bounded receipt projection.
Supersedes arm241_toff.py (pins toff29_r2.py; nothing else changed).
Same structure as cl1323_arm241/arm241.py (receipts 9678 and 9679). Differences: task
folder and job name, one more pinned module (toff29_r2.py), and the published fields.
Each of the three original tables is opened once and read once, in seed order.
"""

import base64
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import socket
import stat
import subprocess
import sys
import types


HOST = 'newslab-server-241'
PYTHON = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PARENT = Path('/home/thsxw/cl436_womd_reader')
TASK = PARENT / 'cl1329_arm_toff241'
JOB = 'CL1329_ARM_TOFF_241'
SEED_ROOT = PARENT / 'formal_dev35_evo20/run-root/seed'
SEEDS = (20261006, 20261007, 20261008)
PINS = (
    'c1cec40956932331e8f1251f7fe4ccede42c19d4e2308a2ade182c94fd6d78a4',
    'ce72acb0393e20a72b27e7bf8bdab9601f24d7ae5517f9bad884292b1bb46a3d',
    'c103548e1a7c4cfa0563b8b84478eb00b612d34b50134e5037ab16340824a9e8',
)
FROZEN = {
    'gain20.py': '2b84beab945280e86ba43eeab7e0c051d056b3ce8ff756f727d259a810d5950a',
    'arm20.py': '95d10e3864fa365003d22150c5adaea0a83b5abf5b522b36d9dc663ce2cf82a7',
    'tables21.py': '98d4b8e88a85a7cbc216953d9be293e037420a1843c9576b4b931e3eb2933604',
    'toff29_r2.py': '689f5c71c40b1a485e58d273f2423dc9fd54f95619f9b07f219ad90fce478020',
}
INPUTS = tuple((seed, SEED_ROOT / str(seed) / 'ARM_GAINS.csv', pin) for seed, pin in zip(SEEDS, PINS))
ENV = {'PATH': '/usr/bin:/bin', 'LANG': 'C.UTF-8', 'CUDA_VISIBLE_DEVICES': '',
       'PYTHONDONTWRITEBYTECODE': '1', 'OMP_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1',
       'MKL_NUM_THREADS': '1'}


class Hold(Exception):
    """Bounded failure; its message is an administrative code."""


def require(ok, code):
    if not ok:
        raise Hold(code)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat(timespec='milliseconds')


def dump(obj):
    return (json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode('ascii')


def directory(path):
    """Walk every component by directory fd without following a link."""
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    fd = os.open('/', flags)
    try:
        for name in path.parts[1:]:
            child = os.open(name, flags, dir_fd=fd)
            os.close(fd)
            fd = child
        return fd
    except BaseException:
        os.close(fd)
        raise


def identity(s):
    return (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)


def read_once(parent, name):
    """One open and one sequential byte stream from one regular file descriptor."""
    s = os.stat(name, dir_fd=parent, follow_symlinks=False)
    require(stat.S_ISREG(s.st_mode), 'not_regular')
    fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
    with os.fdopen(fd, 'rb') as f:
        start = os.fstat(f.fileno())
        require(stat.S_ISREG(start.st_mode) and identity(start) == identity(s), 'identity_before_read')
        data = f.read()
        end = os.fstat(f.fileno())
    last = os.stat(name, dir_fd=parent, follow_symlinks=False)
    require(len(data) == start.st_size and identity(start) == identity(end) == identity(last),
            'identity_after_read')
    return data


def put(parent, name, data):
    flags = os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW
    with os.fdopen(os.open(name, flags, 0o600, dir_fd=parent), 'wb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.fsync(parent)


def record(parent, name, obj):
    temp = name + '.part'
    put(parent, temp, dump(obj))
    os.link(temp, name, src_dir_fd=parent, dst_dir_fd=parent, follow_symlinks=False)
    os.fsync(parent)
    os.unlink(temp, dir_fd=parent)
    os.fsync(parent)


def get(parent, name, optional=False):
    try:
        return json.loads(read_once(parent, name))
    except FileNotFoundError:
        if optional:
            return None
        raise


def premark(worker_sha):
    return {'job': JOB, 'host': HOST, 'worker_sha256': worker_sha, 'frozen_sha256': FROZEN,
            'inputs': [{'seed': seed, 'path': str(path), 'expected_sha256': pin} for seed, path, pin in INPUTS]}


def check_premark(task, worker_sha):
    expected = premark(worker_sha)
    obj = get(task, 'PREMARK.json')
    require(set(obj) == set(expected) | {'at'} and all(obj[k] == v for k, v in expected.items()), 'premark')
    return obj


def local_module(name, source):
    module = types.ModuleType(name)
    module.__file__ = f'<CL1329:{name}>'
    sys.modules[name] = module
    exec(compile(source, module.__file__, 'exec'), module.__dict__)
    return module


def projection(value):
    """Keep the four T_off cells and the six reproduction flags; discard everything else."""
    flags = value['reproduced']
    require(type(flags) is dict and set(flags) == {'W2', 'D_A'}, 'projection_flags')
    for cells in flags.values():
        require(type(cells) in (tuple, list) and len(cells) == 3 and all(type(c) is bool for c in cells),
                'projection_flags')
    cells = value['T_off_mm']
    if all(flags['W2']) and all(flags['D_A']):
        require(type(cells) in (tuple, list) and len(cells) == 4 and
                all(type(c) is float and math.isfinite(c) and c >= 0 for c in cells), 'projection_cells')
        cells = list(cells)
    else:
        require(cells is None, 'projection_withheld')
    return {'T_off_mm': cells, 'reproduced': {k: list(flags[k]) for k in ('W2', 'D_A')}}


def run_worker(task, worker_sha):
    check_premark(task, worker_sha)
    record(task, 'WORKER.json', {'pid': os.getpid(), 'at': now()})
    os.nice(19)
    phase, current = 'frozen_code', None
    try:
        source = {name: read_once(task, name) for name in FROZEN}
        require(all(sha(source[name]) == pin for name, pin in FROZEN.items()), 'frozen_code_sha256')
        phase = 'source_buffers'
        buffers = {}
        for current, path, pin in INPUTS:
            fd = directory(path.parent)
            try:
                record(task, f'{current}.intent.json', {'seed': current, 'at': now()})
                raw = read_once(fd, path.name)
            finally:
                os.close(fd)
            actual = sha(raw)
            record(task, f'{current}.read.json', {'seed': current, 'at': now(), 'bytes': len(raw),
                                                'sha256': actual, 'matches': actual == pin})
            require(actual == pin, 'input_sha256')
            buffers[current] = raw
        phase, current = 'aggregate', None
        modules = {name: local_module(name[:-3], raw) for name, raw in source.items()}
        # The reviewed CL1323 entry runs first on the same buffers: digests, 5,858 scenes,
        # order, folds, replaceability and unrounded points. Its tables are not published again.
        table = modules['tables21.py'].arm(buffers)
        require(type(table) is dict and len(table['W2_side_mm']) == 4, 'original_entry')
        value = projection(modules['toff29_r2.py'].toff(buffers))
        buffers.clear()
        phase = 'publish'
        record(task, 'AGGREGATES.json', value)
        return 0
    except Exception as exc:
        code = str(exc) if isinstance(exc, Hold) else type(exc).__name__
        record(task, 'HOLD.json', {'phase': phase, 'seed': current, 'code': code, 'at': now()})
        return 4


def supervisor(task, worker_sha):
    check_premark(task, worker_sha)
    record(task, 'SUPERVISOR.json', {'pid': os.getpid(), 'at': now()})
    worker_pid, code, result_sha = None, None, None
    status = 'held'
    try:
        child = subprocess.Popen([PYTHON, '-I', '-S', '-B', str(TASK / 'arm241_toff_r2.py'), 'worker', worker_sha],
                                 cwd=TASK, env=ENV, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL)
        worker_pid = child.pid
        code = child.wait()
        if code == 0:
            raw = read_once(task, 'AGGREGATES.json')
            projection(json.loads(raw))
            result_sha, status = sha(raw), 'complete'
    except Exception:
        status = 'held'
    record(task, 'EXIT.json', {'supervisor_pid': os.getpid(), 'worker_pid': worker_pid, 'exit_code': code,
                               'status': status, 'aggregates_sha256': result_sha, 'at': now()})
    return 0 if status == 'complete' else 4


def launch(bundle, worker_sha):
    require(set(bundle) == set(FROZEN) | {'arm241_toff_r2.py'}, 'bundle_keys')
    files = {name: base64.b16decode(value) for name, value in bundle.items()}
    expected = dict(FROZEN, **{'arm241_toff_r2.py': worker_sha})
    require(all(sha(files[name]) == pin for name, pin in expected.items()), 'bundle_sha256')
    parent = directory(PARENT)
    try:
        os.mkdir(TASK.name, 0o700, dir_fd=parent)
        os.fsync(parent)
    finally:
        os.close(parent)
    task = directory(TASK)
    try:
        record(task, 'PREMARK.json', dict(premark(worker_sha), at=now()))
        for name, raw in files.items():
            put(task, name, raw)
        child = subprocess.Popen([PYTHON, '-I', '-S', '-B', str(TASK / 'arm241_toff_r2.py'), 'supervisor', worker_sha],
                                 cwd=TASK, env=ENV, start_new_session=True, stdin=subprocess.DEVNULL,
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return {'status': 'launched', 'supervisor_pid': child.pid, 'premark': check_premark(task, worker_sha)}
    finally:
        os.close(task)


def status(worker_sha):
    task = directory(TASK)
    try:
        out = {'status': 'pending', 'premark': check_premark(task, worker_sha)}
        for key in ('SUPERVISOR', 'WORKER', 'HOLD', 'EXIT'):
            out[key.lower()] = get(task, key + '.json', optional=True)
        out['reads'] = [{'seed': seed, 'intent': get(task, f'{seed}.intent.json', optional=True),
                         'read': get(task, f'{seed}.read.json', optional=True)} for seed in SEEDS]
        end = out['exit']
        if end is not None:
            out['status'] = end['status']
        if out['status'] == 'complete':
            require(end['exit_code'] == 0 and end['supervisor_pid'] == out['supervisor']['pid'] and
                    end['worker_pid'] == out['worker']['pid'], 'completion_identity')
            for row, (_, _, pin) in zip(out['reads'], INPUTS):
                require(row['intent']['seed'] == row['seed'] == row['read']['seed'] and
                        row['read']['sha256'] == pin and row['read']['matches'] is True, 'completion_inputs')
            raw = read_once(task, 'AGGREGATES.json')
            require(sha(raw) == end['aggregates_sha256'], 'completion_sha256')
            out.update(projection(json.loads(raw)))
        return out
    finally:
        os.close(task)


def request(mode, worker_sha, bundle=None):
    try:
        require(socket.gethostname() == HOST and sys.executable == PYTHON, 'site_identity')
        result = launch(bundle, worker_sha) if mode == 'launch' else status(worker_sha)
        sys.stdout.buffer.write(dump(result))
        return 0
    except Exception as exc:
        code = str(exc) if isinstance(exc, Hold) else type(exc).__name__
        sys.stdout.buffer.write(dump({'status': 'held', 'phase': mode, 'code': code}))
        return 4


def main():
    mode, worker_sha = sys.argv[1:]
    task = directory(TASK)
    try:
        require(sha(read_once(task, 'arm241_toff_r2.py')) == worker_sha, 'worker_sha256')
        return (supervisor if mode == 'supervisor' else run_worker)(task, worker_sha)
    finally:
        os.close(task)


if __name__ == '__main__':
    sys.exit(main())
