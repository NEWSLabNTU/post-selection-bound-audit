"""Decode a fetch output (base64 tar on one line, possibly followed by an [ssh_log] line) into a target dir.
usage: untar_b64.py RAW_FILE OUT_DIR"""
import base64
import io
import os
import sys
import tarfile

raw, out = sys.argv[1], sys.argv[2]
blob = open(raw, 'rb').read()
if blob[:2] in (b'\xff\xfe', b'\xfe\xff'):
    text = blob.decode('utf-16')
else:
    text = blob.decode('utf-8-sig', errors='replace')
lines = [l.strip().lstrip('﻿') for l in text.splitlines() if l.strip()]
b64 = max((l for l in lines if not l.startswith('[ssh_log]')), key=len)
data = base64.b64decode(b64)
os.makedirs(out, exist_ok=True)
with tarfile.open(fileobj=io.BytesIO(data)) as t:
    for m in t.getmembers():
        if m.name.startswith('/') or '..' in m.name:
            raise SystemExit('bad member ' + m.name)
    t.extractall(out)
    print('\n'.join(m.name for m in t.getmembers()))
