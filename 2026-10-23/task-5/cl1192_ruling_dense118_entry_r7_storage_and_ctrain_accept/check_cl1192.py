"""CL1192: my own checks of the stop report cef697cb and the two deliveries. No server. usage: python -I -B check1192.py T5 OUT"""
import base64, difflib, hashlib, io, json, re, sys, tarfile
from pathlib import Path
T5, out = Path(sys.argv[1]), open(sys.argv[2], 'w', encoding='utf-8')
CP = T5 / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'; H = CP / 'cl1187_landed_f4'; R = CP / 'n0_entry/records'
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); out.write(s + '\n')
sha = lambda b: hashlib.sha256(b).hexdigest()
# 1 r4 against r7
r4s = sorted(p for p in (CP / 'n0_entry').glob('n0_ledger_r4.py')); r4 = r4s[0]; r7 = H / 'code/n0_ledger_r7.py'
say('R4', sha(r4.read_bytes()), 'R7', sha(r7.read_bytes()))
d = [x for x in difflib.unified_diff(r4.read_text(encoding='utf-8').splitlines(), r7.read_text(encoding='utf-8').splitlines(), lineterm='', n=0) if x[:1] in '+-' and x[:3] not in ('+++', '---')]
code = [x for x in d if re.search(r'(astype|assert|return|float)', x) and 'r7 ' not in x]
say('DIFF lines', len(d)); [say('  ', x[:170]) for x in code]
t = r7.read_text(encoding='utf-8').splitlines()
for i, x in enumerate(t, 1):
    if re.search(r"<f4|<f8|float32|dxy", x): say('R7', i, x.strip()[:190])
# 2 float32 subtraction: is float64 always exact for coordinates of this size; my own small trial of the cause
import numpy as np
rng = np.random.default_rng(1190); a = np.float32(rng.uniform(-200, 200, 2_000_000)); near = np.float32(rng.uniform(-0.2, 0.2, 2_000_000)); delta = rng.normal(0, 0.1, 2_000_000)
for name, x in (('far from an axis', a), ('within 0.2 m of an axis', near)):
    b = np.float32(x.astype(np.float64) + delta); e = b.astype(np.float64) - x.astype(np.float64)
    say('TRIAL', name, 'not exact in float32', int((e.astype(np.float32).astype(np.float64) != e).sum()), 'of', len(e), 'largest error', float(np.abs(e.astype(np.float32).astype(np.float64) - e).max()), '; a + d == b in float64 fails', int((x.astype(np.float64) + e != b.astype(np.float64)).sum()))
# 3 what was deployed for the production start
s = (H / 'scripts/deploy118_03.sh').read_text(encoding='utf-8', errors='replace')
m = max(re.findall(r'[A-Za-z0-9+/=\n]{2000,}', s), key=len); f = tarfile.open(fileobj=io.BytesIO(base64.b64decode(m.replace('\n', ''))))
names = {x.name: x for x in f.getmembers() if x.isfile()}
say('BUNDLE', len(names)); want = dict(reversed(x.split('  ')) for x in (H / 'PLAN_DIGESTS_R7_01.txt').read_text().splitlines())
for n, b in names.items():
    k = n[2:] if n.startswith('./') else n; h = sha(f.extractfile(b).read())
    if k in want or k.endswith(('config.json', 'WORKERS')): say('BUNDLE', k, h[:16], 'planned' if want.get(k) == h else 'NOT in the plan list')
    if k == 'config.json':
        c = json.loads(f.extractfile(b).read()); say('CONFIG', json.dumps({a: v for a, v in c.items() if a != 'digests'})[:1500])
for x in re.findall(r'[^\n]*WORKERS[^\n]*', s)[:6]: say('DEPLOY', x[:260])
out.close()
