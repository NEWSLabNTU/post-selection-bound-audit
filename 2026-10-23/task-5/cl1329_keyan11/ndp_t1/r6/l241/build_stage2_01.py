"""Render stage2.template.sh into stage2_01.sh (research 11, 2026-12-25; PC only, new file only).
usage: python -I -B build_stage2_01.py <t1_rejoin3> <t1_iso> <ndpx3> <ndpx4> <count2c_01> <dup_groups> <order> (sha256 each)
The duplicate-group digest is the one the NDPNet response-table run printed on 241 (its FILE line); the others are
checked here against the files."""
import base64, hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R6 = HERE.parent
K11 = R6.parents[1]
sys.path.insert(0, str(K11 / 'ndp_s5_port' / 'l241'))
import build241

sha = lambda b: hashlib.sha256(b).hexdigest()
rej, iso, x3, x4, c2, dup, order = sys.argv[1:8]
files = {'REJ': (R6 / 'host241' / 't1_rejoin3.py', rej), 'ISO': (R6 / 'host241' / 't1_iso.py', iso),
         'X3': (R6 / 'export' / 'ndpx3.py', x3), 'X4': (R6 / 'export' / 'ndpx4.py', x4),
         'C2': (R6.parent / 'r5' / 'l241' / 'count2c_01.py', c2)}
raw = {}
for k, (p, want) in files.items():
    b = p.read_bytes()
    assert sha(b) == want and b'\r' not in b, k
    raw[k] = b
assert sha((K11 / 'ORDER_OWNER_T1_REJOIN_20261225.md').read_bytes()) == order
t = (HERE / 'stage2.template.sh').read_bytes().decode('utf-8')
assert '\r' not in t
rep = {'__REJ_SHA__': rej, '__ISO_SHA__': iso, '__X3_SHA__': x3, '__X4_SHA__': x4, '__C2_SHA__': c2,
       '__DUP_SHA__': dup, '__ORDER_SHA__': order}
rep.update({'__B64_%s__' % k: base64.b64encode(b).decode('ascii') for k, b in raw.items()})
for k, v in rep.items():
    assert t.count(k) == 1, k
    t = t.replace(k, v)
build241.scan(t)
out = HERE / 'stage2_01.sh'
with open(out, 'xb') as f:
    f.write(t.encode('utf-8'))
print('RENDERED', out.name, sha(out.read_bytes()), len(out.read_bytes()))
