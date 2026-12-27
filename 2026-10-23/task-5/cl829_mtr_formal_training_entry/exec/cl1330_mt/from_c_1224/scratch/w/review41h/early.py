"""early.py <dead run> : the seed as if its process had died just behind F_product; then the entry, the order, the whole chain."""
import sys
from lib import *
x = Case('new', at=Path(sys.argv[1]))
st = x.root / ('records_' + S) / 'stage_01'
to = x.aside(*[p for p in st.iterdir() if p.name not in ('F', 'F_product')])
log = x.admin / ('STORE_%s.jsonl' % S)
lines = log.read_bytes().splitlines(True)
log.write_bytes(b''.join(lines[:2]))
rc, _, said = x.entry(S)
print('without an order', rc, x.last())
x.order()
rc, _, said = x.entry('all')
h = J(x.handed)
print('all', rc, 'acceptance', h['acceptance'], 'open', h['open'], 'failure', h['handed']['failure'], 'receipts', sorted(h['handed']['receipts']))
for p in sorted(x.admin.glob('JOINT_step_*.json')):
    j = J(p)
    print('joint', j['acceptance'], 'status', j['status'], j['note'], j['out'][-900:])
print([(s['step'], s['state'], s.get('rc')) for s in said][-3:])
