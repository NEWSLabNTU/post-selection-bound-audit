"""The rare joint folders under the altered check_extra40 (the list of registered markers exempt)."""
from kit import *
import check_extra40_fix as X, check_extra39 as X39
T = R.parent / 'ff10_t1'
for root, f in (('joint_s06_flat', T40 / 's06_flat'), ('joint_s06_still', T40 / 's06_still'), ('jt_s06_top1', T / 's06_top1'), ('joint_s06', T40 / 's06')):
    st = [(J(p / 'receipts.json')['handed'], [p]) for p in ((f, T40 / 's07', T40 / 's08') if root != 'jt_s06_top1' else (f, T / 's07', T / 's08'))]
    r = [m.verdict(R / root, st)[:2] for m in (check_extra40, X)]
    print(root, '40:', r[0], '| altered:', r[1])
