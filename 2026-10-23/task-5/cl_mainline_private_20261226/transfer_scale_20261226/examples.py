"""Constructed menus only. Coordinates are hypothetical and one dimensional at all 30 frames.
No file with row-level observations is used or generated. Stdlib Python 3 only."""
import math,sys,itertools,hashlib,re
from pathlib import Path
root=Path(__file__).resolve().parents[2]
refs={"dp1":["cl1329_keyan11/deep_1225/deliv/DELIV_DEEPEN_B1_20261225_r2.md","8697b91d81cda55430df8358894a3c4fd7c68e27e8fc25acf2460b8d3f284463"],"b2a":["cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"],"u2cross":["cl1329_keyan11/b2_1226/deliv/B2_BATCH1_NULL_SEC2_ANSWERS_20261226.md","b37f7d35c815eee92b291cdba9d053735224c3f2de0f3fe47ba6fa5ab6282dd1"],"B":["cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"]}
print(sys.version)
def ck(label,v,e):
    print('check',label,'observed',v,'expected',e)
    if v!=e:raise AssertionError(label)
data={}
for k,(p,h) in refs.items():
    b=(root/p).read_bytes()
    ck(k,hashlib.sha256(b).hexdigest(),h)
    data[k]=b.decode('utf-8-sig').replace('−','-').splitlines()
def cell(k,n):return [x.strip() for x in data[k][n-1].strip().strip('|').split('|')]
def val(s):return float(re.findall(r'[+-]?\d+(?:\.\d+)?',s)[0])
def mean(x):
    a=list(x)
    return math.fsum(a)/len(a)
idx=range(3)
def read(m,t,v,n,c):
    h=cell('dp1',t)
    ck(m+' B1',h[0],m)
    N=int(re.findall(r'\d+',h[1])[1])
    H,C=float(h[3]),float(h[2])
    M=[[0.]*3 for _ in idx]
    for i in range(n,n+6):
        l=cell('dp1',i)
        p,q=[int(a)-6 for a in re.findall(r'\d+',l[1])]
        M[q][q],M[p][q]=val(l[2]),val(l[3])
    old=mean(M[i][i] for i in idx)
    # within rounding cell of each diagonal, match rounded H
    for i in idx:M[i][i]+=H-old
    ck(m+' diagonal roundoff < 0.0005',abs(H-old)<.0005,True)
    cd=cell('b2a',v)
    V,U,f=map(val,[cd[2],cd[6],cd[7]])
    K=int(val(cell('u2cross',c)[4]))
    return M,N,H,C,V,U,f,K
def mk(M,H,C,V,U,K,k,trap):
    h=[M[i][i] for i in idx]
    rows=[x[:] for x in M]+[[x*C/H for x in h]]
    # Six extra keys. Each column has two 0.91h, one -0.50h and three zeros.
    for i in idx:
        if trap:
            rows.append([x*(-.50 if j==i else .91) for j,x in enumerate(h)])
            rows.append([0.,0.,0.])
        else:
            rows.append([x*(.91 if j==i else (-.50 if j==(i+1)%3 else 0.)) for j,x in enumerate(h)])
            rows.append([x*(.91 if j==i else 0.) for j,x in enumerate(h)])
    pos=(K*V-mean(sum(max(0.,r[j]) for r in rows) for j in idx))/k
    neg=(K*(V-U)-.50*H)/(K-10-k)
    assert pos>0 and neg>0 and pos<min(rows[3])
    rows += [[pos]*3 for _ in range(k)]+[[-neg]*3 for _ in range(K-10-k)]
    assert len(rows)==K
    return rows
def score(x):
    row=x+[[0.,0.,0.]]
    w=[max(row,key=lambda z:z[j]) for j in idx]
    pair=[max(row,key=lambda z:sum(z[l] for l in idx if l!=j)) for j in idx]
    return (w,max(map(mean,row)),mean([t for r in x for t in r]),mean([max(0.,t) for r in x for t in r]),
            [pair[j][j] for j in idx],sum(t>0 for r in x for t in r))
