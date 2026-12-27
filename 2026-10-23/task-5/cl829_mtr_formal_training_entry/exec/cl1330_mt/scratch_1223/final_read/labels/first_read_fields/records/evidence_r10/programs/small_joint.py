"""Joint folder made by the programs themselves from a seed with small cells: accepted?"""
import sys, json
from kit import *
kind = sys.argv[1]
r, root, st, rc = joint([T40 / kind, T40 / 's07', T40 / 's08'], 'joint_' + kind)
j = J(root / 'MTR_F_PROJECTION_PRIVATE.json')
print('writer', rc[:2], '| site.suppressed is a', type(j['site']['suppressed']).__name__, 'of', len(j['site']['suppressed']))
print(j['site']['suppressed'][:8])
code, bad, held = check_extra40.verdict(root, st)
print('check_extra40 exit', code, 'bad', bad, 'held', len(held))
