
import json
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
H = HERE / 'inputs'
SEEDS = (20261006, 20261007, 20261008)
def roster(a, b, c, real=False):
    ordered = json.loads((HERE / 'roster.json').read_text(encoding='utf-8'))
    return {m['id']: m for m in ordered}, ordered
class Stream:
    def __init__(self, name, seed):
        self.z = np.load(HERE / ('%s_%d.npz' % (name, seed)))
        self.keys = json.loads((HERE / ('%s_%d_keys.json' % (name, seed))).read_text(encoding='utf-8'))
    def window(self, m):
        i = m['index_number']
        xy, sc, top = self.z['xy%d' % i], self.z['sc%d' % i], self.z['top%d' % i]
        return [(tuple(k), xy[j], sc[j], int(top[j])) for j, k in enumerate(self.keys[str(i)])]
def real_stream(name, seed):
    return Stream(name, seed), 'pin'
