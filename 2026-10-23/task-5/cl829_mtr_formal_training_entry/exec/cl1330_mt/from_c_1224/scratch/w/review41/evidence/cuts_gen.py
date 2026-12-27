"""History cuts of the generated 60-window set for the roster and for the whole stage list."""
import sys
from pathlib import Path
import numpy as np
W = Path(__file__).resolve().parent
sys.path[:0] = [str(W / 'snap2/first_read_parent' / x) for x in ('rehearsal', 'code')]
import generated41 as g
x = g.Generated(W / 'gen60_never_written', n=60)
rows = [x._scene(i).stage for i in range(x.n + g.EXTRA)]
values = lambda rs: [o['history_valid_frames'] for r in rs for k in ('context', 'outside') for o in r[k]]
for n, rs in (('roster', rows[:x.n]), ('whole list', rows)):
    v = values(rs)
    print(n, len(rs), len(v), np.quantile(v, [1/3, 2/3]))
print('folder written:', (W / 'gen60_never_written').exists())
