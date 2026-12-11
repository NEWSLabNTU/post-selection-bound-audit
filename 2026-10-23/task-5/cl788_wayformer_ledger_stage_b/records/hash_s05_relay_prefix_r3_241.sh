#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from hashlib import sha256
import json
from pathlib import Path

path = Path('/home/thsxw/cl788/full01_20261130_s05/full/history_cache.tar')
observed = path.stat().st_size
model_bytes = 4564572160
print(f'CL788_ARCHIVE_SIZE observed={observed} expected={model_bytes}', flush=True)
if observed != model_bytes:
    raise ValueError('archive size differs from the completed transfer')
prefix = 3594942464
remaining, checksum = prefix, sha256()
with path.open('rb') as handle:
    while remaining:
        block = handle.read(min(remaining, 4 << 20))
        if not block:
            raise ValueError('archive ended inside the prefix')
        checksum.update(block)
        remaining -= len(block)
print('CL788_RELAY_PREFIX', json.dumps(dict(bytes=prefix, sha256=checksum.hexdigest()), sort_keys=True))
CL788_PY
