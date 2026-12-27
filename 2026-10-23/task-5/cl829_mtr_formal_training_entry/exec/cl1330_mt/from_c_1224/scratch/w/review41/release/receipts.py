"""Accepted-receipt digests exchanged between seeds and arms in the release: how far does it get, and what do the sealed records say?"""
from base import *
import copy
here = folder('receipts')
led = copy.deepcopy(PARTS['ledgers'])
a, b = led['20261006'], led['20261007']
was = a['F']['receipt'], a['O']['closed']
a['F']['receipt'], b['C']['receipt'] = b['C']['receipt'], a['F']['receipt']
a['O']['closed'], b['O_CERT']['closed'] = b['O_CERT']['closed'], a['O']['closed']
rel, pin = release(here, ledgers=led)
call(rel, pin, 'all')
root = here / 'root'
for s in SEEDS:
    print('  acceptance', s, json.loads((root / 'admin' / ('HANDED_%s.json' % s)).read_bytes())['acceptance'])
print('  joint', json.loads((root / 'admin/JOINT_step_01.json').read_bytes())['acceptance'])
with (root / 'records_20261006/stage_01/F').open('rb') as f:
    h = json.loads(f.readline())
print('  header of the sealed F of 06: source', h['source'][:16], 'order', h['order'][:16])
print('  accepted receipts of 06 F and 06 O were ', was[0][:16], was[1][:16])
print('  pins of 06 F in the release name another receipt, nothing compares them')
