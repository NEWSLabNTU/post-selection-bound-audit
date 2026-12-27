"""Write a model's response-table summary.json from a 241 call record (research 11, 2026-12-25; as
..\\ndp_delivery\\unpack_summary_01.py, with the record, the digest and the output as arguments).
Takes the base64 between BEGIN_SUMMARY_B64 and END_SUMMARY_B64, decodes it, requires the digest the 241 run printed,
writes the output (new file only).  Not for DenseTNT (its summary goes only through the owner-only custody).
usage: python -I -B unpack_summary_model_01.py <call record> <sha256> <output file>"""
import base64
import hashlib
import json
import sys
from pathlib import Path

src, want, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
lines = src.read_text(encoding='utf-8').splitlines()
i = lines.index('BEGIN_SUMMARY_B64')
j = lines.index('END_SUMMARY_B64')
assert j == i + 2, (i, j)
raw = base64.b64decode(lines[i + 1], validate=True)
got = hashlib.sha256(raw).hexdigest()
if got != want:
    raise SystemExit('HOLD digest %s' % got)
if json.loads(raw).get('model') == 'DenseTNT':
    raise SystemExit('HOLD DenseTNT')
with open(out, 'xb') as f:
    f.write(raw)
print('WROTE', out.name, len(raw), hashlib.sha256(out.read_bytes()).hexdigest())
