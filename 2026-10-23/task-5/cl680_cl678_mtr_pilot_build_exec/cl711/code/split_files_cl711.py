#!/usr/bin/env python3
"""CL711 (copy of CL680 code/split_files.py 2800452b with the server root as an argument): split a saved s15 fetch stdout into its files (blocks 'BEGIN_FILE <rel>' .. 'END_FILE <rel>') and check each
against the sha256sum line the server printed for the same path.  OUT_DIR must not exist.
usage: python split_files_cl711.py STDOUT_TXT EXPECTED_STDOUT_SHA OUT_DIR SERVER_ROOT_WITH_SLASH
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
root = sys.argv[4]
server = {p[len(root):]: s for s, p in re.findall(r'^([0-9a-f]{64})  (\S+)$', text, re.M) if p.startswith(root)}
blocks = re.findall(r'^BEGIN_FILE (\S+)\n(.*?)END_FILE \1$', text, re.S | re.M)
out.mkdir()
ok = True
for rel, body in blocks:
    b = body.encode('utf-8')
    h = hashlib.sha256(b).hexdigest()
    s = server.get(rel, 'NOT_LISTED')
    print('FILE %s observed %s server %s %s' % (rel, h, s, 'MATCH' if h == s else 'MISMATCH'))
    ok &= h == s
    dst = out / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(b)
print('BLOCKS', len(blocks), 'ALL_MATCH' if ok else 'SOME_MISMATCH')
sys.exit(0 if ok else 1)
