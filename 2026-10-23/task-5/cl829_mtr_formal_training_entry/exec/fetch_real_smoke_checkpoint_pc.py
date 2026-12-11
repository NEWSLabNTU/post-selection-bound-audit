"""Read a fixed completed 118 smoke checkpoint as binary for CPU archive compatibility."""

import hashlib
import shutil

from run_smoke_118 import HERE, INTERPRETER, load


CHECKPOINT = '/home/thsxw/mtr_formal_118/smoke_v1/runs/cl829-smoke-118-a-supp05/checkpoints/epoch=001-b38e54188312d4819.ckpt'
EXPECTED = 'eaa3d9d08235bf2ca86a31bd18b0c222e2a9c56a4ab5229fecd47d0c1228a507'


def main():
    if shutil.disk_usage(HERE).free < 783998301 + 20 * (1 << 30):
        raise ValueError('PC archive test lacks its file reservation and free-space floor')
    body = f'''import hashlib, sys
from pathlib import Path
path = Path({CHECKPOINT!r})
def digest():
    value = hashlib.sha256()
    with path.open('rb') as source:
        for block in iter(lambda: source.read(2**20), b''):
            value.update(block)
    return value.hexdigest()
if path.resolve(strict=True) != path or path.stat().st_size != 783998301 or digest() != {EXPECTED!r}:
    raise ValueError('The completed smoke checkpoint changed')
with path.open('rb') as source:
    for block in iter(lambda: source.read(2**20), b''):
        sys.stdout.buffer.write(block)
sys.stdout.buffer.flush()
if digest() != {EXPECTED!r}:
    raise ValueError('Source checkpoint changed during transfer')
'''.encode()
    records = HERE / 'records/pc_real_checkpoint_118'
    records.mkdir()
    with (records / 'request.py').open('xb') as handle:
        handle.write(body)
    client = load()
    client.RECORDS = records
    client.logged('118', ['nvidia-smi'], 'first_nvidia_smi.txt')
    client.logged('118', [INTERPRETER, '-I', '-B', '-'], 'remote.txt', body,
                  ('request.py', hashlib.sha256(body).hexdigest()), capture_name='checkpoint.ckpt', timeout=1200)
    target = records / 'checkpoint.ckpt'
    result = hashlib.sha256(target.read_bytes()).hexdigest()
    print('REAL_SMOKE_CHECKPOINT_PC', target, target.stat().st_size, result)
    if result != EXPECTED:
        raise ValueError('PC received checkpoint bytes differ')


if __name__ == '__main__':
    main()
