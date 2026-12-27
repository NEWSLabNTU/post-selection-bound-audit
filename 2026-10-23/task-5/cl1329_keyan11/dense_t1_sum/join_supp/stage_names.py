"""List the file names (not contents) that stage241.sh of DenseTNT-CL1330-T1-a01 placed under the 241 base.
Usage: stage_names.py <stage241.sh>. Prints name, size and sha256 of each payload entry; reads only that script."""
import base64
import hashlib
import json
import re
import sys
import zlib

text = open(sys.argv[1], encoding='utf-8').read()
m = re.search(r"\bpayload\s*=\s*'([A-Z2-7=]+)'", text)
if not m:
    m = re.search(r"payload\s*=\s*\"([A-Z2-7=]+)\"", text)
if not m:
    print('payload assignment not found')
    sys.exit(1)
data = json.loads(zlib.decompress(base64.b32decode(m.group(1))))
print('entries', len(data))
for n in sorted(data):
    b = base64.b64decode(data[n], validate=True)
    print(n, len(b), hashlib.sha256(b).hexdigest())
