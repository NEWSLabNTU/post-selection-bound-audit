"""Read and compress the three complete reference-smoke file-access traces."""

import base64
import hashlib
import json
import zlib
from pathlib import Path


ROOT = Path('/home/thsxw/mtr_formal_118/smoke_v1/control')
for label in 'abc':
    name = 'reference_smoke_' + label + '_r2_trace.txt'
    raw = (ROOT / name).read_bytes()
    compressed = zlib.compress(raw, 9)
    print(json.dumps({'file': name, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(),
                      'zlib_sha256': hashlib.sha256(compressed).hexdigest(),
                      'zlib_base64': base64.b64encode(compressed).decode()}, sort_keys=True), flush=True)
