#!/usr/bin/env python3
"""CL711 step 0: write the deployed base_dataset.py bytes (c190bd89, the copy imported on 243 and 142; bytes kept in
142 receipt cl471 #0158 FIXTURE) to a local record so line numbers can be quoted from the server's copy.
Output is a new file (mode 'xb'); its SHA must equal c190bd89...; printed.
usage: python extract_deployed_base_dataset.py OUT_FILE
"""
import base64
import hashlib
import json
import sys
from pathlib import Path

T5 = Path(__file__).resolve().parents[2]
receipt = T5 / 'cl471_wayformer_training/remote/ssh142_log/0158_10.2.15.142/stdout.txt'
want = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
rows = receipt.read_text(encoding='utf8').splitlines()
fx = [json.loads(l.partition(' ')[2]) for l in rows if l.startswith('FIXTURE ')]
fx = [f for f in fx if f['path'] == 'unitraj/datasets/base_dataset.py']
assert len(fx) == 1, len(fx)
dep = base64.b64decode(fx[0]['bytes_b64'], validate=True)
got = hashlib.sha256(dep).hexdigest()
print('RECEIPT_SHA', hashlib.sha256(receipt.read_bytes()).hexdigest())
print('DEPLOYED observed', got, 'expected', want, 'MATCH' if got == want else 'MISMATCH')
assert got == want
with open(sys.argv[1], 'xb') as f:
    f.write(dep)
print('WROTE', sys.argv[1], len(dep), 'bytes', dep.count(b'\n'), 'newlines', dep.count(b'\r'), 'CR')
