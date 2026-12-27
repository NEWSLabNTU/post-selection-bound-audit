"""The same set through the entry with the usual tolerance 1e-8 mm, 1e-9: an ordinary release, nothing wrong in it."""
from base import *
import base
here = folder('natural_run')
src = ME / 'natural_01/issue'
doc = json.loads(sorted(src.glob('*/RELEASE.json'))[0].read_bytes())
base.PARTS = {k: doc[k] for k in ('inputs', 'ledgers', 'tables', 'labels', 'counts')}
rel, pin = release(here)
print('tolerance', json.loads(rel.read_bytes())['science']['tolerance'])
call(rel, pin, 'prelabel')
for seed in SEEDS:
    p = start(rel, pin, seed)
    admin, orders = here / 'root/admin', here / 'root/orders'
    for k, action in ((1, 'stage'), (2, 'end')):
        h = admin / ('HOLD_%s_%02d.json' % (seed, k))
        while not h.exists() and p.poll() is None:
            time.sleep(.2)
        if not h.exists():
            break
        time.sleep(.5)
        x = json.loads(h.read_bytes())
        print('  hold', k, x['state'], x['allowed'], x['fault']['kind'], x['fault']['where'][-3:], '-> order', action, flush=True)
        tmp = orders / ('x%s%d.part' % (seed, k))
        tmp.write_bytes(wire(dict(seed=int(seed), hold=sha(h.read_bytes()), action=action, by='review')))
        os.replace(tmp, orders / h.name.replace('HOLD', 'ORDER'))
    p.communicate()
    print('  seed', seed, '-> exit', p.returncode, '| labels opened', labels(here), flush=True)
    if p.returncode:
        break
