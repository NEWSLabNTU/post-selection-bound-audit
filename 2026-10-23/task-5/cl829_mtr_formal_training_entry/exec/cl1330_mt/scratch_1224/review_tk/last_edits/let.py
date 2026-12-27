"""The closing that asked about F_gain alone (made-up run loose_01), let through by an order; then the look. Usage: let.py <case folder>"""
import json, subprocess, sys
from pathlib import Path
L = Path(__file__).resolve().parent
sys.path[:0] = [str(L / 'pkg/rehearsal'), str(L / 'pkg/code')]
import run41 as R
here = Path(sys.argv[1]).resolve(); root = here / 'root'; a = root / 'admin'
release, sha = json.loads((here / 'line.json').read_text())
s = sorted(a.glob('STATE_20261006_*.json'))[-1]
x = R.J(s); print(s.name, {k: x.get(k) for k in ('open', 'changed', 'unlogged', 'passed_over', 'differs')})
(root / 'orders/ORDER_20261006_close.json').write_bytes(R.wire(dict(seed=20261006, hold=R.H(s.read_bytes()), action='accept', by='rehearsal')))
print(R.call(release, sha, '20261006')[0])
h = R.J(a / 'HANDED_20261006.json'); print({k: h[k] for k in ('acceptance', 'open', 'differs', 'unlogged', 'changed')}, 'judged', h['judged'][:8])
r = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', str(L / 'pkg/watch/look41.py'), str(root)], capture_output=True, text=True, encoding='utf-8')
print(r.returncode); print('\n'.join(w for w in r.stdout.splitlines() if 'seed 20261006' in w or 'EVENT' in w))
