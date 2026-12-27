"""once.py <new folder> <times>: check, prelabel, 20261006 with one scene file that cannot be opened <times> times; the person tries 'stage', then gives 'end'; then all, 20261007."""
import json, os, subprocess, sys, time
from hashlib import sha256
from pathlib import Path
C = Path(__file__).resolve().parent
sys.path[:0] = [str(C / 'copy_retry/rehearsal'), str(C / 'copy_retry/code')]
import dress42, issue41
here, times = C / sys.argv[1], int(sys.argv[2])
here.mkdir(mode=0o700)
root, base = here / 'root', C / 'dress/set'
g = dress42.Generated(base, n=60)
parts = dict(g.entries(), labels=json.loads((base / 'converted.json').read_bytes()))
b = json.loads(Path(parts['labels']['bindings']['path']).read_bytes())
where = b['locators'][g.ids[30]]['path']
h = C / 'once_hooks.py'
rel, sha = issue41.issue(here / 'issue', C / 'copy_retry/code', parts, root=str(root), run='once', science=dict(tolerance=[1e-7, 1e-10], cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows'),
    rehearsal=dict(root=str(C), files='generated', module=dict(path=str(h), sha256=sha256(h.read_bytes()).hexdigest()), args=dict(generated=dict(root=str(base), n=60), breaks={'seed_20261006': [where, times]})))
env = {k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'TEMP', 'TMP', 'PYTHONPATH') if k in os.environ}
def step(s):
    p = subprocess.Popen([sys.executable, '-B', '-s', str(C / 'copy_retry/code/parent41.py'), str(rel), sha, s], stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    k = 0
    while p.poll() is None:
        q = root / 'admin/HOLD_20261006_01.json'
        if q.exists() and k < 2:
            time.sleep(.3)
            x = json.loads(q.read_bytes())
            if k == 0: print('  HOLD', x['state'], 'allowed', x['allowed'], x['fault']['category'], x['fault']['where'][-1])
            act = ('stage', 'end')[k]
            t = root / 'orders/ORDER_20261006_01.json'
            q2 = t.with_suffix('.part'); q2.write_bytes(issue41.wire(dict(seed=20261006, hold=sha256(q.read_bytes()).hexdigest(), action=act, by='r'))); os.replace(q2, t)
            time.sleep(3)
            print('  order', act, '-> process', 'still waits' if p.poll() is None else 'ended')
            k += 1
        time.sleep(.2)
    out, err = p.communicate()
    print(s, 'rc', p.returncode, [(x.get('step'), x.get('state'), x.get('category')) for x in map(json.loads, out.decode().splitlines())][-3:], err.decode()[-200:], flush=True)
for s in ('check', 'prelabel', '20261006', 'all', '20261006', '20261007'):
    step(s)
print([p.name for p in sorted((root / 'admin').iterdir()) if p.name.startswith(('ACCESS', 'HANDED', 'STATE', 'HOLD'))], 'records', [p.name for p in (root / 'records_20261006').rglob('*')])
print(sorted((root / 'admin').glob('20261007_*.out'))[-1].read_text() if list((root / 'admin').glob('20261007_*.out')) else '')
