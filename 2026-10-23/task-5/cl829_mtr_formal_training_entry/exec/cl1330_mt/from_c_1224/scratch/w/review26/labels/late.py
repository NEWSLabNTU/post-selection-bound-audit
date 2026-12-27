"""The whole entry on dress42's made-up set, step by step as parent41 does, one process at a time. <case> changes one window's converted file, its digest carried into the bindings.
Usage: late.py <case> prelabel|read"""
import io, json, os, pickle, subprocess, sys, time
from hashlib import sha256
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / 'rehearsal'), str(HERE / 'code')]
import numpy as np
import dress42, issue41, parent41
from store41 import put, sha, wire
SEEDS = (20261006, 20261007, 20261008)
case, step = sys.argv[1:3]
root, here = HERE / 'dress/set', HERE / 'dress' / ('late_' + case)
if step == 'prelabel':
    here.mkdir(mode=0o700)
    entry = json.loads((root / 'converted.json').read_bytes())
    d = json.loads(Path(entry['bindings']['path']).read_bytes())
    sid = sorted(d['locators'])[7]
    x = d['locators'][sid]
    s = pickle.loads(Path(x['path']).read_bytes())
    ts = s['metadata']['ts']
    if case == 'gap':                                    # one frame of 0.2 s in the future of one window; every state as before
        s['metadata']['ts'] = np.where(np.arange(len(ts)) >= 30, ts + np.float32(.1), ts).astype(np.float32)
    b = pickle.dumps(s, 5)
    p = root / 'labels/converted/00009' / ('%s_%s.pkl' % (case, sid))
    p.parent.mkdir(exist_ok=True)
    put(p, b)
    d['locators'][sid] = dict(x, path=str(p), sha256=sha(b))
    q = root / 'labels' / ('BINDINGS_%s.json' % case)
    entry['bindings'] = dict(path=str(q), sha256=put(q, wire(d)))
    parts = dict(dress42.Generated(root, n=60).entries(), labels=entry)
    hooks = HERE / 'rehearsal/hooks41.py'
    path, pin = issue41.issue(here / 'issue', HERE / 'code', parts, root=str(here / 'root'), run='late', science=dict(tolerance=[1e-7, 1e-10], cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows'),
                              rehearsal=dict(root=str(HERE / 'dress'), files='generated', module=dict(path=str(hooks), sha256=sha256(hooks.read_bytes()).hexdigest()),
                                             args=dict(faults={}, maker='dress42', generated=dict(root=str(root), n=60), note=str(here / 'opened.txt'))))
    (here / 'which.json').write_text(json.dumps([str(path), pin]))
path, pin = json.loads((here / 'which.json').read_text())
env = dict(parent41.environment(), PYTHONPATH=os.environ['PYTHONPATH'])
r = parent41.prepare(parent41.c.release(path, pin), path)
if step == 'prelabel':
    for s in SEEDS:
        p = subprocess.run([sys.executable, '-B', '-s', str(HERE / 'code/prelabel41.py'), path, pin, str(s)], capture_output=True, env=env)
        print('prelabel', s, 'rc', p.returncode, p.stdout.decode()[-300:].strip().splitlines()[-1][:250], p.stderr.decode()[-500:])
else:
    p = subprocess.Popen([sys.executable, '-B', '-s', str(HERE / 'code/seed41.py'), path, pin, '20261006'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    hold = r.admin / 'HOLD_20261006_01.json'
    while p.poll() is None and not hold.exists():
        time.sleep(.3)
    if hold.exists():
        h = hold.read_bytes()
        print('HOLD', {k: v for k, v in json.loads(h).items() if k in ('state', 'allowed', 'fault')})
        for word in ('stage', 'end'):
            put(r.orders / ('ORDER_20261006_01.json' if word == 'stage' else 'x.json'), wire(dict(action=word, by='test', hold=sha(h), seed=20261006)))
            time.sleep(2)
            print('order', word, '-> process', 'still waits' if p.poll() is None else p.poll())
            if word == 'stage':
                (r.orders / 'ORDER_20261006_01.json').rename(r.orders / 'refused_order.json')
            else:
                (r.orders / 'x.json').rename(r.orders / 'ORDER_20261006_01.json')
    print('rc', p.wait(), p.stdout.read().decode()[-500:], p.stderr.read().decode()[-500:])
    print('access record', [q.name for q in r.admin.glob('ACCESS*')], 'records', [q.name for q in r.records(20261006).rglob('*') if q.is_file()], 'label files opened', len((here / 'opened.txt').read_text().splitlines()))
    q = subprocess.run([sys.executable, '-B', '-s', str(HERE / 'code/parent41.py'), path, pin, '20261006'], capture_output=True, env=env)
    print('the same line again: rc', q.returncode, q.stdout.decode().strip().splitlines()[-1][:300])
