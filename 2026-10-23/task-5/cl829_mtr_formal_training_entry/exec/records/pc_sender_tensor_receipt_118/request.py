import hashlib, json, sys
from pathlib import Path
path = Path('/home/thsxw/mtr_formal_118/smoke_v1/runs/cl829-smoke-118-a-supp05/checkpoints/epoch=001-b38e54188312d4819.ckpt.tensor_digests.json')
if path.resolve(strict=True) != path:
    raise ValueError('Sender tensor receipt path is not canonical')
raw = path.read_bytes()
if json.loads(raw)['checkpoint'] != '/home/thsxw/mtr_formal_118/smoke_v1/runs/cl829-smoke-118-a-supp05/checkpoints/epoch=001-b38e54188312d4819.ckpt':
    raise ValueError('Sender tensor receipt names another checkpoint')
sys.stdout.buffer.write(raw)
sys.stdout.buffer.flush()
print('TENSOR_RECEIPT_SHA256', hashlib.sha256(raw).hexdigest(), file=sys.stderr)
