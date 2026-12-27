"""Write the files of a BEGIN/base64/END record into NEW_DIR and compare each with the sha256 line printed before it.
usage: python -B unpack_files.py RECORD NEW_DIR"""
import base64
import hashlib
import sys
from pathlib import Path

lines, out, bad, want = Path(sys.argv[1]).read_text(encoding='utf-8').splitlines(), Path(sys.argv[2]), 0, None
out.mkdir(parents=True)
for i, x in enumerate(lines):
    if x.startswith('BEGIN '):
        raw, want = base64.b64decode(lines[i + 1]), lines[i - 1].split()[0]
        ok = hashlib.sha256(raw).hexdigest() == want
        bad += not ok
        (out / (Path(x[6:]).name + '.txt')).write_bytes(raw)
        print('OK' if ok else 'DIFFERS', want, x[6:], len(raw))
sys.exit(bool(bad) or want is None)
