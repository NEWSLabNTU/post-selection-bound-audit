"""Takes the saved outputs of fetch243_s0_0N.sh, writes data/s0_243/<files>, all new, and checks every digest. Usage: unpack243.py <saved output> ..."""
import base64, gzip, hashlib, re, sys
from pathlib import Path
D = Path(__file__).resolve().parents[1] / 'data/s0_243'
for a in sys.argv[1:]:
    t = Path(a).read_bytes().decode('utf-8', 'replace').replace('\r\n', '\n'); want = dict((n, d) for d, n in re.findall(r'^SHA ([0-9a-f]{64})  (\S+)$', t, re.M)); got = re.findall(r'^FILE (\S+)\n(.*?)\nENDFILE$', t, re.M | re.S); assert [g[0] for g in got if g[0] in want] == list(want) and len(want) >= 1, (a, list(want)); print('not there yet', [g[0] for g in got if g[0] not in want])
    for n, b in [g for g in got if g[0] in want]:
        raw = gzip.decompress(base64.b64decode(''.join(b.split()))); assert hashlib.sha256(raw).hexdigest() == want[n], n; p = D / n.replace('runs/', '').replace('_t1/', '/'); p.parent.mkdir(parents=True, exist_ok=True); p.open('xb').write(raw); print('OK', want[n], len(raw), p.relative_to(D))
