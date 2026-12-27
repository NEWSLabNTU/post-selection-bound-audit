"""Usage: real.py <case>. 06 through parent41.py on the 25-window set; the process dies; the same line again; then with a right order for the closing."""
import hashlib, json, os, subprocess, sys, time
from pathlib import Path
M = Path(__file__).resolve().parent
code = M / (sys.argv[2] if len(sys.argv) > 2 else 'code')
sys.path[:0] = [str(M / 'rehearsal'), str(code)]
import issue41
from store41 import wire
H, J = lambda b: hashlib.sha256(b).hexdigest(), lambda p: json.loads(Path(p).read_bytes())
case = sys.argv[1]
faults, mine = dict(c_pass=([], ['die_in_C']), product=(['write:F_product:2', 'bias_stream'], ['die_after_product']), sealed=(['ends_stream'], ['die_before_note']))[case]
W, k = M / 'base', 1
while (W / ('%s_%02d' % (case, k))).exists(): k += 1
here = W / ('%s_%02d' % (case, k)); here.mkdir(mode=0o700)
hooks, note = M / 'hooks_mine.py', here / 'opened_labels.txt'
release, sha = issue41.issue(here / 'issue', code, J(W / 'varied_ppp/parts.json'), root=str(here / 'root'), run=case, rehearsal=dict(
    root=str(W), files='disk', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())),
    args=dict(faults={'seed_20261006': faults}, generated='none', note=str(note), mine={'seed_20261006': mine}, flag=str(here / 'flag'), hooks41=str(M / 'rehearsal/hooks41.py'))))
root, admin = here / 'root', here / 'root/admin'

def entry():
    t = time.time()
    p = subprocess.run([sys.executable, '-B', '-s', str(code / 'parent41.py'), str(release), sha, 'all'], capture_output=True)
    said = [json.loads(x) for x in p.stdout.decode().splitlines()]
    return p.returncode, [(x['step'], x['state'], x.get('category')) for x in said[-2:]], round(time.time() - t)

def look():
    rec = root / 'records_20261006'
    print('   on disk', {f.name: sorted(x.name for x in f.iterdir()) for f in sorted(rec.iterdir())})
    print('   states', [(p.name, J(p)['open'], [Path(f).name for f in J(p)['folders']], sorted(J(p)['handed']['receipts'])) for p in sorted(admin.glob('STATE_*.json'))])
    print('   handed', sorted(p.name for p in admin.glob('HANDED*')))

print('first start', entry()); look()
print('the same line again', entry())
for p in sorted(admin.glob('20261006_*.out'))[-1:]: print('   it said', p.read_text().strip()[-700:])
st = sorted(admin.glob('STATE_20261006_*.json'))
if st:
    (root / 'orders/ORDER_20261006_close.json').write_bytes(wire(dict(seed=20261006, hold=H(st[-1].read_bytes()), action='accept', by='x')))
    print('with a right order', entry()); look()
    for p in sorted(admin.glob('20261006_*.out'))[-1:]: print('   it said', p.read_text().strip()[-500:])
    h = admin / 'HANDED_20261006.json'
    if h.exists(): print('   handed over: folders', [Path(f).name for f in J(h)['folders']], 'open', J(h)['open'])
    for p in sorted(admin.glob('JOINT_step_*.json')): print('   joint', J(p)['acceptance'], J(p)['note'], J(p)['out'][-600:])
print('labels opened', len(note.read_text().splitlines()))
