"""CL1148: the training stores keep world coordinates as float32. How much does that rounding move a per-stratum median? Label-free: the Top-1 points of the 5,858 evaluation windows (133 rows) stand in for future points;
they are rounded to float32 in world coordinates, once as they are and once with every window moved to where one float32 step is 1/64 m (x + 200,000 m), and the medians of host_effect.py are compared. Prints differences only."""
import sys
from pathlib import Path

import numpy as np

sys.argv = sys.argv[:1]; src = (Path(__file__).resolve().parent / 'host_effect.py').read_text(encoding='utf-8'); exec(compile(src.split('\nfor seed in RUN:')[0], 'host_effect.py', 'exec'))
for seed in RUN:
    B = rows133(seed); ids = sorted(B); b = top1(B, ids)
    for name, move in (('as_recorded', 0.0), ('all_at_200_km', 200000.0)):
        R = {}
        for w in ids:
            xy, sc = B[w]; R[w] = ((xy + (move, 0.0)).astype(np.float32).astype(np.float64) - (move, 0.0), sc)
        a = top1(R, ids); d, ratio, _ = compare(a, b); print(f'ROUNDING {seed} {name} largest_point_change_m {np.abs(a - b).max():.1e} largest_median_change_m {d.max():.1e} median_of_changes_m {np.median(d):.1e} largest_over_sampling_error {ratio.max():.3f}')
