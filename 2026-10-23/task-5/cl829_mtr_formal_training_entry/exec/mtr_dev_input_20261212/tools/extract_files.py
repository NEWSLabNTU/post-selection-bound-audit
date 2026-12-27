"""Take the FILE blocks (xz + base64) out of a saved stdout and write them with their digests checked.  usage: extract_files.py STDOUT.txt OUT_DIR"""
import base64
import hashlib
import lzma
import sys
from pathlib import Path

lines = Path(sys.argv[1]).read_text(encoding='utf-8').splitlines()
out = Path(sys.argv[2])
for i, line in enumerate(lines):
    if line.startswith('FILE '):
        _, name, want = line.split()
        data = lzma.decompress(base64.b64decode(lines[i + 1]))
        if hashlib.sha256(data).hexdigest() != want or '..' in name:
            sys.exit('REFUSED ' + name)
        (out / name).parent.mkdir(parents=True, exist_ok=True)
        (out / name).write_bytes(data)
        print('WROTE', name, want)
