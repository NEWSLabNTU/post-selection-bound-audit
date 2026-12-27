from common_t import *
O = out_dir('t3')
L78 = drop_seeds('20261007', '20261008')
word = lambda n, t: (O / n).write_text(t, 'utf-8') and O / n
print('F the process of 06 died while it waited at HOLD_01; the owner\'s word for that question comes afterwards')
r = cut(O, 'waits_02', 'F', L78 + ('START_20261006_02', 'START_20261006_03', 'EXIT_20261006_02', 'EXIT_20261006_03', 'HANDED_', 'CHECK_', '20261006_02', '20261006_03', 'ORDER_'))
print('   HOLD_01', {k: v for k, v in J(r / 'admin/HOLD_20261006_01.json').items() if k in ('state', 'allowed')}, 'EXIT_01 rc', J(r / 'admin/EXIT_20261006_01.json')['rc'])
look(r, set())
own = word('own.txt', '2026-12-24 03:10\n20261006 accept')
answer(r, 'HOLD_20261006_01.json', 'accept', 'owner', own)
r2 = cut(O, 'waits_02', 'F2', L78 + ('START_20261006_03', 'EXIT_20261006_03', 'HANDED_', '20261006_03', 'ORDER_', 'CHECK_20261006_02'))
shutil.copy(r / 'orders/ORDER_20261006_01.json', r2 / 'orders/ORDER_20261006_01.json')
print('   then the line of 06 is given, the closing asks:')
look(r2, set())
s = sorted(p.name for p in (r2 / 'admin').glob('STATE_20261006_*.json'))[-1]
answer(r2, s, 'accept', 'owner', own)

print('G the second question about C: what look41 says about stage, what answer41 does')
r = cut(O, 'C_moved_03', 'G', L78 + ('EXIT_20261006', 'HANDED_', 'CHECK_', 'ORDER_20261006_02'))
for p in sorted((r / 'admin').glob('HOLD_*')):
    print('   ', p.name, J(p)['state'], J(p)['allowed'])
r = cut(O, 'C_again_03', 'G2', drop_seeds('20261008') + ('EXIT_20261007', 'HANDED_20261007', 'CHECK_20261007', 'ORDER_20261007_02', 'STATE_20261007_03', 'STATE_20261007_04'))
for p in sorted((r / 'admin').glob('HOLD_20261007*')):
    print('   ', p.name, J(p)['state'], J(p)['allowed'], 'answered', (r / 'orders' / p.name.replace('HOLD', 'ORDER')).exists() and J(r / 'orders' / p.name.replace('HOLD', 'ORDER'))['action'])
look(r, {argv(r, '20261007_01')})
answer(r, 'HOLD_20261007_02.json', 'stage', 'session')

print('H parent and seed 06 both died (no EXIT_01); the line of 06 was given, its closing is at work, the parent is there')
r = cut(O, 'review_03', 'H', L78 + ('EXIT_20261006', 'HANDED_', 'CHECK_20261006', 'STATE_20261006_02'))
import hashlib
pin = hashlib.sha256((r / 'admin/RELEASE.json').read_bytes()).hexdigest()
look(r, {argv(r, '20261006_02'), ('python', '-B', '-s', '/x/parent41.py', '/x/RELEASE.json', pin, '20261006')})

print('I a check by the session with 4 GB free')
r = cut(O, 'lasting_03', 'I', L78 + ('EXIT_20261006', 'HANDED_', 'ORDER_20261006_02'))
look(r, {argv(r, '20261006_01')}, free=4e9)
import answer41
disk = answer41.shutil.disk_usage
answer41.shutil.disk_usage = lambda p: disk(p)._replace(free=4e9)
try:
    answer41.main(r, 'HOLD_20261006_02.json', 'check', 'session')
except Exception as e:
    print('   refused:', e)
answer41.shutil.disk_usage = disk

print('J the seed given without the seconds')
r = cut(O, 'lasting_03', 'J', L78)
look41.processes = lambda: set()
for a in ((0, '20261006'), ('20261006',)):
    slept = []
    look41.time.sleep, was = (lambda s: slept.append(s) or (_ for _ in ()).throw(KeyboardInterrupt) if len(slept) > 2 else slept.append(s)), look41.time.sleep
    try:
        print('   ', a, '-> exit', look41.main(r, *a))
    except KeyboardInterrupt:
        print('   ', a, '-> stays', float(a[0]) / 86400, 'days')
    look41.time.sleep = was
r = cut(O, 'plain_03', 'J2', L78)
try:
    look41.main(r, 'all')
except Exception as e:
    print('    all without the seconds:', type(e).__name__, e)

print('N the spare disk answers with an I/O error (made up: every stat below it fails), 06 waits for a person')
r = cut(O, 'review_03', 'N', drop_seeds('20261008') + ('EXIT_20261007', 'HANDED_20261007', 'CHECK_20261007', 'ORDER_20261007', 'STATE_20261007'))
one = {argv(r, '20261007_01')}
look(r, one)
sp, stat = J(r / 'admin/RELEASE.json')['spare_root'], Path.stat


def broken(self, *a, **k):
    if str(self).startswith(sp):
        raise OSError(5, 'Input/output error', str(self))
    return stat(self, *a, **k)


Path.stat = broken
try:
    look(r, one)
except Exception as e:
    print('   look41 ends with', type(e).__name__, e)
Path.stat = stat
