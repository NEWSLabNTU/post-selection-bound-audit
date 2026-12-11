nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server243
test "$(id -u)" = 1000090
exec /usr/bin/timeout 40s python3 -I -B -S - <<'PY'
import base64
import gzip
import hashlib
import json
import os
from pathlib import Path

root = Path('/mnt/disk1/thsxw/cl417_exposure/cl799_train_20261130_01')
if root.resolve(strict=True) != root or root.stat().st_uid != os.getuid():
    raise ValueError('not the bound selection root')
files = {}
for name in ('selection.pass.json', 'WINDOWS.jsonl', 'windows.csv'):
    p = root / name
    if p.resolve(strict=True) != p or not p.is_file() or p.stat().st_size > 64 * 1024**2:
        raise ValueError(f'noncanonical or oversized output: {p}')
    files[name] = p.read_bytes()
receipt = json.loads(files['selection.pass.json'])
if receipt['status'] != 'P1_PASS':
    raise ValueError('not a passed selection')
for name, sha in receipt['sha256'].items():
    if hashlib.sha256(files[name]).hexdigest() != sha:
        raise ValueError(f'output digest differs: {name}')
print('CL799_SELECTION_PRODUCT_DIGESTS', json.dumps({name: hashlib.sha256(raw).hexdigest()
                                                   for name, raw in files.items()}, sort_keys=True), flush=True)
for name, raw in files.items():
    compressed = gzip.compress(raw, compresslevel=5, mtime=0)
    print('PRODUCT_START', name, len(raw), len(compressed), hashlib.sha256(compressed).hexdigest(), flush=True)
    for start in range(0, len(compressed), 3072):
        print('PRODUCT_DATA', base64.b64encode(compressed[start:start + 3072]).decode('ascii'))
    print('PRODUCT_END', name, flush=True)
print('CL799_SELECTION_PRODUCTS_COMPLETE', flush=True)
PY
