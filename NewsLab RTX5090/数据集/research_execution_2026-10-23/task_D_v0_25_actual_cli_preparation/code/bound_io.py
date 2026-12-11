"""Strict bindings and append-only execution evidence; no ledger mutations."""
from __future__ import annotations
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import time
from pathlib import Path


class Rejected(RuntimeError):
    pass


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def write_new(path, value):
    with Path(path).open('x', encoding='utf-8') as f:
        json.dump(value, f, ensure_ascii=False, sort_keys=True, indent=2)
        f.write('\n')


def binding(path):
    return {'path': str(Path(path).resolve()), 'sha256': sha(path)}


def read_bound(blob, relocations=None):
    path = Path((relocations or {}).get(blob['sha256'], blob['path']))
    if path.is_symlink() or not path.is_file() or sha(path) != blob['sha256']:
        raise Rejected('missing/changed bound file: ' + str(path))
    return path.resolve()


def load_bound(blob, relocations=None):
    return json.loads(read_bound(blob, relocations).read_text(encoding='utf-8'))


def load_module(blob, name):
    path = read_bound(blob)
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def under(path, root):
    path, root = Path(path).resolve(), Path(root).resolve()
    if root not in path.parents:
        raise Rejected('path must be strictly inside namespace: ' + str(path))
    return path


def proc_start(pid):
    if os.name != 'posix':
        return {'status': 'NOT_AVAILABLE_NON_LINUX', 'start_ticks': None}
    try:
        raw = Path('/proc') / str(pid) / 'stat'
        # comm can contain spaces and parentheses; split after final closing ')'.
        fields = raw.read_text().rsplit(')', 1)[1].split()
        return {'status': 'OBSERVED', 'start_ticks': int(fields[19])}
    except FileNotFoundError:
        return {'status': 'ALREADY_EXITED_BEFORE_OBSERVATION', 'start_ticks': None}


def invoke(component, request, work, label):
    """Exactly one synchronous subprocess. Timeout never silently kills/retries."""
    work = Path(work)
    entry = read_bound(component['entry'])
    for item in component.get('support_files', []):
        read_bound(item)
    req, result = work / (label + '.request.json'), work / (label + '.result.json')
    write_new(req, request)
    if result.exists():
        raise Rejected('result path already exists')
    argv = [component['python'], '-B', str(entry), '--request', str(req),
            '--request-sha256', sha(req), '--result', str(result)]
    env = dict(os.environ)
    env.update({'CUDA_VISIBLE_DEVICES': '', 'OMP_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1',
                'OPENBLAS_NUM_THREADS': '1', 'NUMEXPR_NUM_THREADS': '1', 'PYTHONDONTWRITEBYTECODE': '1'})
    with (work / (label + '.stdout')).open('xb') as out, (work / (label + '.stderr')).open('xb') as err:
        child = subprocess.Popen(argv, cwd=str(work), env=env, stdin=subprocess.DEVNULL,
                                 stdout=out, stderr=err)
        identity = {'pid': child.pid, **proc_start(child.pid), 'argv': argv,
                    'started_unix_ns': time.time_ns(), 'request_sha256': sha(req)}
        write_new(work / (label + '.launch.json'), identity)
        try:
            exit_code = child.wait(timeout=int(component['timeout_seconds']))
        except subprocess.TimeoutExpired:
            write_new(work / (label + '.exit.json'), {'timed_out': True, 'pid': child.pid,
                      'termination_attempted': False, 'retry': False, 'next_batch': False,
                      'outcome': 'CHILD_MAY_STILL_BE_WRITING_STOP_AND_INSPECT'})
            raise Rejected(label + ' timeout; no retry; child may still be running')
    write_new(work / (label + '.exit.json'), {'exit_code': exit_code, 'timed_out': False,
              'finished_unix_ns': time.time_ns(), 'retry': False})
    if exit_code != 0:
        raise Rejected(label + ' exited ' + str(exit_code))
    doc = load_bound(binding(result))
    if doc.get('request_sha256') != sha(req):
        raise Rejected(label + ' result/request mismatch')
    for key in ('plan_sha256', 'batch_id'):
        if doc.get(key) != request[key]:
            raise Rejected(label + ' result/' + key + ' mismatch')
    if doc.get('status') != 'PASS':
        raise Rejected(label + ' returned non-PASS')
    return doc, binding(result)
