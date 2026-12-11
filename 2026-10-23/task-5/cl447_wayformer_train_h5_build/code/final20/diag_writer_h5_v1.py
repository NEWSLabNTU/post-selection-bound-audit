#!/usr/bin/env python3
"""CL447 final table, diagnostic for the first run's crash (final_table_v1.py line 136, d['writer']['h5'] is None):
prints raw values only, no judgement.  For every progress row: batch, attempt, status, receipt source, type of
writer.h5, writer keys, and the receipt's top-level keys that hold an H5 SHA.  Same three receipt sources as the table.
argv: <cl447 dir> <poll .b64> <local runtime dir> <fetched 0020 file>"""
import base64
import io
import json
import os
import sys
import tarfile

sys.dont_write_bytecode = True
B, POLL, LOCAL, FETCHED = sys.argv[1:5]


def tar_files(path):
    blob = base64.b64decode(max(open(path, 'rb').read().splitlines(), key=len), validate=True)
    with tarfile.open(fileobj=io.BytesIO(blob)) as t:
        return {x.name: t.extractfile(x).read() for x in t if x.isfile()}


poll, fetched = tar_files(os.path.join(B, POLL)), tar_files(os.path.join(B, FETCHED))
for r in [json.loads(l) for l in poll['runtime/progress.jsonl'].decode().splitlines() if l.strip()]:
    rel = '%s/attempt-%d/BATCH_RECEIPT.json' % (r['batch'], r['attempt'])
    p = os.path.join(B, LOCAL, rel)
    raw, src = (open(p, 'rb').read(), 'local') if os.path.isfile(p) else (
        (poll['runtime/' + rel], 'poll') if 'runtime/' + rel in poll else (fetched.get('runtime/' + rel), 'fetched'))
    d = json.loads(raw) if raw else {}
    w = d.get('writer') if isinstance(d.get('writer'), dict) else {}
    print(r['batch'], r['attempt'], r['status'], src, 'writer.h5=%s' % json.dumps(w.get('h5'))[:120],
          'writer_keys=%s' % sorted(w), 'h5_sha256_rehashed=%s' % json.dumps(d.get('h5_sha256_rehashed'))[:80],
          'manifest_sha256=%s' % str(d.get('manifest_sha256'))[:16])
