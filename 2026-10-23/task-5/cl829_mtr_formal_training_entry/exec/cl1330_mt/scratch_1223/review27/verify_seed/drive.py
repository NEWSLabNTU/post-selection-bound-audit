"""drive.py <code folder> build | prelabel <seed> | <case>  : one seed of the 25-window set through seed41.py"""
import hashlib, json, os, subprocess, sys, time
from pathlib import Path
V = Path(__file__).resolve().parent
CODE = V / sys.argv[1]
sys.path[:0] = [str(CODE), str(V / 'rehearsal')]
import release41, parent41, store41, common41 as c
import issue41, varied41
from store41 import wire, put
W = V / 'w'
H, J = lambda b: hashlib.sha256(b).hexdigest(), lambda p: json.loads(Path(p).read_bytes())
S = '20261006'
ENV = {k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'TEMP', 'TMP', 'HOME') if k in os.environ}
ENV.update(PYTHONDONTWRITEBYTECODE='1', PYTHONUTF8='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', OMP_NUM_THREADS='1')
# case: faults of hooks41, faults of mine, answers, HOLD at which the process is ended, close afterwards
CASES = dict(
    f1=(['moved_table'], ['cert_rows:1'], ['stage'], 0, 0),
    f1_dies=(['moved_table', 'die'], ['cert_rows:1'], ['stage'], 0, 1),
    f1_all=(['moved_truth'], ['cert_rows:1'], ['stage', 'accept'], 0, 0),
    fit_only=(['stage', 'moved_truth'], [], ['stage', 'accept'], 0, 0),
    f2=(['stage', 'moved_truth', 'write:F_product:2'], [], ['stage'], 2, 1),
    f2_same=(['stage', 'write:F_product:2'], [], ['stage'], 0, 0),
    f3=(['lasting', 'C_breaks:1'], [], ['accept', 'stage', 'accept', 'accept'], 0, 0),
    f4=(['stage'], ['lists:1'], ['stage', 'end'], 0, 1),
    f4_open=(['stage', 'write:F_product:2'], ['lists:1'], ['stage', 'end'], 0, 1),
    f5_C=(['C_breaks:1', 'moved_truth'], [], ['stage', 'accept'], 0, 0),
    f5_state1=(['moved_truth'], ['cert_rows:1', 'state_dies:1'], ['stage'], 0, 1),
    f5_state2=(['moved_truth'], ['cert_rows:1'], ['stage'], 2, 1),
    f2_go=(['stage', 'moved_truth', 'write:F_product:2'], [], ['stage', 'accept'], 0, 0),
    f4_always=(['stage'], ['lists:3'], ['stage', 'accept'], 0, 0),
    both=(['stage', 'moved_truth', 'C_breaks:1'], [], ['stage', 'accept', 'stage'], 0, 0),
)


def release(name, faults, mine):
    k = 1
    while (W / ('%s_%s_%02d' % (sys.argv[1], name, k))).exists():
        k += 1
    here = W / ('%s_%s_%02d' % (sys.argv[1], name, k))
    here.mkdir()
    hk = V / 'vhooks.py'
    path, sha = issue41.issue(here / 'issue', CODE, J(W / 'data/parts.json'), root=str(here / 'root'), run=name, rehearsal=dict(
        root=str(W), files='disk', module=dict(path=str(hk), sha256=H(hk.read_bytes())),
        args=dict(faults={'seed_' + S: faults}, generated='none', note=str(here / 'labels_opened.txt'), mine=mine, hooks41=str(V / 'rehearsal/hooks41.py'))))
    parent41.prepare(c.release(path, sha), path)
    return here, path, sha


def names(x):
    return [Path(f).name for f in x]


def states(a):
    return sorted(a.glob('STATE_%s_*.json' % S), key=lambda p: int(p.stem.split('_')[2]))


