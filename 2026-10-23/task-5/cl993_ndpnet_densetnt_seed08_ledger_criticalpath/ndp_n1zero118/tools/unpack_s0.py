"""Takes the base64 text of fetch243_s0_07.sh, writes data/formal_s0_20261007.npz and .json, both new, and checks both digests. Usage: unpack_s0.py <saved output>"""
import base64, hashlib, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; t = Path(sys.argv[1]).read_bytes().decode('utf-8', 'replace').replace('\r\n', '\n'); h = lambda b: hashlib.sha256(b).hexdigest()
raw = base64.b64decode(''.join(t.split('B64_START\n')[1].split('B64_END')[0].split())); js = (t[t.index('{\n "seed"'):t.index('\n}\n') + 2]).encode(); d = dict((n, s) for s, n in re.findall(r'^([0-9a-f]{64})  \S+/(formal_s0_20261007\.\w+)$', t, re.M))
assert h(raw) == d['formal_s0_20261007.npz'] == json.loads(js)['npz_sha256'] and h(js) == d['formal_s0_20261007.json'] and len(raw) == 34405020
for n, b in (('npz', raw), ('json', js)): (H / f'data/formal_s0_20261007.{n}').open('xb').write(b); print('OK', n, len(b), h(b))
