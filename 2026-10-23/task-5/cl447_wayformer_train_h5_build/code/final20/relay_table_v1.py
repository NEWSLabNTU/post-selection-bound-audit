#!/usr/bin/env python3
"""CL447 final report, relay description (ruling 5e38e682: description only, cause not established): reformat the saved
output of the unchanged relay_rate_v1.py as a markdown table without its 0005 comparison column and its 30% marker
(that line was retired by the ruling), and put each batch's PASS time from 243's final progress.jsonl next to it.
Reformatting only: every number is copied from the two inputs; nothing is judged.
Clocks: PASS is 243's clock (about 176 s behind this machine); start and verified are the CL471 log's own stamps.
argv: <relay_rate output> <poll .b64>"""
import base64
import io
import json
import re
import sys
import tarfile

sys.dont_write_bytecode = True
RATE, POLL = sys.argv[1:3]
blob = base64.b64decode(max(open(POLL, 'rb').read().splitlines(), key=len), validate=True)
with tarfile.open(fileobj=io.BytesIO(blob)) as t:
    prog = [json.loads(x) for x in t.extractfile('runtime/progress.jsonl').read().decode().splitlines() if x.strip()]
passed = {r['batch'][-4:]: r['t'] for r in prog if r['status'] == 'PASS' and r['batch'].startswith('train-')}
print('| batch | PASS (243) | relay start | chunks | median s/GiB | q25 | q75 | mean | median compressed MB | rho_c | not ok | verified |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|')
n = 0
for line in open(RATE, encoding='utf-8').read().splitlines():
    f = line.split()
    m = re.match(r'^train-s02-batch-(00\d\d)-wayformer-full(?:-a\d+)?$', f[0]) if f else None
    if not m:
        continue
    b = m.group(1)
    start, chunks, med, q25, q75, mean, cmb, _vs, rho, fail, ver = f[1:12]
    print('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
        b, passed.get(b, '?'), start, chunks, med, q25, q75, mean, cmb, rho, fail, ver))
    n += 1
print('\nROWS %d (batches whose relay is in the log); PASS batches %d' % (n, len(passed)))
