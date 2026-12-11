import hashlib, sys
from pathlib import Path
path = Path('/home/thsxw/mtr_formal_118/smoke_v1/runs/cl829-smoke-118-a-supp05/checkpoints/epoch=001-b38e54188312d4819.ckpt')
def digest():
    value = hashlib.sha256()
    with path.open('rb') as source:
        for block in iter(lambda: source.read(2**20), b''):
            value.update(block)
    return value.hexdigest()
if path.resolve(strict=True) != path or path.stat().st_size != 783998301 or digest() != 'eaa3d9d08235bf2ca86a31bd18b0c222e2a9c56a4ab5229fecd47d0c1228a507':
    raise ValueError('The completed smoke checkpoint changed')
with path.open('rb') as source:
    for block in iter(lambda: source.read(2**20), b''):
        sys.stdout.buffer.write(block)
sys.stdout.buffer.flush()
if digest() != 'eaa3d9d08235bf2ca86a31bd18b0c222e2a9c56a4ab5229fecd47d0c1228a507':
    raise ValueError('Source checkpoint changed during transfer')
