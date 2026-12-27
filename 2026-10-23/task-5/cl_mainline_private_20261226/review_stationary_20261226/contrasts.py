"""Aggregate paper check. No individual data or research code is loaded."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from bisect import bisect_right
from statistics import mean
from decimal import Decimal as D
ROOT=Path(__file__).resolve().parents[2]
def check(key,seen,want):
    print(key,'observed',seen,'expected',want,flush=True)
    if seen!=want:raise SystemExit(2)
f=ROOT/'cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md'
raw=f.read_bytes()
check('B3',sha256(raw).hexdigest(),'bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470')
lines=['']+raw.decode('utf-8-sig').splitlines()
def cell(i):return [s.strip() for s in lines[i].strip().strip('|').split('|')]
check('same measured speed (two old cells)', 'windows=5858 equal=5858 max_abs_diff=0.0' in lines[86],True)
masks={}
for model,li,start,first in [('NDPNet',103,125,108),('AutoBot',104,140,113)]:
    ct,el=[list(map(int,z.split(','))) for z in cell(li)[1:3]]
    n=sum(ct)
    check('old full size '+model,n,5858)
    thresholds=[list(map(D,cell(i)[3].split(', '))) for i in range(first,first+5)]
    check('model and outer folds',[(cell(i)[0],cell(i)[1]) for i in range(first,first+5)],[(model,str(j)) for j in range(5)])
    third=[r[2] for r in thresholds]
    fourth=[r[3] for r in thresholds]
    print('3rd and 4th cut ranges (published rounded)',model,min(third),max(third),min(fourth),max(fourth))
    eps=D('0.00005')
    check('even allowing rounding: 3rd < .05 < 4th',max(third)+eps<D('.05')<min(fourth)-eps,True)
    masks[model]=(min(third)-eps,max(third)+eps,sum(ct[:3]))
    rows=[cell(start+j) for j in range(10)]
    check('row identities',[(r[0],int(r[1])) for r in rows],[('v'+str(j),ct[j]) for j in range(10)])
    def total(k,idx):return sum(ct[j]*Q(rows[j][k].split()[0]) for j in idx)
    low,rest=range(3),range(3,10)
    s0,cg0,d0,s1,cg1,d1=(total(i,j) for j in (low,rest) for i in (8,5,9))
    check('aggregate closure allowing 3 separately rounded columns',abs(s0-cg0-d0)+abs(s1-cg1-d1)<=n*Q('0.0015'),True)
    t=sum(ct[:3]);u=n-t
    print('AGGREGATE RECONSTRUCTION from displayed rows |',model,'n0 n1 eligible0 eligible1',t,u,sum(el[:3]),sum(el[3:]))
    # Scalar R uses low S and remaining S-CG, matching the directly reported contrast.
    amounts={'D0':d0/t,'D1':d1/u,'D0-D1':d0/t-d1/u,'S_low':s0/t,'CG_low':cg0/t,
      'low_S_contrib':s0/n,'low_CG_contrib':cg0/n,'low_D_contrib':d0/n,'rest_D_contrib':d1/n,
      'original_direct':(d0+d1)/n,'original_arms':(s0+s1-cg0-cg1)/n,'R_direct':(s0+d1)/n,'R_arms':(s0+s1-cg1)/n,
      'R=0 boundary for D1':-s0/u,'share0':Q(t,n)}
    for k,v in amounts.items():print(model,k,'%.8f'%v)
    check('decomposition bound with each displayed point rounded at 0.001',abs(amounts['R_direct']-amounts['R_arms'])<=Q('0.0015')*u/n,True)
    check('R sign stable across the rounding interval',abs(amounts['R_direct'])>Q('0.0005'),True)
a,b=masks['NDPNet'],masks['AutoBot']
check('all NDPNet third cuts < all AutoBot third cuts with rounding',a[1]<b[0],True)
print('NDP low subset of AutoBot low subset of absolute-low. Count AutoBot low minus NDP low',b[2]-a[2])
print('NDP remainder share necessarily below .05 >=',float(Q(b[2]-a[2],5858-a[2])))
check('at tied cut goes right',bisect_right([1,2,3,4,5,6,7,8,9],3),3)
# Four synthetic windows, a designed paired matrix, no undefined cells.
d=(1,1,-1,3)
rows=((0,1,2,2),(0,1,2,3),(0,1,3,3),(0,0,0,2),(1,3,3,3))
def estim(ids):
    d0,d1=[mean(Q(d[i]) for i in ids if (i<2)==z) for z in (True,False)]
    p=Q(sum(i<2 for i in ids),len(ids))
    check('draw-weighted full mean',p*d0+(1-p)*d1,mean(Q(d[i]) for i in ids))
    return d0,d1,d0-d1
joint=list(zip(*(estim(row) for row in rows)))
def quant(a,p):
    i,r=divmod((len(a)-1)*p,1)
    return sorted(a)[int(i)]*(1-r)+sorted(a)[int(i)+1]*r
bands=[(quant(a,Q(1,40)),quant(a,Q(39,40))) for a in joint]
check('toy, 5 paired rows only: D0,D1,H nominal bands',bands,[(1,1),(-1,3),(-2,2)])
check('toy, gaps identical',estim(tuple(range(4))),(1,1,0))
# Fold-level baseline is a total gain, not an increment.
baseline=(5,7,2,3)
cg=(-2,0,0,0)
s=tuple(c+x for c,x in zip(cg,d))
orig=mean(Q(k) for k in d)
r=mean(Q(x if i<2 else x-cg[i]) for i,x in enumerate(s))
wrong=mean(Q(x+baseline[i] if i<2 else x-cg[i]) for i,x in enumerate(s))
check('return to calibration vs setting TOTAL to zero',(orig,r,wrong),(1,Q(1,2),Q(7,2)))
check('strata do not mean mass share: n0=1 n1=9', (2>1 and 1*2<9*1), True)
print('No MTR observation, uncertainty estimate, new draw, or fitted parameter. Toy and rounded published summaries only.')