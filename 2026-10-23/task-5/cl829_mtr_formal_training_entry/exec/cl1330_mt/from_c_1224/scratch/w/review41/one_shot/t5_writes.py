"""A full disk at each administrative write of seed 06 in turn; the parent killed while the seed waits; wrong, early, partial, repeated orders."""
from kit import *
here = new('writes')
path, sha = issue(here, faults={'seed_20261006': ['full:ACCESS:1', 'full:F.unsealed:1', 'stage:1', 'full:HOLD:3', 'full:F_product:1', 'log:2', 'full:CHECK:1', 'full:HANDED:1']})
root = here / 'root'
admin = root / 'admin'
prelabelled(path, sha)
print('== F journal cannot be begun (before the access)'); call(path, sha, '20261006')
said(root, '20261006_01.out'); listing(root, 'ACCESS*')
print('== ACCESS cannot be written'); call(path, sha, '20261006')
said(root, '20261006_02.out'); listing(root, 'ACCESS*'); opened(here)
print('== third start: the stage raises after F; HOLD fails three times; the first two log lines fail')
early = root / 'orders/ORDER_20261006_01.json'
early.write_bytes(wire(dict(seed=20261006, hold='ab' * 32, action='stage', by='too early')))
p = run41.entry(path, sha, '20261006')
until(admin / 'HOLD_20261006_01.json')
time.sleep(1.5)
print('     early order ignored, process waits:', p.poll() is None and not (admin / 'HANDED_20261006.json').exists())
p.kill(); p.communicate()
print('     the parent is dead now')
call(path, sha, '20261006')
h = H((admin / 'HOLD_20261006_01.json').read_bytes())
good = wire(dict(seed=20261006, hold=h, action='stage', by='reviewer'))
for name, bad in (('half of the right order', good[:40]), ('a list', b'[1]'), ('empty', b''), ('another seed', wire(dict(seed=20261007, hold=h, action='stage', by='x'))),
                  ('an action not offered', wire(dict(seed=20261006, hold=h, action='accept', by='x'))), ('nobody', wire(dict(seed=20261006, hold=h, action='stage', by='')))):
    early.write_bytes(bad)
    time.sleep(1.2)
    print('    ', name, '-> still waiting:', not (root / 'records_20261006/stage_04').exists())
order(root, '20261006', 1, 'stage')
seen = {'HOLD_20261006_01.json'}
t = time.time()
while not (admin / 'HANDED_20261006.json').exists() and time.time() - t < 90:
    for q in sorted(admin.glob('HOLD_*.json')):
        if q.name not in seen:
            x = J(q)
            print('     hold', q.name, x['state'], x.get('open'), x.get('fault', {}).get('kind') if isinstance(x.get('fault'), dict) else x.get('fault'), x['allowed'])
            k = int(q.stem.split('_')[2])
            (root / 'orders' / ('ORDER_20261006_%02d.json' % k)).write_bytes(early.read_bytes())     # the old order once more
            time.sleep(1.2)
            order(root, '20261006', k, x['allowed'][0])
            seen.add(q.name)
    time.sleep(.2)
time.sleep(1.5)
said(root, '20261006_03.out')
listing(root)
x = J(admin / 'HANDED_20261006.json')
print('     acceptance', x['acceptance'], x['judged'], [Path(f).name for f in x['folders']], sorted(x['handed']['receipts']), x['handed']['unrecorded'])
opened(here)
print('== the same line again'); call(path, sha, '20261006')
