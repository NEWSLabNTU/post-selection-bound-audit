"""Scale & compression checks. Synthetic examples use rational coordinates on one axis repeated for all 30 frames. No experimental windows."""
import sys
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from random import Random
print('Python',sys.version,'command',sys.argv)
def ck(tag,v,expected):
    print(tag,str(v),'expected',str(expected),flush=True)
    if v!=expected: raise AssertionError(tag)
def row(p,i):
    return [x.strip() for x in Path(p).read_text(encoding='utf-8-sig').splitlines()[i-1].split('|')[1:-1]]
board="cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md"
null="cl1329_keyan11/b2_1226/deliv/B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md"
table="cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md"
direct="cl1329_keyan11/deep_1225/deliv/DELIV_DEEPEN_B1_20261225_r2.md"
print('All figures below reconstructed at published display precision, not raw precision. H_native and S_calibrated have different origins.')
for k,iw,ih,ir,ip in [('NDPNet',43,21,27,133),('Wayformer',51,39,45,None),('AutoBot',47,30,36,135)]:
    j=row(board,54).index(k)
    n,N=[int(x.strip().replace(',','')) for x in row(board,56)[j].split('/')]
    ck('name W1',row(direct,iw)[:2],[k,'W1'])
    w=F(row(direct,iw)[3]); wfull=F(row(direct,iw)[2])
    ck('W1 direct/board eligible',w,F(row(board,62)[j].split()[0].split('；')[0]))
    ck('W1 zero extension within combined display tolerance',abs(w*n/N-wfull)<=F(1,2000)*(1+F(n,N)),True)
    ck('H native supports',(row(null,ih)[:2],row(null,ir)[:2]),([k,'全部'],[k,'8 代表']))
    a,r=F(row(null,ih)[4]),F(row(null,ir)[4])
    ck('native H direct/board',a,F(row(board,57)[j]))
    print('%s n=%d N=%d S_C=%.3f H_P=%.3f H_PR=%.3f native_loss=%.3f mixed_cut_pct=%.5f retained_native_pct=%.5f illustrative_Q_offset=%.6f' % (k,n,N,w,a,r,a-r,100*(a-r)/w,100*r/a,(a-r)*w/a))
    if ip:
        ck('raw action amount context',row(table,ip)[:2],[k,'本格可替换窗'])
        s=F(row(table,ip)[2].split()[0])
        print('%s native chosen=%.3f native origin scale pct=%.5f (not the calibrated cutoff)'%(k,s,100*(a-r)/s))
    else: print(k,'native chosen unavailable')
def reps(ds):
    R=[0]
    while len(R)<min(len(ds),8):
        def sep(i):return min(abs(ds[i]-ds[j]) for j in R)
        R.append(max((i for i in range(1,len(ds)) if i not in R),key=sep))
    return sorted(R)
def evaluate(ds,u,p,t):
    # d is both a position relative to C and a change to native output; examples set C=P.
    A=list(range(len(ds))); R=reps(ds)
    def gain(i):return abs(u)-abs(u-ds[i])
    def score(i):return abs(p)-abs(p-ds[i])
    def act(ids):
        k=max(ids[1:],key=score)
        return k if score(k)>t else 0
    i,j=act(A),act(R)
    n=min(R,key=lambda k:abs(ds[k]-ds[i]))
    ma=max(map(gain,A)); mr=max(map(gain,R))
    diam=max(abs(ds[i]-ds[k]) for k in R) if i not in R else 0
    return (ma,mr,gain(i),gain(j),i,j,n,abs(ds[i]-ds[n]),gain(i)-gain(n),diam)
def stats(rows):
    ha,hr,sa,sr=[F(sum(a),len(rows)) for a in list(zip(*rows))[:4]]
    lh,ls=ha-hr,sa-sr
    return (ha,hr,sa,sr,lh,ls,ls-lh,hr*sa/ha-sr if ha>0 else None)
print('COUNTEREXAMPLE 1: no local efficiency changes, positive aggregate Q.')
ds=[0,10,15,30,45,60,75,90,105]
ck('representatives',reps(ds),[0,2,3,4,5,6,7,8])
w1,w2=evaluate(ds,10,10,0),evaluate(ds,90,0,0)
ck('win1 H_A H_R S_A S_R',w1[:4],(10,5,10,5))
ck('win2 H_A H_R S_A S_R',w2[:4],(90,90,0,0))
ck('H_A H_R S_A S_R L_H L_S P Q',stats([w1,w2]),(50,F(95,2),5,F(5,2),F(5,2),F(5,2),0,F(9,4)))
print('COUNTEREXAMPLE 2: nearest proxy and full score agree. Fixed threshold within either world. Only hidden prior differs across worlds.')
h=F(1,1000); d=10-h; t=d-h/2; ds=[0,1,2,3,4,5,6,10,d]
ck('representatives',reps(ds),list(range(8)))
w1,w2=[evaluate(ds,10,p,t) for p in (d,d+h/3)]
for w in (w1,w2):
    ck('same H, S, chosen, nearest, distance, native gap, envelope',w[:3]+w[4:5]+w[6:],(10,10,d,8,7,h,-h,d))
ck('two actual compressed actions', (w1[5],w2[5]),(0,7))
ck('actual S losses', (stats([w1])[5],stats([w2])[5]),(d,-h))
ck('Q', (stats([w1])[7],stats([w2])[7]),(d,-h))
print('ORIGIN CHECK: translate baseline by +1, same menu, same observed target at 10.')
ck('native vs calibrated H loss',(w1[0]-w1[1],evaluate(ds,9,d,t)[0]-evaluate(ds,9,d,t)[1]),(0,h))
print('RANDOM CROSSCHECK: menu sizes 1-18, repeated values, ties, negative or positive thresholds. Random seed 271227.')
g=Random(271227); n=5000; tally=[0]*8
for _ in range(n):
    rows=[]
    for j in range(3):
        ds=[0]+[g.randint(-40,40) for _ in range(g.randint(1,18))]
        u,p,t=g.randint(-40,40),g.randint(-40,40),g.randint(-10,20)
        w=evaluate(ds,u,p,t);rows.append(w)
        a,r,s,b,i,l,nn,dist,proxy,cap=w
        tally[0]+=int(a>=r>=0 and a>=s and r>=b)
        tally[1]+=int(i not in reps(ds) or i==l)
        tally[2]+=int(i!=0 or l==0)
        tally[3]+=int(abs(proxy)<=dist and abs(s-b)<=cap)
    a,r,s,b,lh,ls,P,Q=stats(rows)
    if a>0:
        tally[4]+=1
        tally[5]+=int(P==(r-b)-(a-s) and Q-P==(1-s/a)*lh and P<=Q)
        tally[6]+=int(Q<=ls<=sum(w[-1] for w in rows)/F(3) if s>0 else Q>=P)
        tally[7]+=int(r==0 or Q==r*(s/a-b/r))
ck('paired identities and bounds',tally[:4]+tally[5:],[3*n]*4+[tally[4]]*3)
print('positive H batches',tally[4])
print('RESULT: PASS')