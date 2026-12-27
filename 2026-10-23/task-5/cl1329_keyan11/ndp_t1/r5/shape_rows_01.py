"""Print the structure (key, type, list length, nested shape) of one seed's private files from a PC walk output on
invented data (research 11, 2026-12-23).  No values are printed.  usage: shape_rows_01.py <out folder> <seed>"""
import json, sys
from pathlib import Path

import numpy as np

out, seed = Path(sys.argv[1]), sys.argv[2]


def shape(x, depth=0):
    if isinstance(x, dict):
        return '{' + ', '.join('%s: %s' % (k, shape(v, depth + 1)) for k, v in sorted(x.items())) + '}' if depth < 2 \
            else 'dict(%d)' % len(x)
    if isinstance(x, list):
        inner = shape(x[0], depth + 1) if x else '-'
        return 'list(%d)[%s]' % (len(x), inner)
    return type(x).__name__


row = json.loads((out / seed / 'actions.jsonl').read_bytes().splitlines()[0])
for k in sorted(row):
    print('row', k, shape(row[k]))
doc = json.loads((out / seed / 'seed.json').read_bytes())
for k in sorted(doc):
    print('seed.json', k, shape(doc[k], 1))
with np.load(out / seed / 'components.npz', allow_pickle=False) as z:
    for k in sorted(z.files):
        print('npz', k, z[k].dtype, z[k].shape)
