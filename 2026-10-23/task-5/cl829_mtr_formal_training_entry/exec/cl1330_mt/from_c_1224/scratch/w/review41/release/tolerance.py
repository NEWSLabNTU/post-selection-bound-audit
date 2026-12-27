"""A tolerance nothing can meet: accepted by the release check and by the label-free pass."""
from base import *
here = folder('tolerance')
rel, pin = release(here, science=dict(tolerance=[0, 1e-9], cv_rule='last_two_valid', annotation_absent='empty_set'))
call(rel, pin, 'check')
call(rel, pin, 'prelabel')
p = start(rel, pin, '20261006')
admin, orders = here / 'root/admin', here / 'root/orders'
for k, action in ((1, 'stage'), (2, 'end')):
    h = admin / ('HOLD_20261006_%02d.json' % k)
    t = time.time()
    while not h.exists() and p.poll() is None and time.time() - t < 90:
        time.sleep(.2)
    time.sleep(.5)
    x = json.loads(h.read_bytes())
    print('  hold', k, x['state'], x['fault']['kind'], x['fault']['where'][-3:], '| labels opened', labels(here), '-> order', action, flush=True)
    tmp = orders / ('x%d.part' % k)
    tmp.write_bytes(wire(dict(seed=20261006, hold=sha(h.read_bytes()), action=action, by='review')))
    os.replace(tmp, orders / ('ORDER_20261006_%02d.json' % k))
out, err = p.communicate()
print('  seed step -> exit', p.returncode)
print('  records', sorted(q.relative_to(here / 'root').as_posix() for q in (here / 'root/records_20261006').rglob('*') if q.is_file()))
