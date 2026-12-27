"""usage: python -B kept_count.py LEDGERS_DIR      label-free: in how many actions of the formal ledgers of 06 and 07 is the first of the six kept trajectories not the most probable of the 64; the three fields only"""
import json
import sys
from pathlib import Path
import numpy as np
for name in ('prod_formal_s06', 'prod_formal_s07'):
    d = Path(sys.argv[1]) / name
    n = other = stored = ties = second = 0
    windows = json.loads((d / 'index/INDEX.json').read_bytes())['windows']
    for r in windows:
        with np.load(d / r['file']) as z:
            p, kept, top = z['probs'], z['kept_ids'], z['top1'].reshape(-1)
        best = (p == p.max(1, keepdims=True)).argmax(1)
        n += len(p)
        other += int((kept[:, 0] != best).sum())
        stored += int((top != best).sum())
        ties += int(((p == p.max(1, keepdims=True)).sum(1) > 1).sum())
        second += int((kept[:, 1] != best).sum())
    print('COUNT %s windows %d actions %d | kept position 0 is not the top-1 %d | stored top1 differs from the recomputed one %d | largest probability shared by several %d | kept position 1 is not the top-1 %d' % (name, len(windows), n, other, stored, ties, second), flush=True)
print('COUNT_END')
