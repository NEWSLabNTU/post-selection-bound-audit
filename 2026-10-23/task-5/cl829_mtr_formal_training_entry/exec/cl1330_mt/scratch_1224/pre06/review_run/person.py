"""Review only: what chain48.answer gives at each stop seed41.py can make (state, allowed as written there), and whether seed41.wait would take that order (action in allowed)."""
import json, sys
from pathlib import Path
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent / 'kit/rehearsal'), str(here.parent / 'kit/code')]
import chain48
from store41 import wire, sha
CASES = [('stage_failed, truth scanned, first', '20261006', ('stage', 'end'), 1), ('stage_failed, second time', '20261006', ('stage', 'end'), 2), ('stage_failed, truth not scanned', '20261006', ('end',), 1),
         ('records_open, F_product there', '20261006', ('finish', 'accept', 'end'), 1), ('records_open, F_product not there', '20261006', ('finish', 'end'), 1), ('C_failed', '20261006', ('stage', 'accept'), 1),
         ('F_differs', '20261006', ('accept', 'end'), 1), ('acceptance_refused, verdict', '20261006', ('check', 'accept', 'end'), 1), ('acceptance_refused, no verdict', '20261006', ('check', 'end'), 1),
         ('receipt_not_written', '20261006', ('finish',), 1), ('unexpected', '20261006', ('end',), 1)]
class P:
    def __init__(self, orders, n): self.orders, self.n, self.k = orders, n, 0
    def poll(self):
        self.k += 1
        return 0 if len(list(self.orders.glob('ORDER_*.json'))) >= self.n or self.k > 6 else None
for i, (name, seed, allowed, times) in enumerate(CASES):
    root = here / 'person' / ('%02d' % i)
    (root / 'admin').mkdir(parents=True); (root / 'orders').mkdir()
    for k in range(1, times + 1):
        (root / 'admin' / ('HOLD_%s_%02d.json' % (seed, k))).write_bytes(wire(dict(seed=int(seed), state=name.split(',')[0], allowed=list(allowed), fault=dict(kind='X', where=[]))))
    chain48.time.sleep = lambda s: None
    holds = chain48.answer(root, P(root / 'orders', times))
    x = json.loads((root / 'orders' / ('ORDER_%s_%02d.json' % (seed, times))).read_bytes())
    h = sha((root / 'admin' / ('HOLD_%s_%02d.json' % (seed, times))).read_bytes())
    print('%-40s allowed %-32s answer %-7s taken by wait(): %s' % (name, allowed, x['action'], x['action'] in allowed and x['hold'] == h and x['seed'] == int(seed)))
