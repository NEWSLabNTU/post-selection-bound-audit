"""Do two ledgers of the same actions differ only where the size of the batch an action ran in differs?  CPU, read-only, no labels.
usage: python -B batch_size_classes.py A_DIR B_DIR NAME
Every action gets the size of its batch in A and in B (real partial tails included) and its place in that batch.  Counted per class: actions,
bitwise equal actions, largest position gap; and, for actions whose batch size is the same in both, whether the place in the batch changed."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_ledgers as C


def sizes(a, header, n):
    bs = header['batch_size']
    where = a['run_position'] if 'run_position' in a else np.arange(n)
    start = where // bs * bs
    return np.minimum(bs, n - start), where - start


def main(v):
    ha, ra = C.rows_of(v[0])
    hb, rb = C.rows_of(v[1])
    table = {}
    for x, y in zip(ra, rb):
        a, _ = C.shard(v[0], x)
        b, _ = C.shard(v[1], y)
        n = len(a['top1'])
        (sa, pa), (sb, pb) = sizes(a, ha, n), sizes(b, hb, n)
        eq = C.rows_equal(a, b)[1]
        gap = C.xy_gap(a['traj'], b['traj'])
        for name, m in (('same_size_same_place', (sa == sb) & (pa == pb)), ('same_size_other_place', (sa == sb) & (pa != pb)), ('other_size', sa != sb)):
            if m.any():
                t = table.setdefault(name, {'actions': 0, 'bitwise_equal': 0, 'above_0.1mm': 0, 'above_1mm': 0, 'max_gap_mm': 0.0})
                t['actions'] += int(m.sum())
                t['bitwise_equal'] += int(eq[m].sum())
                t['above_0.1mm'] += int((gap[m] > C.INVESTIGATE).sum())
                t['above_1mm'] += int((gap[m] > C.LINE).sum())
                t['max_gap_mm'] = max(t['max_gap_mm'], float(gap[m].max() * 1000))
    print('CLASSES', json.dumps({'pair': v[2], 'classes': table}, sort_keys=True))


if __name__ == '__main__':
    main(sys.argv[1:])
