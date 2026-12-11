#!/usr/bin/env bash
set -eu
exec /usr/bin/nice -n 19 /usr/bin/ionice -c 3 /usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

seed = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261006')
receipt = seed/'formal.gpu.json'
raw = receipt.read_bytes()
doc = json.loads(raw)
batches = doc['forward_batches']
if doc['status']!='pass' or doc['cuda_visible']!='MIG-1f985427-c4d5-5325-8248-9d6294931ce8':
    raise ValueError('expected a passing formal GPU receipt on the registered card')
if not batches or max(row['actions'] for row in batches)!=128:
    raise ValueError('expected the formal batch-128 measurements')
print('CL807_GPU_MEMORY_BASIS',json.dumps(dict(
    time=datetime.now().astimezone().isoformat(timespec='seconds'),
    seed=20261006,source=str(receipt),sha256=sha256(raw).hexdigest(),
    batches=len(batches),batch_max=max(row['actions'] for row in batches),
    peak_allocated_bytes=max(row['peak_allocated_bytes'] for row in batches),
    peak_reserved_bytes=max(row['peak_reserved_bytes'] for row in batches),
    max_batch128_reserved_bytes=max(row['peak_reserved_bytes'] for row in batches if row['actions']==128),
    actions=doc['actions'],card=doc['cuda_visible']),sort_keys=True),flush=True)
CL807_PY
