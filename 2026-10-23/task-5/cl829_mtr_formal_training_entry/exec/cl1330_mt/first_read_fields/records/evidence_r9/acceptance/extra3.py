"""Review 2. A seed whose executed share is registered as absent; item 12a of the case 20 of extra2.py. Usage: extra3.py <seeds> <new folder> <folder of extra2>"""
import copy
import hashlib
import json
import shutil
import sys
from pathlib import Path
from extra1 import W, d, joint, out, state, write, N, X
from extra2_lib import supplement
import check_records39 as K
import check_statistics31
from staged_r9 import wire

g = out / 's06'
shutil.copytree(W / 's06', g)
line, _, rest = (g / 'F_product').read_bytes().partition(b'\n')
h = json.loads(line)
h['executed'] = dict(absent='independent W1')
(g / 'F_product').write_bytes(wire(h) + rest)
s, _ = state(d.SEEDS[0], 'C')
s = copy.deepcopy(s)
s['receipts']['F_product'] = hashlib.sha256((g / 'F_product').read_bytes()).hexdigest()
v = K.verdict(g)
print('records of the seed: exit', v[0], v[1], v[2], [x for x in v[4] if 'executed' in x])
seeds = [(s, [g])] + [state(x, 'C') for x in d.SEEDS[1:]]
r, p = joint(seeds)
root = write('joint', r, p, d.SEEDS)
code, bad, held = X.verdict(root, seeds)
print('joint members: exit', code, bad, 'held, not 12b:', [x for x in held if '12b' not in x], '\n  supplement', supplement(root))
for f in (Path(sys.argv[3]) / '0', Path(sys.argv[3]) / '20'):
    t = json.loads((f / N['statistics']).read_bytes())['beside_the_tables']['item_12a']
    print(f.name, {k: (x['mean_of_ratios'], x['per']['20261006']) for k, x in t.items() if k in ('swap|sign', 'native|donor')}, 'check_statistics31', check_statistics31.verdict(f / N['statistics'])[0])
