"""Print raw, stored synthetic fields only. No computation of experimental quantities."""
from pathlib import Path
import numpy as np
root=Path(r'cl_supp04_paired_futures_20261229\next_n\step_p\records')
for s in [20261006,20261007,20261008]:
    with np.load(root/('seed_%d.npz'%s),allow_pickle=False) as z:
        print(s,z['cols'])
        for i in range(15):
            print(i,z['gates'][i], z['ordinals'][i],repr(float(z['actual'][i,2])),repr(float(z['reference'][i,2])))
with np.load(root/'paired.npz',allow_pickle=False) as z:
    print(z.files,z['cols'],z['eligible'][0],z['eligible_reference'][0])