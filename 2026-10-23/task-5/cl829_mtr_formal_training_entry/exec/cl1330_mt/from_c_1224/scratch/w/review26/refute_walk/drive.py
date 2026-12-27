"""drive.py <new> <code folder> <kind> <times>: check, prelabel, 20261006 (HOLD: tries stage, then end), all, 20261007."""
import contextlib, io, json, os, pickle, subprocess, sys, time
from hashlib import sha256
from pathlib import Path
C = Path(__file__).resolve().parent
name, code, kind, times = sys.argv[1], Path(sys.argv[2]).resolve(), sys.argv[3], int(sys.argv[4])
reh = C / 'rehearsal'
sys.path[:0] = [str(reh), str(code)]
import dress42, issue41
here = C / 'runs' / name; (C / 'runs').mkdir(exist_ok=True); here.mkdir(mode=0o700)
root, base = here / 'root', C / 'dress/set'
g = dress42.Generated(base, n=60)
labels = json.loads((base / 'converted.json').read_bytes())
b = json.loads(Path(labels['bindings']['path']).read_bytes())
where = b['locators'][g.ids[30]]['path']
put = lambda p, d: (p.write_bytes(d), dict(path=str(p), sha256=sha256(d).hexdigest()))[1]
change = False
if kind == 'int':
    change = True
    for x in b['locators'].values(): x['sdc_id'] = int(x['sdc_id'])
elif kind == 'slash':
    change = True; b['annotations']['proto_dir'] += '/'
elif kind.startswith('late'):
    change = True
    x = b['locators'][g.ids[30]]; p = Path(x['path']); s = pickle.loads(p.read_bytes()); ts = s['metadata']['ts']
    ts[40:] = ts[40:] + ts.dtype.type(float(kind[4:]))
    q = p.with_name('sd_%s.pkl' % name); x.update(put(q, pickle.dumps(s, protocol=pickle.HIGHEST_PROTOCOL)))
    import labels_try42 as L, numpy as np
    ds, route = L.native()
    with contextlib.redirect_stdout(io.StringIO()): o, = ds.process(ds.preprocess(pickle.loads(q.read_bytes())))
    print('native route: valid', bool(np.asarray(o['center_gt_trajs_mask'])[:30].all()), 'truth equal', bool(np.array_equal(np.asarray(o['center_gt_trajs'])[:30, :2].astype(float), g.scene(30).y)))
if change: labels['bindings'] = put(base / ('B_%s.json' % name), issue41.wire(b))
h = C / 'hooks_w.py'
rel, pin = issue41.issue(here / 'issue', code, dict(g.entries(), labels=labels), root=str(root), run='w', science=dict(tolerance=[1e-7, 1e-10], cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows'),
    rehearsal=dict(root=str(C), files='generated', module=dict(path=str(h), sha256=sha256(h.read_bytes()).hexdigest()),
                   args=dict(generated=dict(root=str(base), n=60), reh=str(reh), where=where, times=times, note=str(here / 'opened.txt'))))
env = {k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'TEMP', 'TMP', 'PYTHONPATH') if k in os.environ}
def step(s):
    t0 = time.time()
    p = subprocess.Popen([sys.executable, '-B', '-s', str(code / 'parent41.py'), str(rel), pin, s], stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    k, q, t = 0, root / 'admin/HOLD_20261006_01.json', root / 'orders/ORDER_20261006_01.json'
    while p.poll() is None:
        if q.exists() and k < 2 and s == '20261006':
            time.sleep(.5); x = json.loads(q.read_bytes())
            if not k: print('  HOLD', x['state'], x['allowed'], x['fault']['kind'], x['fault']['category'], x['fault']['where'][-1])
            act = ('stage', 'end')[k]
            z = t.with_suffix('.part'); z.write_bytes(issue41.wire(dict(seed=20261006, hold=sha256(q.read_bytes()).hexdigest(), action=act, by='r'))); os.replace(z, t)
            time.sleep(3); print('  order', act, '->', 'still waiting' if p.poll() is None else 'ended'); k += 1
        time.sleep(.2)
    out, err = p.communicate()
    print(s, 'rc', p.returncode, 's %.0f' % (time.time() - t0), [(x.get('step'), x.get('state'), x.get('category')) for x in map(json.loads, out.decode().splitlines())][-2:], err.decode()[-200:], flush=True)
    if s == 'prelabel' and p.returncode:
        for f in sorted((root / 'admin').glob('prelabel_*_01.out')):
            x = json.loads(f.read_text().splitlines()[-1]); print('  ', f.name, x['state'], x.get('category'), x.get('where', [0])[-2:])
    return p.returncode
for s in ('check', 'prelabel', '20261006', 'all', '20261007') if kind not in ('int', 'slash') else ('check', 'prelabel'):
    step(s)
print('admin', [p.name for p in sorted((root / 'admin').iterdir()) if p.name.startswith(('ACCESS', 'HANDED', 'STATE', 'HOLD', 'EXIT_2'))])
o = here / 'opened.txt'
if o.exists():
    from collections import Counter
    c = Counter(o.read_text().split('\n')[:-1]); print('label files opened', len(c), 'most often', max(c.values()), 'by step', Counter(x.split()[0] for x in c))
