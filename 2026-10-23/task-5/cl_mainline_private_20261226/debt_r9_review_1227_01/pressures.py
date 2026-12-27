"""Read only named six-board and MTR authorized final paired summary."""
from pathlib import Path
import json,re,math
from hashlib import sha256
def read(src,sha):
    b=Path(src).read_bytes()
    v=sha256(b).hexdigest()
    print('digest observed',v,'expected',sha)
    assert v==sha
    return b.decode('utf-8-sig')
D=read(r'cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md','3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258').splitlines()
T=json.loads(read(r'cl_mainline_private_20261226\mtr_womd_sc_resume_1227\tail.json','946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8'))
def extract(line, col):
    s=D[line-1].split('|')[col].strip().replace('−','-')
    return tuple(map(float,re.findall(r'-?\d+\.\d+',s)))
def calc(row,x,l,u,expected):
    q=x/(x-l)
    print(row,'D L U',x,l,u,'ratio',q,'floor',math.floor(q*100)/100,'expect floor if ordinary',expected,'lower at 1.60',x-1.60*(x-l))
    if expected:assert math.floor(q*100)==expected
for a,b,d,name in [(87,3,166,'WF S-CG'),(88,3,234,'WF S-N6'),(88,2,122,'NDP S-N6'),(114,4,None,'WF envelope for ten, simultaneous')]:
    calc(name,*extract(a,b),d)
A=T['by_support']['all']; O=T['by_support']['own']
for j,d in [('N6|F0',161),('M1',129)]:
    pair=A['pairs'][j]
    for key in ['ordinary95','simultaneous95']:
        calc('MTR S-'+j+' '+key,pair['point'],*pair[key],d if key=='ordinary95' else None)
donor=T['donor']['all']
calc('MTR S-borrow',donor['point'],*donor['A95'],159)
for j in ['all','own']:
    a=T['by_support'][j]
    print('CG, simultaneous 95 and point',j,a['pairs']['CG|F0']['simultaneous95'],a['pairs']['CG|F0']['point'])
    print('CG/S, vs calibration',a['arms']['CG|F0']['increment']/a['arms']['S|F0']['increment'],'vs native',a['arms']['CG|F0']['native']/a['arms']['S|F0']['native'])
# Bounds for S only. 07 share of all S-only windows is minimized when others max and 07 min.
n=O['n']
arr=[(r['acted']['S|F0'],r['acted']['CG|F0']) for r in O['counts']]
lo=[max(0,s-c) for s,c in arr];up=[min(s,n-c) for s,c in arr];sums=sum(s for s,c in arr)
print('seed count ranges',lo,up,'only S fraction per seed, lower',[lo[j]/x[0] for j,x in enumerate(arr)])
print('sum and S only, fraction',sums,[sum(lo),sum(up)],[sum(lo)/sums,sum(up)/sums])
print('07 share of lower total',lo[1]/sum(lo),'possible actual share range',[lo[1]/(lo[1]+up[0]+up[2]),up[1]/(up[1]+lo[0]+lo[2])])
print('07 raw S action fraction',arr[1][0]/n,'conditional on replaceability')
print('interpretation: no joint action counts and no paired contribution by seed in this input. No fold-dependence rescaling fitted.')