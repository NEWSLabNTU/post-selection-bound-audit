"""Usage: gap.py <folder with code/ and rehearsal/> <new folder> <mine> [order]
One seed through parent41.py on the 25-window set; the three PRELABEL receipts are written by hand (no label-free pass)."""
import hashlib, json, subprocess, sys, time
from pathlib import Path
Q, here, mine = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3]
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w').resolve()
import issue41, common41 as c, parent41
from store41 import wire, put
H = lambda b: hashlib.sha256(b).hexdigest(); J = lambda p: json.loads(Path(p).read_bytes())
parts = J(W / 'run41/v2/varied_ppp/parts.json')
here.mkdir(mode=0o700)
hooks = Path(__file__).resolve().with_name('hooks3.py')
release, sha = issue41.issue(here / 'issue', Q / 'code', parts, root=str(here / 'root'), run='gap', rehearsal=dict(root=str(W), files='disk',
    module=dict(path=str(hooks), sha256=H(hooks.read_bytes())),
    args=dict(faults={'seed_20261006': ['lasting']}, generated='none', note=str(here / 'opened.txt'), mine={'seed_20261006': [mine]}, hooks41=str(Q / 'rehearsal/hooks41.py'))))
rel = c.release(str(release), sha)
r = parent41.prepare(rel, str(release))
src = c.ledger41.Source(c.ledger41.Files(), parts['inputs'], parts['ledgers'], parts['counts'], 'latest_consecutive_pair')
src.roster()
for s in c.SEEDS:
    put(r.path('PRELABEL', s), wire(dict(release=sha, seed=s, index=src.index)))
def go():
    t = time.time()
    p = subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(release), sha, '20261006'], capture_output=True)
    said = [json.loads(x) for x in p.stdout.decode().splitlines()]
    print('parent exit', p.returncode, '| last', {k: said[-1].get(k) for k in ('step', 'state', 'category', 'rc')}, '| %.0f s' % (time.time() - t), p.stderr.decode()[-300:])
    return p.returncode
go()
print('labels opened', len((here / 'opened.txt').read_text().splitlines()))
print('states', [(p.name, J(p)['open']) for p in sorted(r.admin.glob('STATE_*'))], '| holds', len(list(r.admin.glob('HOLD_*'))))
for d in sorted((here / 'root/records_20261006').iterdir()):
    print(d.name, sorted(p.name for p in d.iterdir()))
print('the same line again:'); go()
x = subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/check_records40.py'), *map(str, sorted((here / 'root/records_20261006').iterdir()))], capture_output=True)
print('check_records40 on the folders there:', x.returncode, [l[:110] for l in x.stdout.decode().splitlines() if l.startswith(('REF', 'F ', 'C:'))])
if sys.argv[4:]:
    st = sorted(r.admin.glob('STATE_20261006_*.json'))[-1]
    put(r.orders / 'ORDER_20261006_close.json', wire(dict(seed=20261006, hold=H(st.read_bytes()), action='accept', by='rehearsal')))
    print('with an order for the closing:'); go()
    h = J(r.path('HANDED', 20261006)); print('HANDED', h['acceptance'], h['judged'] != 'none', h['open'])
