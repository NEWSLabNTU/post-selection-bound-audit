# CL v0.89 read-only server environment read: the body of the stdin script.  NOT RUN against the server in this task.
#
# run_env_read.py prepends PLAN and ALLOW_IMPORT_TORCH and feeds the result to `<interpreter> -B -I -` over stdin.
# It reads package metadata, hashes the listed source files, and lists each listed training root (names and sizes only,
# never file contents).  It writes nothing, initializes no CUDA and touches no GPU.  With ALLOW_IMPORT_TORCH false it
# imports no torch or lightning at all; whether the import variant may be used is the user's call in that approval.
import hashlib
import importlib.metadata
import json
import os
import platform
import re
import sys
import sysconfig


def emit(row):
    sys.stdout.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + '\n')
    sys.stdout.flush()


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


def check_plan(plan):
    """Every root must match the plan's pattern and name no dev or validation data; a bad plan reads nothing at all."""
    problems = []
    pattern = re.compile(plan['root_pattern'])
    for root in plan['roots']:
        if not pattern.fullmatch(root):
            problems.append('root outside the allowed pattern: %s' % root)
        if re.search(r'(^|[-_/])(dev|val|validation)([-_/]|$)', root, re.I):
            problems.append('root names dev or validation data: %s' % root)
        if os.path.normpath(root) != root or not os.path.isabs(root):
            problems.append('root must be absolute and normalized: %s' % root)
    return problems


def read_packages(names):
    for name in names:
        try:
            emit({'kind': 'package', 'name': name, 'version': importlib.metadata.version(name)})
        except importlib.metadata.PackageNotFoundError:
            emit({'kind': 'package', 'name': name, 'version': None})


def hash_listed(kind, base, relative_paths):
    for rel in relative_paths:
        full = os.path.join(base, rel) if base else rel
        row = {'kind': kind, 'path': full}
        try:
            row.update(sha256=sha256_file(full), size=os.path.getsize(full))
        except OSError as exc:
            row.update(sha256=None, error='%s: %s' % (type(exc).__name__, exc.strerror))
        emit(row)


def list_root(root):
    """Names and sizes one level down.  No file under a root is opened."""
    row = {'kind': 'root_listing', 'root': root}
    try:
        entries = []
        with os.scandir(root) as it:
            for entry in it:
                info = entry.stat(follow_symlinks=False)
                entries.append({'name': entry.name, 'size': info.st_size, 'is_dir': entry.is_dir(follow_symlinks=False),
                                'is_symlink': entry.is_symlink()})
        row['entries'] = sorted(entries, key=lambda e: e['name'])
    except OSError as exc:
        row.update(entries=None, error='%s: %s' % (type(exc).__name__, exc.strerror))
    emit(row)


def main(plan, allow_import_torch):
    problems = check_plan(plan)
    if problems:
        emit({'kind': 'refused', 'problems': problems})
        return 3
    emit({'kind': 'env', 'interpreter': sys.executable, 'python_version': sys.version, 'platform': platform.platform(),
          'purelib': sysconfig.get_paths()['purelib'], 'allow_import_torch': allow_import_torch,
          'flags': {'dont_write_bytecode': sys.dont_write_bytecode, 'isolated': sys.flags.isolated}})
    read_packages(plan['packages'])
    hash_listed('site_file', sysconfig.get_paths()['purelib'], plan['site_files'])
    hash_listed('source_file', '', plan['source_files'])
    for root in plan['roots']:
        list_root(root)
    if allow_import_torch:
        os.environ['CUDA_VISIBLE_DEVICES'] = ''
        import torch
        emit({'kind': 'torch_import', 'version': torch.__version__, 'compiled_cuda': torch.version.cuda,
              'compiled_cudnn': torch.backends.cudnn.version()})
    heavy = sorted(m for m in ('torch', 'pytorch_lightning', 'lightning', 'h5py') if m in sys.modules)
    emit({'kind': 'done', 'heavy_modules_imported': heavy})
    if not allow_import_torch and heavy:
        return 4
    return 0


sys.exit(main(PLAN, ALLOW_IMPORT_TORCH))  # noqa: F821  (both names are prepended by run_env_read.py)
