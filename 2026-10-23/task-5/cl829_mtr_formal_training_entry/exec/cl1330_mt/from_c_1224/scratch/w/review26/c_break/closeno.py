"""close() where the acceptance gives no verdict: what is said, what is left. Usage: closeno.py <run folder>"""
import json, sys
from pathlib import Path
M = Path(__file__).resolve().parent
sys.path[:0] = [str(M / 'pkg/code')]
import common41 as c, seed41
here = Path(sys.argv[1]).resolve()
rel = sorted((here / 'issue').glob('issue_*/RELEASE.json'))[-1]
from store41 import sha
r = c.release(str(rel), sha(rel.read_bytes()))
right = seed41.acceptance
seed41.acceptance = lambda *a: -1
try:
    print('rc', seed41.close(r, 20261006))
except Exception as e:
    print('raised', c.fault(e))
admin = here / 'root/admin'
print('HANDED', (admin / 'HANDED_20261006.json').exists(), 'orders', [p.name for p in (here / 'root/orders').iterdir()])
