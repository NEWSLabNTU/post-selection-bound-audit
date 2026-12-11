nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits -i 1 </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
exec /usr/bin/timeout 20s python3 -I -B -S - <<'PY'
import base64
import hashlib
import json
import os
from pathlib import Path

root = Path('/home/thsxw/cl417_exposure/cl799_train_20261130_01')
if root.resolve(strict=True) != root or root.stat().st_uid != os.getuid():
    raise ValueError('not the bound CL799 output root')
pair = json.loads((root / 'ledgers.pass.json').read_bytes())
cache = json.loads((root / 'cache.pass.json').read_bytes())
if pair['status'] != 'P4_P5_PASS' or cache['status'] != 'P3_PASS':
    raise ValueError('terminal receipts do not prove P3–P5')
files = {'cache/HEADER.json': cache['raw_header_sha256'],
         'M_X/ledger/HEADER.json': pair['ledgers']['X']['header_sha256'],
         'M_Y/ledger/HEADER.json': pair['ledgers']['Y']['header_sha256']}
for name, expected in files.items():
    obj = root / name
    if obj.resolve(strict=True) != obj or obj.stat().st_size > 1024 * 1024:
        raise ValueError(f'noncanonical or oversized header: {name}')
    raw = obj.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(f'header bytes differ: {name}')
    print('HEADER_PRODUCT', json.dumps({'relative_path': name, 'sha256': expected,
          'base64': base64.b64encode(raw).decode('ascii')}, sort_keys=True), flush=True)
print('CL799_HEADERS_COMPLETE', flush=True)
PY
