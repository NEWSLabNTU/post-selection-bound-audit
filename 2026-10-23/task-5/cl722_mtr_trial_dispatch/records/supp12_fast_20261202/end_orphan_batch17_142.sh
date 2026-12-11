nvidia-smi -L
set -euo pipefail
/usr/bin/python3 -I -S -B - <<'PY'
import hashlib
import json
import os
import signal
import time
from pathlib import Path

root = Path('/tmp3/thsxw_cl722_supp06_20261129')
receiver = root / 'relay_receipt_142_r4.py'
assert os.getuid() == 1000090 and root.resolve(strict=True) == root
assert hashlib.sha256(receiver.read_bytes()).hexdigest() == 'fabce2b24b5bf2fce7158df718a9c36f897c93e4f2b2443b269a382bceae0e93'
pid = 2935314
process = Path('/proc') / str(pid)
range_receipt = root / 'relay_supp08_v1/train-s02-batch-0017-a1/receipts/0.h5.6308233216.json'
expected = [b'/usr/bin/python3', b'-I', b'-S', b'-B', os.fsencode(receiver), b'chunk', b'train-s02-batch-0017', b'1']
assert not range_receipt.exists()

def unchanged():
    assert process.stat().st_uid == os.getuid()
    args = (process / 'cmdline').read_bytes().rstrip(b'\0').split(b'\0')
    assert args[:-1] == expected
    assert json.loads(args[-1]) == {'name':'0.h5','offset':6308233216,'bytes':134217728,'cap':33554432}
    assert (process / 'wchan').read_text().strip() in ('pipe_read', 'pipe_r')
    assert not range_receipt.exists()

fd = os.pidfd_open(pid)
try:
    unchanged()
    signal.pidfd_send_signal(fd, signal.SIGTERM)
finally:
    os.close(fd)
deadline = time.monotonic() + 10
while process.exists() and time.monotonic() < deadline:
    time.sleep(0.1)
assert not process.exists() and not range_receipt.exists()
print('SUPP12_ORPHAN_RECEIVER_EXIT', pid)
PY
