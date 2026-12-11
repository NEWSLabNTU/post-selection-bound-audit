#!/usr/bin/env python3
"""CL447 supplement 14: store one base64 tar.gz fetched over SSH, unchanged, and unpack it into a new directory.
argv: <stdout file> <archive out> <dir out>; refuses existing outputs and any unsafe member."""
import base64
import hashlib
import io
import os
import sys
import tarfile
line = max(open(sys.argv[1], 'rb').read().splitlines(), key=len)
b = base64.b64decode(line, validate=True)
with open(sys.argv[2], 'xb') as f:
    f.write(b)
os.makedirs(sys.argv[3])
n = 0
for m in tarfile.open(fileobj=io.BytesIO(b)):
    parts = m.name.split('/')
    if m.name.startswith('/') or '..' in parts or not (m.isfile() or m.isdir()):
        print('REFUSED member', m.name)
        sys.exit(2)
for t in [tarfile.open(fileobj=io.BytesIO(b))]:
    for m in t:
        if m.isfile():
            p = os.path.join(sys.argv[3], *m.name.split('/'))
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, 'xb') as f:
                f.write(t.extractfile(m).read())
            n += 1
print('UNPACKED', n, hashlib.sha256(b).hexdigest())
