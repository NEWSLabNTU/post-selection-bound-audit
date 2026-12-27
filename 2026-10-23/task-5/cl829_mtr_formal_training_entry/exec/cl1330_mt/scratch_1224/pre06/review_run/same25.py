"""Review only: is the quick look's band the band of the sealed record, in disk mode? No label."""
import json, sys
from pathlib import Path
import numpy as np
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent / 'kit/rehearsal'), str(here.parent / 'kit/code')]
import common41 as c
from fit29 import joint
from read53_records import record
q = json.loads((here / 'quick25/000.json').read_bytes())['bands']
_, p = record(here / 'run25/planted/root/records_20261006/stage_01/F_product')
d = c.registered(len(p['W4']))
print({k: (q[k] == list(joint.band(p[k], d))) for k in ('W4', 'W2', 'W1')}, 'W2 not all zero', bool(p['W2'].any()))
h = json.loads((here / 'run25/planted/root/admin/HANDED_20261006.json').read_bytes()); a = json.loads((here / 'run25/planted/root/admin/PRELABEL_20261006.json').read_bytes())
print('files of a pass', a['files'], 'of the seed step', h['files'], '| bytes', a['bytes'], h['bytes'])
import collections
s = json.loads((here / 'FREE60.json').read_bytes())
size = lambda r: sum(x.stat().st_size for x in Path(r).rglob('*.npz'))
print('MB: histories %.0f' % (size(s['inputs']['npz_root']) / 1e6), {k: round(size(s['ledgers']['20261006'][k]['root']) / 1e6, 1) for k in ('F', 'C', 'O', 'O_CERT')}, 'bytes per action of F %.0f' % (size(s['ledgers']['20261006']['F']['root']) / s['counts'][1]), 'per order row %.0f' % (size(s['ledgers']['20261006']['O']['root']) / s['counts'][2]))
