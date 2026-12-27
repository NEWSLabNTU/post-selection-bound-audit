"""close() of a seed whose process died, with an acceptance that is killed; then the same line again. Usage: close_dead.py <package> <run folder>"""
import json, subprocess, sys
from pathlib import Path
B = Path(__file__).resolve().parent
sys.path[:0] = [str(B / sys.argv[1] / 'code')]
import common41 as c, seed41
from store41 import sha
here = (B / 'runs' / sys.argv[2]).resolve()
path = sorted((here / 'issue').glob('issue_*/RELEASE.json'))[-1]
rel = c.release(str(path), sha(path.read_bytes()))
right = subprocess.run
subprocess.run = lambda *a, **k: subprocess.CompletedProcess(a[0], -9, b'', b'')
for word in ('killed', 'as usual'):
    print('--', word)
    try:
        print('rc', seed41.close(rel, 20261006))
    except Exception as e:
        print('raised', c.fault(e))
    print('HANDED', (here / 'root/admin/HANDED_20261006.json').exists(), 'CHECK rc', [json.loads(p.read_bytes())['rc'] for p in sorted((here / 'root/admin').glob('CHECK_*'))])
    subprocess.run = right
