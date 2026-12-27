"""Write the code/ entries of the DenseTNT-CL1330-T1-a01 stage payload (stage241.sh, the exact bytes placed on 241)
into a new local folder, for the synthetic walk only. Checks code/FILES.json (sha256 pinned) and that the code/
entries are exactly its members plus FILES.json, each with its listed digest.
usage: extract_code.py <stage241.sh> <new folder> <FILES.json sha256>"""
import base64
import hashlib
import json
import re
import sys
import zlib
from pathlib import Path

text = open(sys.argv[1], encoding='utf-8').read()
out = Path(sys.argv[2])
pin = sys.argv[3]
m = re.search(r"\bpayload\s*=\s*'([A-Z2-7=]+)'", text)
assert m, 'payload'
data = json.loads(zlib.decompress(base64.b32decode(m.group(1))))
code = {n[5:]: base64.b64decode(v, validate=True) for n, v in data.items() if n.startswith('code/')}
files = code['FILES.json']
assert hashlib.sha256(files).hexdigest() == pin, 'FILES.json digest'
members = json.loads(files)
assert set(code) == set(members) | {'FILES.json'}, 'membership'
for n, h in members.items():
    assert hashlib.sha256(code[n]).hexdigest() == h, n
out.mkdir()
for n, b in sorted(code.items()):
    assert '..' not in Path(n).parts and not Path(n).is_absolute()
    f = out / n
    f.parent.mkdir(parents=True, exist_ok=True)
    with open(f, 'xb') as w:
        w.write(b)
print('code entries', len(code), 'bytes', sum(map(len, code.values())), 'FILES.json', pin)
