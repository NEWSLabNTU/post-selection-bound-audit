"""241, bound python -I -B. W3 on the bound phase.check_chain with the walk receipts, after return 07.
usage: neg_w3_241.py WALK_ROOT
intact chain passes; one character of one prior digest changed is refused; a stop is refused."""
import json, os, sys
from pathlib import Path

root = Path(sys.argv[1])
os.umask(0o077)
sys.path.insert(0, str(root / 'service'))
sys.path.insert(1, str(root / 'code'))
import cards, phase
r = cards.release()
names = list(cards.ORDER[:5])
pins = {k: cards.digest(root / (k + '.done.json')) for k in names}
cfg = json.loads((root / 'inventory.json').read_bytes())['241']


def attempt(prior):
    ctx = phase.Context(cfg, dict(prior=prior, inventory_sha256=r['inventory_sha256'], item13_sha256=r['item13_sha256']))
    try:
        return 'PASS %d' % len(phase.check_chain(ctx, names))
    except Exception as e:
        return 'REFUSED ' + type(e).__name__


res = dict(intact=attempt(pins))
h = pins['s20261006']
res['one_character'] = attempt(dict(pins, s20261006=('0' if h[0] != '0' else '1') + h[1:]))
stop = root / 's20261006.stop.json'
cards.new(stop, dict(status='STOP', phase='s20261006', note='planned W3 case'))
res['stop_present'] = attempt(pins)
box = root / 'neg_w3'
box.mkdir(mode=0o700, exist_ok=True)
os.rename(stop, box / 'planned_stop_s20261006.json')
res['intact_again'] = attempt(pins)
print('JSON ' + json.dumps(res))
