"""Only algebra on previously reported rounded contributions. No window data, no resampling.
From T5: python -I -B -X utf8 cl_mainline_private_20261226/mainline_board6_1228_merge_10/external_readonly_private/review_0102/risk_frequency_from_reported_rows.py
"""
from decimal import Decimal
from pathlib import Path
from hashlib import sha256
import sys
print('Python',sys.version.split()[0],'printed summaries only, no random draws')
def read(path):
    b=Path(path).read_bytes()
    print(path,sha256(b).hexdigest())
    return ['']+b.decode('utf-8-sig').splitlines()
def num(row,j):
    return Decimal(row.split('|')[j].strip().split()[0].replace('−','-').strip('%'))
def report(name, win,tie,lose,winsum,losssum):
    exposure=win+tie+lose
    # Shares have a common multiplicative factor that cancels, separately per cell.
    print(name,'S better, tied, worse in class (%)',*[round(x*100/exposure,3) for x in (win,tie,lose)])
    print('S positive, negative masses (mm), net',winsum,losssum,winsum-losssum,
          'average loss per loss / average win per win',round(losssum*win/(winsum*lose),5))
a=read('cl_mainline_private_20261226/mainline_board6_1228_merge_10/external_readonly_private/review_0102/AutoBot_private/AUTOBOT_WOMD_MISS_COST_20270102.md')
n=read('WITHHELD_INPUTS/record_v2_739d1f43c4529a3a817226cd')
w=read('cl_mainline_private_20261226/mainline_board6_1228_merge_10/external_readonly_private/review_0102/DELIVERY_CC_SUPP07_PART1_20270102_PRIVATE.md')
for i,label in ((245,'neither'),(246,'pair miss'),(247,'slot miss')):
    report('AB WOMD native '+label,*(num(a[i],j) for j in range(3,8)))
for i,label in ((125,'neither'),(130,'pair miss'),(135,'slot miss')):
    report('ND WOMD native '+label,*(num(n[j],5) for j in range(i,i+5)))
for i,j,origin in [(291,303,'native'),(149,163,'calibrated')]:
    for k,label in enumerate(['neither','pair miss','slot miss']):
        report('WF nuPlan '+origin+' '+label,*(num(w[i+k],b) for b in [2,3,4]),num(w[j+2*k],2),num(w[j+2*k+1],2))
