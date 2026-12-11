"""Read the actual sender's per-tensor receipt for the fixed copied smoke checkpoint."""

import hashlib

from fetch_real_smoke_checkpoint_pc import CHECKPOINT
from run_smoke_118 import HERE, INTERPRETER, load


def main():
    body = f'''import hashlib, json, sys
from pathlib import Path
path = Path({CHECKPOINT + '.tensor_digests.json'!r})
if path.resolve(strict=True) != path:
    raise ValueError('Sender tensor receipt path is not canonical')
raw = path.read_bytes()
if json.loads(raw)['checkpoint'] != {CHECKPOINT!r}:
    raise ValueError('Sender tensor receipt names another checkpoint')
sys.stdout.buffer.write(raw)
sys.stdout.buffer.flush()
print('TENSOR_RECEIPT_SHA256', hashlib.sha256(raw).hexdigest(), file=sys.stderr)
'''.encode()
    records = HERE / 'records/pc_sender_tensor_receipt_118'
    records.mkdir()
    with (records / 'request.py').open('xb') as handle:
        handle.write(body)
    client = load()
    client.RECORDS = records
    client.logged('118', ['nvidia-smi'], 'first_nvidia_smi.txt')
    client.logged('118', [INTERPRETER, '-I', '-B', '-'], 'remote.txt', body,
                  ('request.py', hashlib.sha256(body).hexdigest()), capture_name='tensor_digests.json', timeout=120)
    raw = (records / 'tensor_digests.json').read_bytes()
    print('SENDER_TENSOR_RECEIPT_PC', len(raw), hashlib.sha256(raw).hexdigest())


if __name__ == '__main__':
    main()
