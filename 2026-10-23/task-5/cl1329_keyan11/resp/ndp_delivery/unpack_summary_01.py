"""Write the NDPNet response-table summary.json from the 241 call record into this folder (research 11, 2026-12-25).
Takes the base64 between the markers in resp\\l241\\resp_ndp_fetch_summary_01_call01.txt, decodes it, requires the
digest the 241 run printed (2acf3cb6..., ssh_log #11517), writes summary_ndpnet_20261225.json (new file only).
usage: python -I -B unpack_summary_01.py"""
import base64, hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / 'l241' / 'resp_ndp_fetch_summary_01_call01.txt'
WANT = '2acf3cb63d4069daaeaa926fff36b0ffd270d23e6f3c4d2ba5b903383dfed8fa'
lines = SRC.read_text(encoding='utf-8').splitlines()
i = lines.index('BEGIN_SUMMARY_B64')
j = lines.index('END_SUMMARY_B64')
assert j == i + 2, (i, j)
raw = base64.b64decode(lines[i + 1], validate=True)
got = hashlib.sha256(raw).hexdigest()
if got != WANT:
    raise SystemExit('HOLD digest %s' % got)
out = HERE / 'summary_ndpnet_20261225.json'
with open(out, 'xb') as f:
    f.write(raw)
print('WROTE', out.name, len(raw), hashlib.sha256(out.read_bytes()).hexdigest())
