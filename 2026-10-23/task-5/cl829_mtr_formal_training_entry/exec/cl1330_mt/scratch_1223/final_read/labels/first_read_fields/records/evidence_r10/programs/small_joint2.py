"""As small_joint.py on the trial's other rare seeds; and the shortest list that is refused."""
import sys, json
from kit import *
T = R.parent / 'ff10_t1'
for kind in sys.argv[1:]:
    folders = [T / kind, T / 's07', T / 's08']
    v = K.verdict(folders[0])
    r, root, st, rc = joint(folders, 'jt_' + kind)
    j = J(root / 'MTR_F_PROJECTION_PRIVATE.json')
    code, bad, held = check_extra40.verdict(root, st)
    print(kind, '| records', v[0], v[1], v[2], v[3], '| writer', rc[0], '| hidden', len(j['site']['suppressed']), '| joint exit', code, bad)
