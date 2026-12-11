#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from hashlib import sha256
import json
from pathlib import Path

base = Path('/tmp3/thsxw_wf/cl788/full01_20261130_s05/full')
if not base.is_dir() or base.resolve() != base:
    raise ValueError('target is not the bound receive directory')

def probe(name, limit):
    path = base / name
    if path.is_symlink():
        raise ValueError('target must be a regular file')
    if not path.exists():
        return dict(present=False, size=0, sha256=None)
    if not path.is_file():
        raise ValueError('target must be a regular file')
    original = path.stat()
    if original.st_size > limit:
        raise ValueError('target exceeds its registered limit')
    digest = sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(4 << 20), b''):
            digest.update(block)
    final = path.stat()
    if (original.st_size, original.st_mtime_ns, original.st_ino) != (final.st_size, final.st_mtime_ns, final.st_ino):
        raise ValueError('target changed during the fingerprint read')
    return dict(present=True, size=final.st_size, sha256=digest.hexdigest())

results = {name: probe(name, limit) for name, limit in (
    ('history_cache.tar', 4564572160),
    ('history_cache.receipt.json', 1048576),
    ('cache_build_241.receipt.json', 1048576),
)}
print('CL788_DESTINATION_RELAY', json.dumps(results, sort_keys=True))
CL788_PY
