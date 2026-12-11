"""Read the two retained pre-Supplement-05 failed invocation traces."""

import base64
import hashlib
import json
import zlib
from pathlib import Path


ROOT = Path('/home/thsxw/mtr_formal_118/smoke_v1/control')
for name in ('trace_a.txt', 'trace_a_r2.txt'):
    raw = (ROOT / name).read_bytes()
    compressed = zlib.compress(raw, 9)
    print(json.dumps({'file': name, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(),
                      'zlib_sha256': hashlib.sha256(compressed).hexdigest(),
                      'zlib_base64': base64.b64encode(compressed).decode()}, sort_keys=True), flush=True)
