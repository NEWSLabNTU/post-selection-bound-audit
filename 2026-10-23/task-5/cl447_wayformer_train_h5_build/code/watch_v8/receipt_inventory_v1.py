#!/usr/bin/env python3
"""CL447, ruling CL551 section 2 item 3: the completion count comes from receipts checked batch by batch.  Local, read-only.

For each batch with a PASS row in the newest poll's progress:
  bound   a local copy of that attempt's receipt has the row's batch id, attempt and SHA-256 (observed, expected printed)
  items17 a named saved output holds verify_receipt_v1's RECEIPT_CHECK CHECKS_PASS for that batch and that attempt, with
          that receipt's SHA-256 on its R1 line
  config  which local deploy file has the SHA-256 the receipt names (printed only, judged by nobody)
Not compared: the receipts' content; the bytes on 243; batches with no PASS row.

argv: <cl447 dir> <newest poll .b64> <local runtime dir> <saved 17-item output>...
exit 0 every PASS row is bound (items17 is only counted), 1 not
"""
import base64
import glob
import hashlib
import io
import json
import os
import re
import sys
import tarfile

sys.dont_write_bytecode = True
B, POLL, LOCAL = sys.argv[1:4]
SAVED = sys.argv[4:]
with open(POLL, 'rb') as f:
    blob = base64.b64decode(max(f.read().splitlines(), key=len), validate=True)
with tarfile.open(fileobj=io.BytesIO(blob)) as t:
    files = {x.name: t.extractfile(x).read() for x in t if x.isfile()}
configs = {}
for p in glob.glob(os.path.join(glob.escape(os.path.join(B, 'deploy')), 'wf_config_v*.json')):
    with open(p, 'rb') as f:
        configs[hashlib.sha256(f.read()).hexdigest()] = os.path.basename(p)
checked = {}
for p in SAVED:
    text = open(os.path.join(B, p), encoding='utf-8', errors='replace').read().replace('\r', '')
    if re.search(r'^RECEIPT_CHECK CHECKS_PASS checks=17$', text, re.M):
        m = re.search(r'^BATCH (train-s02-batch-00\d\d) attempt=(\d+) ', text, re.M)
        r1 = re.search(r'^R1 progress line +OK ([0-9a-f]{64})', text, re.M)
        if m and r1:
            checked[m.group(1), int(m.group(2)), r1.group(1)] = p
rows = [json.loads(x) for x in files['runtime/progress.jsonl'].decode('utf-8').split('\n') if x.strip()]
rows = sorted((r for r in rows if re.match(r'^train-s02-batch-00\d\d$', r.get('batch', '')) and r.get('status') == 'PASS'),
              key=lambda r: r['batch'])
bound = items = bad = 0
without = []
for r in rows:
    rel = '%s/attempt-%d/BATCH_RECEIPT.json' % (r['batch'], r['attempt'])
    data, source = files.get('runtime/' + rel), 'poll'
    if data is None and os.path.isfile(os.path.join(B, LOCAL, rel)):
        with open(os.path.join(B, LOCAL, rel), 'rb') as f:
            data, source = f.read(), LOCAL
    if data is None:
        bad += 1
        print('%s a%d STOP no local receipt' % (r['batch'][-4:], r['attempt']))
        continue
    d, sha = json.loads(data.decode('utf-8')), hashlib.sha256(data).hexdigest()
    seen, want = (d.get('batch_id'), d.get('attempt'), sha), (r['batch'], r['attempt'], r.get('receipt_sha256'))
    ok = seen == want
    bound += ok
    bad += not ok
    full = checked.get(want)
    items += bool(full)
    if not full:
        without.append(r['batch'][-4:])
    print('%s a%d bound=%-4s items17=%-4s config=%s from=%s observed=%s:%s:%s expected=%s:%s:%s' % (
        r['batch'][-4:], r['attempt'], 'OK' if ok else 'STOP', 'YES' if full else 'NONE',
        configs.get(d.get('config_sha256'), 'not found locally'), source,
        seen[0][-4:], seen[1], seen[2], want[0][-4:], want[1], want[2]))
print('COUNT progress_PASS=%d receipt_bound=%d items17=%d (of 20)' % (len(rows), bound, items))
print('WITHOUT_ITEMS17 %s' % without)
print('INVENTORY %s' % ('STOP' if bad or not rows else 'CHECKS_PASS'))
sys.exit(1 if bad or not rows else 0)
