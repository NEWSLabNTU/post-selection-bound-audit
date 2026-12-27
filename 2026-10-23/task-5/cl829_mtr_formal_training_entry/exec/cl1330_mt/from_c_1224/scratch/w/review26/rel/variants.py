"""variants.py <new folder> int|slash|late : the bindings or one scene differ in one harmless way; check, prelabel, 20261006 as on the site.
int    locators[...].sdc_id is a number (the Wayformer reader compared str(...))          slash  proto_dir ends with '/' (it compared Path(...))
late   in one scene every time from step 40 on is 0.06 s later; the 30 future flags stay valid, the past is untouched"""
import json, os, pickle, subprocess, sys, time
from hashlib import sha256
from pathlib import Path
C = Path(__file__).resolve().parent
sys.path[:0] = [str(C / 'copy/rehearsal'), str(C / 'copy/code')]
import dress42, issue41
here, what = C / sys.argv[1], sys.argv[2]
here.mkdir(mode=0o700)
root, base = here / 'root', C / 'dress/set'
g = dress42.Generated(base, n=60)
labels = json.loads((base / 'converted.json').read_bytes())
b = json.loads(Path(labels['bindings']['path']).read_bytes())
put = lambda p, d: (p.write_bytes(d), dict(path=str(p), sha256=sha256(d).hexdigest()))[1]
if what == 'int':
    for x in b['locators'].values(): x['sdc_id'] = int(x['sdc_id'])
elif what == 'slash':
    b['annotations']['proto_dir'] += '/'
else:
    x = b['locators'][g.ids[30]]; p = Path(x['path']); s = pickle.loads(p.read_bytes())
    ts = s['metadata']['ts']; ts[40:] = ts[40:] + ts.dtype.type(.06)
    x.update(put(p.with_name('sd_late.pkl'), pickle.dumps(s, protocol=pickle.HIGHEST_PROTOCOL)))
    import labels_try42 as L, contextlib, io, numpy as np
    ds, route = L.native()
    with contextlib.redirect_stdout(io.StringIO()): o, = ds.process(ds.preprocess(pickle.loads(p.with_name('sd_late.pkl').read_bytes())))
    y = np.asarray(o['center_gt_trajs'])[:30, :2].astype(float)
    print('the Wayformer route on this scene: valid', bool(np.asarray(o['center_gt_trajs_mask'])[:30].all()), 'truth as before', bool(np.array_equal(y, g.scene(30).y)))
labels['bindings'] = put(base / ('BINDINGS_%s.json' % here.name), issue41.wire(b))
h = C / 'once_hooks.py'
rel, sha = issue41.issue(here / 'issue', C / 'copy/code', dict(g.entries(), labels=labels), root=str(root), run='variant', science=dict(tolerance=[1e-7, 1e-10], cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows'),
    rehearsal=dict(root=str(C), files='generated', module=dict(path=str(h), sha256=sha256(h.read_bytes()).hexdigest()), args=dict(generated=dict(root=str(base), n=60), breaks={})))
env = {k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'TEMP', 'TMP', 'PYTHONPATH') if k in os.environ}
for s in ('check', 'prelabel', '20261006'):
    p = subprocess.Popen([sys.executable, '-B', '-s', str(C / 'copy/code/parent41.py'), str(rel), sha, s], stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    q = root / 'admin/HOLD_20261006_01.json'
    while p.poll() is None:
        if q.exists():
            time.sleep(.3); x = json.loads(q.read_bytes())
            print('  HOLD', x['state'], 'allowed', x['allowed'], x['fault']['category'], x['fault']['where'][-2:])
            t = root / 'orders/ORDER_20261006_01.json'; t.write_bytes(issue41.wire(dict(seed=20261006, hold=sha256(q.read_bytes()).hexdigest(), action='end', by='r')))
            p.wait()
        time.sleep(.2)
    out, err = p.communicate()
    print(s, 'rc', p.returncode, err.decode()[-200:], flush=True)
    for f in sorted((root / 'admin').glob('prelabel_*_01.out')) if s == 'prelabel' and p.returncode else ():
        x = json.loads(f.read_text().splitlines()[-1]); print('  ', f.name, x['state'], x.get('category'), x.get('where', [0])[-2:])
    if p.returncode: break
print('ACCESS written:', (root / 'admin/ACCESS_20261006.jsonl').exists())