def play(here, path, sha, answers, stop, *more):
    p = subprocess.Popen([sys.executable, '-B', '-s', str(CODE / 'seed41.py'), str(path), sha, S, *more], env=ENV, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(CODE))
    root, a, t, done = here / 'root', here / 'root/admin', time.time(), set()
    while p.poll() is None and time.time() - t < 105:
        for h in sorted(a.glob('HOLD_*.json')):
            k = int(h.stem.split('_')[2])
            if k in done or (root / 'orders' / h.name.replace('HOLD', 'ORDER')).exists():
                continue
            try:
                x = J(h)
            except ValueError:
                continue
            done.add(k)
            st = states(a)
            print('HOLD', k, x['state'], 'allowed', x['allowed'], 'open', x.get('open'), 'differs', x.get('differs'), 'folders', names(x['folders']), 'fault', {q: v for q, v in x.get('fault', {}).items() if q != 'where'} if isinstance(x.get('fault'), dict) else x.get('fault'),
                  '| keys', sorted(x), '| last STATE', (st[-1].name, 'open', J(st[-1])['open'], 'differs', J(st[-1])['differs']) if st else 'none')
            if stop == k:
                p.kill()
                print('  the process is killed here')
                break
            act = answers[k - 1] if k <= len(answers) else 'accept' if 'accept' in x['allowed'] else x['allowed'][-1]
            print('  answer', act)
            tmp = root / 'orders/part'
            tmp.write_bytes(wire(dict(seed=int(S), hold=H(h.read_bytes()), action=act, by='verify')))
            os.replace(tmp, root / 'orders' / h.name.replace('HOLD', 'ORDER'))
        time.sleep(.2)
    if p.poll() is None:
        p.kill()
        print('TIME LIMIT')
    out, err = p.communicate()
    for line in out.decode().splitlines():
        x = json.loads(line)
        if x.get('state') not in ('holding', 'order taken'):
            print('  said', {q: v for q, v in x.items() if q not in ('at', 'where', 'step', 'seed')})
    print('rc', p.returncode, 'after', round(time.time() - t), 's', err.decode()[-800:])
    f = a / ('HANDED_%s.json' % S)
    for q in states(a):
        x = J(q)
        print('  ', q.name, 'open', x['open'], 'differs', x['differs'], 'folders', names(x['folders']), 'F', x['handed']['receipts'].get('F', '')[:8])
    if f.exists():
        x = J(f)
        print('HANDED folders', names(x['folders']), 'open', x['open'], 'differs', x['differs'], 'judged', x['judged'][:8], 'acceptance', x['acceptance'], 'F', x['handed']['receipts']['F'][:8], 'C' in x['handed']['receipts'], '|', x['closed'][:28])
    else:
        print('no HANDED')
    for s in sorted((root / ('records_' + S)).iterdir()):
        print('   on disk', s.name, {q.name: H(q.read_bytes())[:8] for q in sorted(s.iterdir())})


what = sys.argv[2]
if what == 'build':
    varied41.build(W / 'data', 'ppp')
elif what == 'prelabel':
    k = W / 'pre.json'
    if k.exists():
        here, path, sha = J(k)
    else:
        here, path, sha = map(str, release('prelabel', [], []))
        k.write_text(json.dumps([here, path, sha]))
    for s in sys.argv[3:]:
        p = subprocess.run([sys.executable, '-B', '-s', str(CODE / 'prelabel41.py'), path, sha, s], env=ENV, capture_output=True, cwd=str(CODE))
        print(s, p.returncode, p.stdout.decode()[-200:], p.stderr.decode()[-600:])
else:
    faults, mine, answers, stop, close = CASES[what]
    here, path, sha = release(what, faults, mine)
    pre = Path(J(W / 'pre.json')[0])
    for s in ('20261006', '20261007', '20261008'):
        put(here / 'root/admin' / ('PRELABEL_%s.json' % s), wire(dict(J(pre / 'root/admin' / ('PRELABEL_%s.json' % s)), release=sha)))
    play(here, path, sha, answers, stop)
    if close:
        print('-- close'); play(here, path, sha, [], 0, 'close')
    n = here / 'labels_opened.txt'
    print('label files opened', len(n.read_text().splitlines()) if n.exists() else 0)
