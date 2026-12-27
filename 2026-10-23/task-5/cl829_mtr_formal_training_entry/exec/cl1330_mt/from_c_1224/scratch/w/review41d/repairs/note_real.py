"""Usage: note_real.py memory|room. The person answers the first hold with end; then the same line again."""
import hashlib, json, os, subprocess, sys, time
from pathlib import Path
M = Path(__file__).resolve().parent; code = M / 'code'
sys.path[:0] = [str(M / 'rehearsal'), str(code)]
import issue41
from store41 import wire
H, J = lambda b: hashlib.sha256(b).hexdigest(), lambda p: json.loads(Path(p).read_bytes())
kind, W = sys.argv[1], M / 'base'
here = W / ('note_%s_%d' % (kind, os.getpid())); here.mkdir(mode=0o700)
hooks = M / 'hooks_note.py'
release, sha = issue41.issue(here / 'issue', code, J(W / 'varied_ppp/parts.json'), root=str(here / 'root'), run='note', rehearsal=dict(root=str(W), files='disk', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())),
    args=dict(faults={'seed_20261006': ['lasting'] if kind == 'room' else []}, generated='none', note=str(here / 'opened.txt'), kind=kind, hooks41=str(M / 'rehearsal/hooks41.py'))))
admin, argv = here / 'root/admin', [sys.executable, '-B', '-s', str(code / 'parent41.py'), str(release), sha, 'all']
p, t = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE), time.time()
while p.poll() is None and time.time() - t < 100:
    for h in admin.glob('HOLD_*.json') if admin.exists() else ():
        o = here / 'root/orders' / h.name.replace('HOLD', 'ORDER')
        if not o.exists():
            time.sleep(1); x = J(h); print('hold', x['state'], x['allowed'], x.get('fault'))
            o.write_bytes(wire(dict(seed=20261006, hold=H(h.read_bytes()), action='end', by='x')))
    time.sleep(.3)
print('exit', p.returncode, 'records', {f.name: len(list(f.iterdir())) for f in (here / 'root/records_20261006').iterdir()}, 'states', [x.name for x in admin.glob('STATE_*.json')])
q = subprocess.run(argv, capture_output=True); print('the same line again', q.returncode, q.stdout.decode().splitlines()[-1][:300])
