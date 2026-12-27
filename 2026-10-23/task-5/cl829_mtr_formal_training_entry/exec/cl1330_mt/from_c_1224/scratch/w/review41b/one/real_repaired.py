"""real.py <case>: the candidate through its entry, on the ready set of 25 windows. The person is played here; my own seed process is ended where the case says so."""
import hashlib, json, os, signal, subprocess, sys, time
from pathlib import Path
ONE0 = Path(__file__).resolve().parent
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
Q = ONE0 / 'repaired'
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import issue41
from store41 import wire
H = lambda b: hashlib.sha256(b).hexdigest()
J = lambda p: json.loads(Path(p).read_bytes())
case = sys.argv[1]
ONE = ONE0 / 'repaired_runs'
k = 1
while (ONE / ('%s_%02d' % (case, k))).exists():
    k += 1
here = ONE / ('%s_%02d' % (case, k))
here.mkdir()
CASES = dict(refused_then_dead=(['lasting'], [], ['accept', 'KILL']),
             stale_state=([], ['until_flag'], ['accept', 'FLAG+check']),
             no_product=(['write:F_product:999'], [], ['accept', 'accept']))
faults, mine, script = CASES[case]
hooks = ONE0 / 'my_hooks.py'
parts = J(W / 'run41/v2/varied_ppp/parts.json')
release, sha = issue41.issue(here / 'issue', Q / 'code', parts, root=str(here / 'root'), run=case, rehearsal=dict(
    root=str(W), files='disk', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())),
    args=dict(faults={'seed_20261006': faults}, generated='none', note=str(here / 'opened_labels.txt'), mine={'seed_20261006': mine}, flag=str(here / 'flag'),
              hooks41=str(Q / 'rehearsal/hooks41.py'))))
env = dict({k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'TEMP', 'TMP', 'HOME') if k in os.environ})
root = here / 'root'
admin = root / 'admin'


def entry(step):
    return subprocess.Popen([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(release), sha, step], stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)


def told(p):
    out, err = p.communicate()
    return p.returncode, [{k: v for k, v in json.loads(x).items() if k in ('step', 'state', 'rc', 'category', 'pid')} for x in out.decode().splitlines()], err.decode()[-600:]


t = time.time()
p = entry('prelabel')
print('prelabel', told(p)[0], round(time.time() - t), 's', flush=True)
out = open(here / 'parent.out', 'wb')
p = subprocess.Popen([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(release), sha, '20261006'], stdout=out, stderr=out, env=env)
seen = set()
while p.poll() is None and time.time() - t < 400:
    for h in sorted(admin.glob('HOLD_*.json')):
        if h.name in seen:
            continue
        try:
            x = J(h)
        except ValueError:
            continue
        seen.add(h.name)
        act = script[int(h.stem.split('_')[2]) - 1]
        print('hold', h.name, x['state'], 'open', x.get('open'), 'rc', x.get('rc'), 'allowed', x['allowed'], '->', act, '| STATE there:', (admin / (sorted(x.name for x in admin.glob('STATE_20261006_*.json')) or ['none'])[-1]).exists(), flush=True)
        if act == 'KILL':
            pid = [json.loads(y)['pid'] for y in (here / 'parent.out').read_text().splitlines() if '"pid"' in y][-1]
            os.kill(pid, signal.SIGTERM)                 # my own seed process, as a restart of the host would end it
            continue
        if act.startswith('FLAG+'):
            (here / 'flag').touch()
            act = act[5:]
        target = root / 'orders' / h.name.replace('HOLD', 'ORDER')
        tmp = target.with_suffix('.part')
        tmp.write_bytes(wire(dict(seed=20261006, hold=H(h.read_bytes()), action=act, by='review one')))
        os.replace(tmp, target)
    time.sleep(.2)
print('entry of the seed ended', p.returncode, round(time.time() - t), 's')
print('HANDED there:', (admin / 'HANDED_20261006.json').exists(), '| STATE there:', (admin / (sorted(x.name for x in admin.glob('STATE_20261006_*.json')) or ['none'])[-1]).exists())
for f in sorted(root.glob('records_20261006/*')):
    print('  ', f.name, sorted(x.name for x in f.iterdir()))
if (admin / (sorted(x.name for x in admin.glob('STATE_20261006_*.json')) or ['none'])[-1]).exists():
    s = J(admin / (sorted(x.name for x in admin.glob('STATE_20261006_*.json')) or ['none'])[-1])
    print('STATE names folders', [Path(f).name for f in s['folders']], 'receipts', sorted(s['handed']['receipts']))
if case != 'no_product':
    for _ in range(2):
        print('the same line again', told(entry('all')))
    for q in sorted(admin.glob('CHECK_*.json')):
        print(q.name, J(q)['rc'], J(q)['out'].splitlines())
    print('seed says', [json.loads(x).get('category') for x in sorted(admin.glob('20261006_*.out'))[-1].read_text().splitlines()])
    print('20261007 alone', told(entry('20261007')))
    if case == 'stale_state':
        folders = sorted(str(f) for f in root.glob('records_20261006/*'))
        r = subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/check_records40.py'), *folders], capture_output=True)
        print('check_records40 on all the folders that are there:', r.returncode, r.stdout.decode().splitlines()[-1:])
else:
    import staged_r10 as staged
    x = J(admin / 'HANDED_20261006.json')
    print('HANDED acceptance', x['acceptance'], 'judged', x['judged'][:8], 'receipts', sorted(x['handed']['receipts']))

    def read(arm):
        q, = [Path(f) / arm for f in x['folders'] if (Path(f) / arm).exists()]
        return q.read_bytes()
    try:
        staged.restore(x['handed'], read, J(admin / 'PRELABEL_20261006.json')['index'])
        print('restore: fine')
    except Exception as e:
        print('what joint41 line 34 does with it:', type(e).__name__, e)
print('labels opened', [Path(x).name for x in (here / 'opened_labels.txt').read_text().splitlines()])
if case == 'refused_then_dead':
    said = [json.loads(x) for x in sorted(admin.glob('20261006_*.out'))[-1].read_text().splitlines()]
    hold = [x['hold'] for x in said if 'hold' in x][-1]
    (root / 'orders' / 'ORDER_20261006_close.json').write_bytes(wire(dict(seed=20261006, hold=hold, action='accept', by='review one')))
    print('with the order, the same line for 06', told(entry('20261006')))
    x = J(admin / 'HANDED_20261006.json')
    print('HANDED', x['acceptance'], x['judged'][:8], x['closed'])
