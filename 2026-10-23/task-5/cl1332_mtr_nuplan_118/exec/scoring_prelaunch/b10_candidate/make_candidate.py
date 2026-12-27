"""Candidate bundles for the object-order disposition: the bound bundle of one seed plus order_gate.py and one edit in preconditions.py.
usage: make_candidate.py 06|07 OUT_DIR"""
import difflib
import hashlib
import json
import shutil
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
SEED, OUT = sys.argv[1], Path(sys.argv[2])
SRC = H.parent / ('bundle_s%s_bound' % SEED) / 'candidate_01'
sha = lambda b: hashlib.sha256(b).hexdigest()
old = json.loads((SRC / 'candidate_manifest.json').read_text(encoding='utf-8'))
for k, v in old.items():
    assert sha((SRC / k).read_bytes()) == v, k
dst = OUT / 'candidate_01'
shutil.copytree(SRC, dst, ignore=shutil.ignore_patterns('__pycache__'))
a = (SRC / 'preconditions.py').read_bytes()
b = a
for x, y in ((b"from packing_gate import access_gate\n", b"from order_gate import settled\nfrom packing_gate import access_gate\n"),
             (b"        require((doc['gate'], doc['status'], doc['scope'], doc['window_set_sha256'])\n                == (gate, 'pass', 'production', ws), gate + ' membership or status differs')\n",
              b"        require((doc['gate'], doc['scope'], doc['window_set_sha256']) == (gate, 'production', ws), gate + ' membership differs')\n"
              b"        require(doc['status'] == 'pass' if gate == 'RANK' else settled(ref, doc, request.get('order_decision')), gate + ' status differs')\n")):
    assert b.count(x) == 1, x
    b = b.replace(x, y)
(dst / 'preconditions.py').write_bytes(b)
shutil.copyfile(H / 'order_gate.py', dst / 'order_gate.py')
new = {str(p.relative_to(dst)).replace('\\', '/'): sha(p.read_bytes()) for p in sorted(dst.rglob('*')) if p.is_file() and p.name != 'candidate_manifest.json'}
assert {k for k in new if new[k] != old.get(k)} == {'preconditions.py', 'order_gate.py'} and set(old) <= set(new), 'other files changed'
(dst / 'candidate_manifest.json').write_bytes(json.dumps(new, sort_keys=True).encode())
d = ''.join(difflib.unified_diff(a.decode().splitlines(True), b.decode().splitlines(True), 'bound/preconditions.py', 'candidate/preconditions.py'))
d += ''.join(difflib.unified_diff([], (dst / 'order_gate.py').read_text(encoding='utf-8').splitlines(True), '/dev/null', 'candidate/order_gate.py'))
(OUT / 'DIFF_vs_bound.diff').write_bytes(d.encode())
print('CANDIDATE', SEED, 'files', len(new), 'changed 2', 'manifest', sha((dst / 'candidate_manifest.json').read_bytes()), 'diff', sha(d.encode()))
