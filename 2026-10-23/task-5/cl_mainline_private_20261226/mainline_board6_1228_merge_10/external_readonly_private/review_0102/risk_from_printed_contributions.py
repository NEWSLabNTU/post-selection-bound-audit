"""Exploratory arithmetic only. Inputs are printed aggregate tables, no window-level files.
Run from T5 with python -I -B -X utf8 cl_mainline_private_20261226/mainline_board6_1228_merge_10/external_readonly_private/review_0102/risk_from_printed_contributions.py.
Units mm. Keep original supports and weights. No resampling or inference."""
from decimal import Decimal as D
from pathlib import Path
from hashlib import sha256
import sys

def read(p):
    b = Path(p).read_bytes()
    print(p, sha256(b).hexdigest())
    return [''] + b.decode('utf-8-sig').splitlines()

def num(row, j):
    return D(row.split('|')[j].strip().replace('−','-').split()[0])

def consider(name, d, total):
    # d = signed contributions P - full-menu uniform A. Indices: both, row only, column only, neither.
    u,r,c,n = d
    print(name, 'P-A', total, 'classes', *d, 'rounded_sum_minus_printed_total', sum(d) - total)
    print('  replace P by full A on all / pair miss / row miss / col miss / neither',
          -total, u-total, -(c+n), -(r+n), -n)
    print('  max over two actions per bit-group, using pooled groups and displayed contributions')
    for bit, hit, miss in [('pair',u,total-u),('row',u+r,c+n),('column',u+c,r+n),('either',u+r+c,n)]:
        print('    ',bit, 'max gain', max(D(0),-hit)+max(D(0),-miss))
    print('  row-miss savings, row-hit cost of abandoning P', -(c+n), u+r)

print('Python',sys.version.split()[0],'No sampling. Aggregate arithmetic only.')
ab=read('cl_mainline_private_20261226/mainline_board6_1228_merge_10/external_readonly_private/review_0102/AutoBot_private/AUTOBOT_WOMD_HIT_COMPOSITION_r2.md')
nd=read('WITHHELD_INPUTS/record_040')
nd0=read('WITHHELD_INPUTS/record_009')
wf=read('cl_mainline_private_20261226/mainline_board6_1228_merge_10/external_readonly_private/review_2133/DELIVERY_CC_SUPP02_SUPP03_SUPP04_20270101_PRIVATE.md')
wf0=read('cl_mainline_private_20261226/wf_nuplan_heldout_join_20261231/external_readonly_reviews/verify_weighting_20270101.txt')
wf1=read('cl_mainline_private_20261226/wf_nuplan_heldout_join_20261231/external_readonly_reviews/CC_WF_READBACK_AND_MTR_PREFLIGHT_20270101_PRIVATE.txt')
cc=read('cl_mainline_private_20261226/mainline_board6_1228_merge_10/external_readonly_private/review_0102/DELIVERY_CC_SUPP06_20270102_PRIVATE.md')
for start,k in [(67,'06'),(81,'07'),(95,'08'),(109,'three')]:
    consider('AB WM '+k, [num(ab[i],2)+num(ab[i],3) for i in range(start,start+4)], num(ab[start+6],2))
for j,k in enumerate(['06','07','08','three'],2):
    consider('ND WM '+k,[num(nd[i],j) for i in (69,77,85,93)],num(nd0[15],j))
for start,k in [(245,'native'),(226,'calibrated')]:
    consider('WF nuPlan '+k,[num(wf[i],8) for i in range(start,start+4)],num(wf[start+4],8))
bs,gu=map(D,wf0[46].split()[-5:-3])
xwin,xloss=(gu+bs)/2,(gu-bs)/2
print('WF nuPlan calibrated S only vs N6, full-window positive and negative contributions',xwin,xloss)
print('gain from abstention = loss capture *',xloss,'- forgone win fraction *',xwin)
print('break-even ratio',xwin/xloss,'loss capture at .1 sacrificed',D('0.1')*xwin/xloss)
print('S-CG binary gates, common rule and seed-specific rule. CG replaces S, post-hoc empirical ceiling only.')
for j in (2,3,4,5):
    gain=[-D(wf1[i].split('|')[j].split('/')[-1].strip().strip('*').replace('−','-')) for i in range(200,204)]
    print(j,gain,'max gain',sum(max(D(0),x) for x in gain))
print('CC06 fixed S comparator: pooled displayed point by seed-specific rule')
for i in (90,91,92,93,95,110,111,112,113):
    print(i,cc[i])
