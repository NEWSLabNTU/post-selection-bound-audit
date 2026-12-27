"""Write the two NDPNet T1 rejoin export outputs from the 241 call records into this folder (research 11, 2026-12-25).
The export is the designed reading path (recommendation 9b416fa3 section 2 item 6: "判读仍走原来的导出路径").
  ..\\l241\\stage2_01_call02.txt (ssh #11527): the line 'NDPX {...}' after '== export'; the file x4/ndpx4.out on 241
     is that line plus LF, 89503 bytes, sha256 0958dcc6... (printed on the '== export bytes' line of the same record).
  ..\\l241\\stage3b_01_call01.txt (ssh #11541): the line 'NDPXP {...}' after '== export'; x4/ndpxp2.out, 66733 bytes,
     sha256 65023a5b... (the 'VALUES rc=0 bytes ... sha ...' line).
Each output is rebuilt as line + LF, its size and digest compared with the record's own line, and written (new file
only) as NDPX4_OUT_<attempt>-rejoin.txt and NDPXP2_OUT_<attempt>-rejoin.txt; the JSON after the prefix is parsed and
its top-level keys printed (no value).
usage: python -I -B unpack_exports_01.py"""
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
L = HERE.parent / 'l241'
sha = lambda b: hashlib.sha256(b).hexdigest()
JOBS = (('stage2_01_call02.txt', 'NDPX ', r'^== export bytes (\d+) sha ([0-9a-f]{64})$',
         'NDPX4_OUT_NDPNet-CL1330-T1-a01-rejoin.txt'),
        ('stage3b_01_call01.txt', 'NDPXP ', r'^VALUES rc=0 bytes (\d+) sha ([0-9a-f]{64})$',
         'NDPXP2_OUT_NDPNet-CL1330-T1-a01-rejoin.txt'))
for rec, prefix, pat, out in JOBS:
    lines = (L / rec).read_bytes().decode('utf-8').splitlines()   # the PC record has CRLF ends (ssh_log text mode)
    meta = [m for m in (re.match(pat, x) for x in lines) if m]
    assert len(meta) == 1, (rec, 'meta', len(meta))
    size, want = int(meta[0].group(1)), meta[0].group(2)
    i = lines.index('== export')
    body = [x for x in lines[i + 1:] if x.startswith(prefix)]
    assert len(body) == 1, (rec, 'body', len(body))
    b = (body[0] + '\n').encode('utf-8')
    if len(b) != size or sha(b) != want:
        raise SystemExit('HOLD %s size %d/%d sha %s' % (rec, len(b), size, sha(b)))
    with open(HERE / out, 'xb') as f:
        f.write(b)
    d = json.loads(body[0][len(prefix):])
    print('WROTE', out, len(b), sha((HERE / out).read_bytes()))
    print('KEYS', out, sorted(d))
