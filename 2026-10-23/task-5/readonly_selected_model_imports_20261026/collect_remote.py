"""Bounded, standard-library-only read of selected UniTraj model import sources."""
import ast
import base64
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import signal
import stat
import time

ROOT = Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
MAX_FILES = 20
MAX_FILE_BYTES = 512 * 1024
MAX_TOTAL_BYTES = 2 * 1024 * 1024

FIXED = (
    'unitraj/__init__.py',
    'unitraj/datasets/__init__.py',
    'unitraj/models/__init__.py',
    'unitraj/models/autobot/__init__.py',
    'unitraj/models/wayformer/__init__.py',
    'unitraj/models/base_model/__init__.py',
    'unitraj/utils/__init__.py',
    'unitraj/models/wayformer/wayformer_utils.py',
)

# These already-bound sources are read only to resolve their explicit local imports.
SEEDS = (
    'unitraj/models/autobot/autobot.py',
    'unitraj/models/wayformer/wayformer.py',
    'unitraj/models/base_model/base_model.py',
)

result = {
    'schema': 'readonly-selected-model-imports-v1',
    'started_ns': time.time_ns(),
    'source_root': str(ROOT),
    'fixed': list(FIXED),
    'seeds': list(SEEDS),
    'files': [],
    'seed_observations': [],
    'missing': [],
    'import_edges': [],
    'limits': {'max_files': MAX_FILES, 'max_file_bytes': MAX_FILE_BYTES,
               'max_total_bytes': MAX_TOTAL_BYTES},
    'scientific_imports_executed': False,
    'server_writes_requested': False,
}
saved = {}
total = 0


def timeout(signum, frame):
    raise TimeoutError('read-only source collection deadline')


def snap(s):
    return {k: getattr(s, k) for k in
            ('st_dev', 'st_ino', 'st_mode', 'st_size', 'st_mtime_ns', 'st_ctime_ns')}


def safe_rel(relative):
    p = PurePosixPath(relative)
    if p.is_absolute() or '..' in p.parts or not p.parts or p.parts[0] != 'unitraj':
        raise RuntimeError('invalid repository-relative path: ' + relative)
    return p.as_posix()


def read_stable(relative, purpose, include_data):
    global total
    relative = safe_rel(relative)
    if relative in saved:
        return saved[relative]
    path = ROOT / relative
    try:
        before_l = path.lstat()
    except FileNotFoundError:
        result['missing'].append({'relative': relative, 'purpose': purpose, 'status': 'ABSENT'})
        saved[relative] = None
        return None
    if stat.S_ISLNK(before_l.st_mode):
        raise RuntimeError('symlink source refused: ' + relative)
    if not stat.S_ISREG(before_l.st_mode):
        raise RuntimeError('non-regular source refused: ' + relative)
    if before_l.st_size > MAX_FILE_BYTES:
        raise RuntimeError('per-file limit before ' + relative)
    raw = path.read_bytes()
    after_l = path.lstat()
    if snap(before_l) != snap(after_l):
        raise RuntimeError('source changed during read: ' + relative)
    if len(raw) != before_l.st_size:
        raise RuntimeError('source size mismatch: ' + relative)
    text = raw.decode('utf-8')
    row = {'relative': relative, 'path': str(path), 'purpose': purpose,
           'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(),
           'before': snap(before_l), 'after': snap(after_l), 'stable': True}
    if include_data:
        if len(result['files']) >= MAX_FILES:
            raise RuntimeError('20 returned source file limit before ' + relative)
        if total + len(raw) > MAX_TOTAL_BYTES:
            raise RuntimeError('2 MiB returned source limit before ' + relative)
        row['data_b64'] = base64.b64encode(raw).decode('ascii')
        result['files'].append(row)
        total += len(raw)
    else:
        result['seed_observations'].append(row)
    saved[relative] = text
    return text


def module_candidate(name):
    if not name or not (name == 'unitraj' or name.startswith('unitraj.')):
        return None
    base = name.replace('.', '/')
    for candidate in (base + '.py', base + '/__init__.py'):
        path = ROOT / candidate
        try:
            s = path.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISREG(s.st_mode) and not stat.S_ISLNK(s.st_mode):
            return candidate
    return None


def module_name(relative):
    p = PurePosixPath(relative)
    parts = list(p.parts)
    if parts[-1] == '__init__.py':
        parts = parts[:-1]
    else:
        parts[-1] = parts[-1][:-3]
    return '.'.join(parts)


def explicit_local_imports(relative, text):
    current = module_name(relative)
    package = current if relative.endswith('/__init__.py') else current.rpartition('.')[0]
    found = []
    tree = ast.parse(text, filename=relative)
    for node in ast.walk(tree):
        names = []
        if isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                base_parts = package.split('.') if package else []
                keep = len(base_parts) - node.level + 1
                if keep < 0:
                    continue
                prefix = '.'.join(base_parts[:keep])
                base = '.'.join(x for x in (prefix, node.module or '') if x)
            else:
                base = node.module or ''
            names.append(base)
            names.extend('.'.join(x for x in (base, alias.name) if x) for alias in node.names)
        for name in names:
            candidate = module_candidate(name)
            if candidate and candidate not in found:
                found.append(candidate)
                result['import_edges'].append({'from': relative, 'module': name, 'to': candidate})
    return found


try:
    signal.signal(signal.SIGALRM, timeout)
    signal.alarm(45)
    if not ROOT.is_dir():
        raise RuntimeError('bound UniTraj source root absent')
    queue = []
    for relative in FIXED:
        text = read_stable(relative, 'fixed requested source', True)
        if text is not None and relative == 'unitraj/models/wayformer/wayformer_utils.py':
            queue.append(relative)
    for relative in SEEDS:
        text = read_stable(relative, 'bound import-resolution seed', False)
        if text is not None:
            for dependency in explicit_local_imports(relative, text):
                if dependency not in FIXED and dependency not in SEEDS and dependency not in queue:
                    queue.append(dependency)
    # Follow only explicit local imports discovered from the two models/base model and
    # from their selected local helper files. Package registries are not recursively expanded.
    seen_queue = set()
    while queue:
        relative = queue.pop(0)
        if relative in seen_queue:
            continue
        seen_queue.add(relative)
        text = saved.get(relative)
        if text is None and relative not in saved:
            text = read_stable(relative, 'explicit local model/helper import', True)
        if text is None:
            continue
        for dependency in explicit_local_imports(relative, text):
            if dependency not in FIXED and dependency not in SEEDS and dependency not in seen_queue and dependency not in queue:
                queue.append(dependency)
    result['status'] = 'READ_ONLY_COMPLETE'
except BaseException as exc:
    result['status'] = 'STOPPED'
    result['error'] = type(exc).__name__ + ': ' + str(exc)
finally:
    result['finished_ns'] = time.time_ns()
    result['returned_file_count'] = len(result['files'])
    result['returned_total_bytes'] = total
    signal.alarm(0)
    print(json.dumps(result, ensure_ascii=True, separators=(',', ':')))

