"""Private post-hoc arithmetic on released aggregates, no per-window data.
From task-5 run python -IB -X utf8 cl_mainline_private_20261226/mainline_board6_1228_merge_10/external_readonly_private/choice_pair_0101/switching_check.py
Only the final section constructs matrices. No randomization or new intervals.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json, math, re, sys
from statistics import mean

def read(f):
    b=Path(f).read_bytes()
    print(f,sha256(b).hexdigest())
    return b.decode('utf-8-sig')
def close(a,b):
    assert math.isclose(a,b,abs_tol=1e-10,rel_tol=0), (a,b)
print(sys.version.split()[0], "cached aggregates only, positive is better, mm")
ab=json.loads(read('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/contrasts_theta.json.indexed'))["tables"]
wf=json.loads(read('WITHHELD_INPUTS/record_001'))
cal=json.loads(read('WITHHELD_INPUTS/record_003'))["cal2_check"]
b2=read('cl1329_keyan11/b2_1226/look_item4_03_done.txt').splitlines()
seeds=['20261006','20261007','20261008']
print("nuPlan three-second top-1. Same S gate. All windows, original day hierarchy. N6 & CG keep their own gates.")
print("cell seed vs S-Cmed A-Cmed D-Cmed S-A S-D A-D D-A/(S-A)[%] (2*(S-D)-(S-A))[mm] [forcedH, (S-A)/(forcedH-A)% if available]")
for cell,comp in (('AutoBot','N6'),('Wayformer','N6'),('Wayformer','CG(F0)')):
    rows=[]
    for s in seeds+['average']:
        def value(k):
            if cell=='AutoBot':
                obj=ab[k][s]
                assert obj['status']=='defined' and obj['integrity_error'] is None and obj['day']['n_days']==243
                return obj['point']
            if k=='S-A-S':
                return cal[s][-1]
            return wf['full']['values'][s][k]
        P=value('S-C-med')
        T=value('S-A-S')
        gap=value('S-'+comp)
        A=P-T
        D=P-gap
        if comp=='N6':
            close(D,value('N6-C-med'))
        if s=='average':
            for i,v in enumerate((P,A,D,T,gap)):
                close(v,mean(row[i] for row in rows))
            for k,v in (('S-A-S',T),('S-'+comp,gap)):
                if cell=='AutoBot':
                    obj=ab[k]['average']
                    ends=lambda kind:[obj[kind][q] for q in ('low','high')]
                else:
                    obj=wf['bands'][k]
                    ends=lambda kind:obj[kind]
                close(obj['point'],v)
                print("registered or descriptive",k,"day",ends('day'),"cluster",ends('cluster'))
        rows.append((P,A,D,T,gap))
        extra=[]
        if cell=='Wayformer':
            hall,w,miss,fee,regret,vs_uniform=cal[s]
            close(w,P)
            H=hall-miss-fee
            close(H,P+regret)
            assert H>A and wf['full']['days']==243 and wf['full']['windows']==4817
            extra=[H,T/(H-A)*100]
        assert T>0
        print(cell,s,comp,*["%.9f"%v for v in (P,A,D,T,gap,A-D,100*(D-A)/T,2*gap-T,*extra)])
    if comp=='N6':
        print("point counts S>N6>A, seeds",sum(r[0]>r[2]>r[1] for r in rows[:3]),"of 3")
print("WOMD native own replaceable, seeds first then scenes. P minus B bounds, not confidence intervals.")
for m,n in [('AutoBot',4972),('NDPNet',3247)]:
    def get(prefix,token):
        line,=[r for r in b2 if r.startswith(prefix)]
        return float(line.split(token+'=')[1].split()[0])
    assert any(l.startswith('I4_CELL %s gates=111 own=%s '%(m,n)) for l in b2)
    P,R,A=[get('I4_IO %s own %s='%(m,key),key) for key in ('io_c','io_o','io_a')]
    H=get('I4_Q %s own n=%d H='%(m,n),'H')
    print(m,n,'P R A H(all own, abstention permitted)',P,R,A,H)
    print('R-A P-R P-A',R-A,P-R,P-A,'bounds P-H to P-R',P-H,P-R)
    print('maximum fraction of P-A above B, %',100*(P-R)/(P-A))
print("Exact illustrative matrices only, not empirical data. S picks [0,0].")
def metrics(g):
    R=list(map(mean,g))
    C=list(map(mean,zip(*g)))
    a=mean(R)
    p=g[0][0]
    r,c=max(R),max(C)
    b=max(r,c)
    h=max(map(max,g))
    t=max(R[0],C[0])
    j=p-R[0]-C[0]+a
    assert a<=b<=min(h,r+c-a)
    assert p-b==min(p-R[0],p-C[0])-(b-t)
    return (p,a,R[0],C[0],r,c,h,j,b,p-b)
def matrix(n,x,y):
    # Two disjoint zero-margin blocks. The second sets the full oracle to 4.
    g=[[F(0) for k in range(5)] for i in range(n)]
    for i,j,v in [(0,0,1),(3,3,4)]:
        g[i][j]=g[i+1][j+1]=F(v)
        g[i+1][j]=g[i][j+1]=F(-v)
    for i in range(n):
        for j in range(5):
            g[i][j]+=x*((i==1)-(i==2))+y*((j==1)-(j==2))
    return g
print('P A R C r c H J B P-B')
for n in (5,14,31):
    k=F(6,5)
    worlds=[[(k,k),(0,0)],[(k,0),(0,k)],[(k,k),(k,k)]]
    results=[]
    for pairs in worlds:
        obs=[metrics(matrix(n,*pair)) for pair in pairs]
        cols=list(zip(*obs))
        results.append([sorted(col) for col in cols])
        print(n,'by window',[(str(x),str(y)) for x,y in pairs],'means',' '.join(str(mean(col)) for col in cols))
    assert results[0][:8]==results[1][:8]
for g in ([[2,1],[1,0]], [[1,-1],[-1,1]], [[3],[4]]):
    print(g,' '.join(map(str,metrics([list(map(F,r)) for r in g]))))
