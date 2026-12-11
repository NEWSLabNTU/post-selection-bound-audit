#!/usr/bin/env python3
"""CL680 (v2 of split_fetch.py 3921f5c4: measure block ends with one newline, see records/split_fetch_diag.txt): split a saved s7 fetch stdout into measure.json / samples.jsonl and check each against the SHA the server
printed for the same file (sha256sum lines at the top).  OUT_DIR must not exist.
usage: python split_fetch.py STDOUT_TXT EXPECTED_STDOUT_SHA OUT_DIR
"""
import hashlib
import re
import sys
from pathlib import Path

src, want, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
raw = src.read_bytes()
got = hashlib.sha256(raw).hexdigest()
print('STDOUT_SHA observed %s expected %s %s' % (got, want, 'MATCH' if got == want else 'MISMATCH'))
assert got == want
text = raw.decode('utf-8')
server = {Path(p).name: s for s, p in re.findall(r'^([0-9a-f]{64})  (\S+)$', text, re.M)}
blocks = {'measure.json': re.search(r'^BEGIN_MEASURE\n(.*?)\nEND_MEASURE$', text, re.S | re.M).group(1),
          'samples.jsonl': re.search(r'^BEGIN_SAMPLES\n(.*?)END_SAMPLES$', text, re.S | re.M).group(1)}
out.mkdir()
ok = True
for name, body in blocks.items():
    b = body.encode('utf-8')
    h = hashlib.sha256(b).hexdigest()
    print('FILE %s observed %s server %s %s' % (name, h, server[name], 'MATCH' if h == server[name] else 'MISMATCH'))
    ok &= h == server[name]
    (out / name).write_bytes(b)
sys.exit(0 if ok else 1)
