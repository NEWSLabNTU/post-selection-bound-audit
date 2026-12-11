nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -eu
test "$(id -u)" = 1000090
exec /usr/bin/timeout 100s python3 -I -B -S - <<'PY'
import base64
import gzip
import hashlib
import json
import os
from pathlib import Path
import socket

host = socket.gethostname().split('.')[0]
selection = Path('/mnt/disk1/thsxw/cl417_exposure/cl799_train_20261130_01')
cache_build = Path('/home/thsxw/cl799_train_cache_20261130_01')
ledger = Path('/home/thsxw/cl417_exposure/cl799_train_20261130_01')
limit = 32 * 1024**2


def read(root, name):
    file = root / name
    if (root.resolve(strict=True) != root or root.stat().st_uid != os.getuid() or
            file.resolve(strict=True) != file or not file.is_file() or file.stat().st_size > limit):
        raise ValueError(f'unbound or oversized product: {file}')
    return file.read_bytes()


def publish(prefix, root, filenames):
    for name in filenames:
        raw = read(root, name)
        compressed = gzip.compress(raw, compresslevel=5, mtime=0)
        key = f'{prefix}/{name}'
        header = dict(name=key, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(),
                      gzip_bytes=len(compressed), gzip_sha256=hashlib.sha256(compressed).hexdigest())
        print('CLOSEOUT_PRODUCT', json.dumps(header, sort_keys=True), flush=True)
        for start in range(0, len(compressed), 3072):
            print('PRODUCT_DATA', base64.b64encode(compressed[start:start + 3072]).decode('ascii'))
        print('CLOSEOUT_END', key, flush=True)


if host == 'newslab-server243':
    qualified = json.loads(read(selection, 'selection.pass.json'))
    built = json.loads(read(cache_build, 'cache.pass.json'))
    if qualified['status'] != 'P1_PASS' or built['status'] != 'P3_PASS':
        raise ValueError('243 terminal proofs are incomplete')
    if built['window_list_sha256'] != qualified['sha256']['windows.csv']:
        raise ValueError('243 products bind different window lists')
    publish('selection', selection, ('selection.pass.json', 'selection.stdout.txt', 'selection.stderr.txt'))
    publish('cache_build', cache_build, ('cache.pass.json', 'cache.stdout.txt', 'cache.stderr.txt',
            'cl131_cache.stdout.txt', 'cl131_cache.stderr.txt'))
elif host == 'newslab-server-241':
    pair = json.loads(read(ledger, 'ledgers.pass.json'))
    if pair['status'] != 'P4_P5_PASS':
        raise ValueError('241 terminal proof is incomplete')
    publish('ledger', ledger, ('cache/HEADER.json', 'membership.pass.json', 'ledgers.pass.json',
            'ledger_pair.stdout.txt', 'ledger_pair.stderr.txt', 'train_a3_windows.txt'))
    for arm in ('M_X', 'M_Y'):
        publish('ledger', ledger, tuple(f'{arm}/{name}' for name in (
            'ledger/HEADER.json', 'ledger.pass.json', 'ledger.stdout.txt', 'ledger.stderr.txt',
            'checks.pass.json', 'checks.stdout.txt', 'checks.stderr.txt', 'invariants.json')))
else:
    raise ValueError(f'unbound closeout host: {host}')
print('CL799_CLOSEOUT_RECORDS_COMPLETE', flush=True)
PY
