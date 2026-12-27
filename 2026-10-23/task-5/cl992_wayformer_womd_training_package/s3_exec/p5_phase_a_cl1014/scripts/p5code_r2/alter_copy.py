"""CL1014 violation helpers on a COPY of a builder output (never the original):
  inject OUT KEY   : add the future-derived field center_gt_trajs (zeros, 60x4) to record KEY   (P3 case V3)
  bump   OUT KEY   : add 1.0 to obj_trajs[0,0,0] of record KEY                               (P4 case V5)"""
import sys
from pathlib import Path
import h5py, numpy as np
op, out, key = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
assert '/cases_r2/V' in str(out), 'refusing to alter anything but a violation-case copy'
with h5py.File(out / '0.h5', 'r+') as f:
    g = f[key]
    if op == 'inject':
        g.create_dataset('center_gt_trajs', data=np.zeros((60, 4), np.float32))
    elif op == 'bump':
        a = g['obj_trajs'][()]; a[0, 0, 0] += 1.0
        del g['obj_trajs']; g.create_dataset('obj_trajs', data=a, compression='lzf', chunks=a.shape)
    else:
        raise SystemExit('unknown op')
print('ALTERED', op, key)
