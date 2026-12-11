#!/usr/bin/env python3
"""CL447: each fetched receipt is the one its progress row names (finding test-03 of the CL544 trace, re-derived here).

Use: a batch must not be reported as checked on another batch's receipt.  verify_receipt_v1.py takes batch and attempt
from the receipt itself; this compares them, and the receipt's SHA-256, with the progress row at that path.
Compared: every BATCH_RECEIPT.json in the poll's payload against the row of its path's batch and attempt.
Not compared: receipts outside the payload (0001-0009 and 0020); the receipts' content (verify_receipt does that).
argv: <poll .b64>   exit 0 all bound, 1 not
"""
import base64
import hashlib
import io
import json
import re
import sys
import tarfile

sys.dont_write_bytecode = True
PATH = re.compile(r'^runtime/(train-s02-batch-00\d\d)/attempt-(\d+)/BATCH_RECEIPT\.json$')
blob = base64.b64decode(max(open(sys.argv[1], 'rb').read().splitlines(), key=len), validate=True)
with tarfile.open(fileobj=io.BytesIO(blob)) as t:
    files = {x.name: t.extractfile(x).read() for x in t if x.isfile()}
rows = [json.loads(x) for x in files['runtime/progress.jsonl'].decode('utf-8').split('\n') if x.strip()]
bad = n = 0
for name in sorted(files):
    m = PATH.match(name)
    if not m:
        continue
    n += 1
    r = [x for x in rows if x.get('batch') == m.group(1) and x.get('attempt') == int(m.group(2))]
    d, sha = json.loads(files[name]), hashlib.sha256(files[name]).hexdigest()
    ok = len(r) == 1 and d.get('batch_id') == m.group(1) and d.get('attempt') == int(m.group(2)) and d.get('status') == r[0]['status']
    if ok and r[0]['status'] == 'PASS':
        ok = r[0].get('receipt_sha256') == sha
    bad += not ok
    print('%s attempt-%s %-4s %s %s' % (m.group(1), m.group(2), 'OK' if ok else 'STOP', d.get('status'), sha[:16]))
print('RECEIPT_ROWS %s receipts=%d' % ('STOP' if bad or not n else 'CHECKS_PASS', n))
sys.exit(1 if bad or not n else 0)
