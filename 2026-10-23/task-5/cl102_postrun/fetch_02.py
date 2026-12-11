#!/usr/bin/env python3
"""CL102 fetch_02: read result.json and log.jsonl of the I/O diagnostic to their ends, read-only, and print one JSON line:
for each file its path, byte count, SHA-256 and full text.  Opens nothing for writing; runs no other command."""
import hashlib
import json

D = '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL102_io_diag/'
rows = []
for name in ('result.json', 'log.jsonl'):
    with open(D + name, 'rb') as fh:
        data = fh.read()
    rows.append({'path': D + name, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(), 'text': data.decode('utf-8')})
print(json.dumps(rows))  # ASCII only (ensure_ascii default), so the remote locale cannot change the bytes
