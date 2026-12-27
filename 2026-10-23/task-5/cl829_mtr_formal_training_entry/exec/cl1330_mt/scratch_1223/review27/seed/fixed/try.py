"""One seed (20261006) of the made-up 25-window set through seed41.py, one process at a time.
Usage: try.py build | <case>    The label-free pass is run once (three seeds, one after the other) and its receipts are bound to each release of a case."""
import hashlib, json, os, subprocess, sys, time
from pathlib import Path
M = Path(__file__).resolve().parent
sys.path[:0] = [str(M / 'rehearsal'), str(M / 'code')]
import issue41, varied41
import common41 as c, parent41
from store41 import wire, put
W = M.parent / 'w'
H, J = lambda b: hashlib.sha256(b).hexdigest(), lambda p: json.loads(Path(p).read_bytes())
SEEDS = ('20261006', '20261007', '20261008')
ENV = {k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'TEMP', 'TMP', 'HOME', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS') if k in os.environ}
ENV['PYTHONDONTWRITEBYTECODE'] = '1'


def parts():
    f = W / 'varied_ppp'
    if not (f / 'parts.json').exists():
        varied41.build(f, 'ppp')
    return J(f / 'parts.json')


def release(name, faults, mine, **more):
    name = name + '_fixed'
    k = 1
    while (W / ('%s_%02d' % (name, k))).exists():
        k += 1
    here = W / ('%s_%02d' % (name, k))
    here.mkdir()
    hooks = M / 'hooks_mine.py'
    if name.startswith('spare'):
        (here / 'spare').mkdir()
        more['spare_root'] = str(here / 'spare')
    path, sha = issue41.issue(here / 'issue', M / 'code', parts(), root=str(here / 'root'), run=name, **more, rehearsal=dict(
        root=str(W), files='disk', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())),
        args=dict(faults={'seed_20261006': faults}, generated='none', note=str(here / 'opened_labels.txt'), mine={'seed_20261006': mine}, hooks41=str(M / 'rehearsal/hooks41.py'))))
    return here, path, sha


def prelabel():
    here, path, sha = release('prelabel', [], [])
    parent41.prepare(c.release(path, sha), path)
    for s in SEEDS:
        p = subprocess.run([sys.executable, '-B', '-s', str(M / 'code/prelabel41.py'), str(path), sha, s], env=ENV, capture_output=True)
        print(s, p.returncode, p.stdout.decode()[-300:], p.stderr.decode()[-500:], flush=True)
    return here


def pre():
    d = sorted(W.glob('prelabel_*'))
    good = [x for x in d if len(list((x / 'root/admin').glob('PRELABEL_*'))) == 3]
    return good[-1] if good else prelabel()


def start(path, sha, *more):
    return subprocess.Popen([sys.executable, '-B', '-s', str(M / 'code/seed41.py'), str(path), sha, '20261006', *more], env=ENV, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(M / 'code'))


def ready(here, path, sha):
    root = here / 'root'
    parent41.prepare(c.release(path, sha), path)
    for s in SEEDS:
        x = J(pre() / 'root/admin' / ('PRELABEL_%s.json' % s))
        put(root / 'admin' / ('PRELABEL_%s.json' % s), wire(dict(x, release=sha)))
    return root


def play(root, p, answers, kill_at=None, limit=100):
    """Answers the HOLDs in order; kill_at=(n): the n-th HOLD gets no answer, the process is ended there."""
    t, n = time.time(), 0
    a = root / 'admin'
    while p.poll() is None and time.time() - t < limit:
        for h in sorted(a.glob('HOLD_*.json')):
            k = int(h.stem.split('_')[2])
            if k <= n:
                continue
            try:
                x = J(h)
            except ValueError:
                continue
            n = k
            st = sorted(a.glob('STATE_20261006_*.json'), key=lambda q: int(q.stem.split('_')[2]))
            print('HOLD %d %s allowed %s differs %s open %s folders %s fault %s | last STATE open %s differs %s' % (k, x['state'], x['allowed'], x.get('differs'), x.get('open'),
                  [Path(f).name for f in x['folders']], x.get('fault'), J(st[-1])['open'] if st else 'no STATE', J(st[-1])['differs'] if st else ''), flush=True)
            if kill_at == k:
                p.kill()
                print('   the process is ended here', flush=True)
                break
            act = answers[k - 1] if k <= len(answers) else 'accept' if 'accept' in x['allowed'] else x['allowed'][-1]
            print('   ->', act, flush=True)
            tmp = root / 'orders/part'
            tmp.write_bytes(wire(dict(seed=20261006, hold=H(h.read_bytes()), action=act, by='rehearsal')))
            os.replace(tmp, root / 'orders' / h.name.replace('HOLD', 'ORDER'))
        time.sleep(.2)
    if p.poll() is None:
        p.kill()
        print('LIMIT reached, ended by the driver')
    out, err = p.communicate()
    for x in out.decode().splitlines():
        x = json.loads(x)
        x.pop('at')
        print('   said', json.dumps(x)[:600])
    if err:
        print('   stderr', err.decode()[-1500:])
    print('rc', p.returncode, 'seconds', round(time.time() - t))
    f = a / 'HANDED_20261006.json'
    if f.exists():
        x = J(f)
        print('HANDED folders %s open %s differs %s judged %s acceptance %s failure %s closed %s' % ([Path(q).name for q in x['folders']], x['open'], x['differs'], x['judged'][:8], x['acceptance'], x['handed']['failure'], x['closed'][:30]))
        print('  receipts', {k: v[:8] for k, v in sorted(x['handed']['receipts'].items())})
    else:
        print('no HANDED')
    for s in sorted(q for b in (root, *root.parent.glob('spare/*')) for q in (b / 'records_20261006').iterdir()):
        print('  on disk', s.name, {q.name: H(q.read_bytes())[:8] for q in sorted(s.iterdir())})
    return p.returncode


CASES = json.loads((M / 'cases.json').read_text())
if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'build':
        print(pre())
        sys.exit()
    faults, mine, answers, kill_at, close = CASES[what]
    here, path, sha = release(what, faults, mine)
    root = ready(here, path, sha)
    play(root, start(path, sha), answers, kill_at)
    if close:
        print('-- close')
        play(root, start(path, sha, 'close'), [])
    n = here / 'opened_labels.txt'
    print('label files opened', len(n.read_text().splitlines()) if n.exists() else 0)