for arg in [('AutoBot',127,145,138,95),('Wayformer',128,147,144,96),('NDPNet',126,143,132,94)]:
    m=arg[0]
    M,N,H,C,V,U,f,K=read(*arg)
    print('SYNTHETIC',m,'windows incl empty=5858; nonempty, fixed K, H,C,V,U, positive fraction',N,K,H,C,V,U,f)
    # Scale all nonempty windows equivalently. Round number of positive entries across N to nearest set of three.
    k0,n1=divmod(round(f*5858*K)-N*6,N)
    print('synthetic number of positive padding entries k, and number of windows with one extra',k0,n1)
    count=0
    for n,k in [(N-n1,k0),(n1,k0+1)]:
        x,y=(mk(M,H,C,V,U,K,k,b) for b in (False,True))
        ck('identical per-column multisets',all(sorted(a[j] for a in x)==sorted(a[j] for a in y) for j in idx),True)
        # choose arbitrary scalar native P (same positive direction, true future = 0 in this artificial coordinate),
        # V(a)=P-gain*5858/N. All are nonnegative, realizable by constant paths under ADE in the toy world.
        P=2*max(max(i) for i in M)*5858/N
        for tag,z,tgt in [('separate',x,C),('coincident',y,-.5*H)]:
            sim=[[ (abs(P)-abs(P-a*5858/N))*N/5858 for a in r] for r in z]
            win,C0,U0,V0,loo,npos=score(sim)
            errs=[abs(M[i][j]-win[i][j]) for i in idx for j in idx]+[abs(C-C0),abs(U-U0),abs(V-V0),abs(mean(loo)-tgt)]
            print('ADE',tag,'k',k,'worst error observed',max(errs),'expected <1e-9','M (9), C U V, mean LOO','LOO targets',loo,'mean',mean(loo))
            assert max(errs)<1.e-9
            if tag=='separate':count+=n*npos
    ck('uniform positive fraction, 4dp',round(count/(5858*3*K),4),f)
    print('RESULT',m,'same F,H,C,U,V, two-seed transfer means',C,-.5*H,'conservative gain over V, world A',C-V)
print('\nSMALL DETERMINISTIC EXAMPLES')
def score1(z):return score(z)[1]
x=[[1 if i==j else -1 for i in idx] for j in idx]
ck('common ratio, each H=1',score1(x),0.)
# Same law on all three seeds, independent payout (+1 or -3), single replacement.
M1=list(itertools.product([1,-3],repeat=3))
ck('independent one-pick transfer including original no-op',mean(r[2] if r[0]>0 else 0. for r in M1),-.5)
ck('independent two-pick transfer',mean(r[2] if r[0]+r[1]>0 else 0. for r in M1),-.25)
# Zero coordinate, two states true positive errors 2 and 3, desired shift equals error,
# menu two equal-direction shifts y and 0.1, donor interchanges 2,3. All choose larger, no abstention.
for true,borrow in [(2,3),(3,2)]:
    def use(z):
        score=lambda a:abs(true)-abs(true-a)
        pick=max([.1,z],key=score)
        ck('strict positive gate',score(pick)>0,True)
        return score(pick)
    ck('benefit from length alone',use(true)-use(borrow),1)
# Same length and no switch. With wrong pseudo direction S is worse than uniform.
ck('misdirected selector advantage over uniform', (1-abs(1+1))-mean([1-abs(1+1),1-abs(1-1)]),-1.)
def quant(a,f):
    b=sorted(a);p=(len(b)-1)*f;l=math.floor(p)
    return b[l]+(b[min(l+1,len(b)-1)]-b[l])*(p-l)
a=[-1]*400+[2]*19600;b=[1]*400+[3]*400+[1]*19200
delta=[x-y for x,y in zip(a,b)]
ck('disjoint marginal intervals, difference changes sign: [a_lo,b_hi,d_lo,d_hi]',[quant(a,.025),quant(b,.975),quant(delta,.025),quant(delta,.975)],[2,1,-1,1])
ck('discordant mass',mean(v<=0 for v in delta),.04)
print('RESULT: PASS')