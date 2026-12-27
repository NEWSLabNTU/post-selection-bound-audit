from pathlib import Path
from hashlib import sha256
import json
PINS={"AB":["cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md","9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd"],"WF":["cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md","405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"],"MR":["cl1332_mtr_nuplan_118/exec/REPORT_MTR_NUPLAN_DEV_PREP_20261225.md","29b6448e70a2f15e63d5b03917f9922bb6342a7e0ead32ac74fb9d10ea43b1b3"],"WA":["cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md","73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff"],"T3":["cl1332_mtr_nuplan_118/exec/score_gates/make_t3_list.py","beaa6d295b3c656fc5a9fa9e16ace0be772e76c620ec242019b3872ee2e65ec1"],"WBStart":["cl1332_mtr_nuplan_118/exec/score_gates/make_writeback_start_r2.py","74a8902129d3ca29d79da1622c609a6d727b797439263eb2ed3544d2f25c7c59"],"WBA":["cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_WRITEBACK_r2.md","7f8f77534ae6f7b849adb80b4ef745dceb0087f8d828a3fd53ff62f9595f80f3"],"Speed":["cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"],"OBS":["cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_readwb_01.txt","a4addc0c3bd052247a8aecd96a954311cd625b227556ee05e20c0df764850732"],"A34":["cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md","291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"],"J":["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_MTR_ORDER_ANALYSIS_AND_PROGRESS_20261226.md","228f0e139482e2be7fdce8dd3022fc77dcd3845766aaaa880586a59539390c6a"],"P":["cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md","1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82"]}
def test(name,a,b):
    print(name,"observed",a,"expected",b)
    if a!=b: raise ValueError(name)
def close(name,a,b,tol=1e-9):
    print(name,"observed",a,"expected",b,"tolerance",tol)
    if abs(a-b)>tol: raise ValueError(name)
def line(k,i):
    with Path(PINS[k][0]).open(encoding='utf-8-sig') as f:
        for n,l in enumerate(f,1):
            if n==i: return l.strip()
    raise ValueError((k,i))
for k,(p,h) in PINS.items():
    test(k+' '+p,sha256(Path(p).read_bytes()).hexdigest(),h)
print("WOMD: B3-3 arithmetic, layer means rounded to .001 mm. No intervals calculated.")
def row(i):return [t.strip() for t in line('Speed',i).strip('|').split('|')]
res=[]
for name,ix,j in [('NDPNet',103,125),('AutoBot',104,140)]:
    a=row(ix)
    test('B3-2',a[0],name)
    n,e=[list(map(int,s.split(','))) for s in a[1:3]]
    rows=[row(z) for z in range(j,j+10)]
    test('speed strata',[r[0] for r in rows],['v'+str(i) for i in range(10)])
    test('layer n',[int(r[1]) for r in rows],n)
    test('N',sum(n),5858)
    lo,hi=range(3),range(3,10)
    def g(ix):
        N=sum(n[i] for i in ix)
        E=sum(e[i] for i in ix)
        def m(c):return sum(n[i]*float(rows[i][c].split()[0]) for i in ix)/N
        c,u,s,d=map(m,(5,6,8,9))
        close('arm rounding check',s-c,d,.0015001)
        print(name,'N E fraction S CG N6 D eligibleD',N,E,E/N,s,c,u,d,d*N/E)
        return N,E/N,s,c,u,d,d*N/E
    N,p0,s0,c0,u0,D0,d0=g(lo)
    T,p1,s1,c1,u1,D1,d1=g(hi)
    r=N/(N+T)
    D=r*D0+(1-r)*D1
    R=r*s0+(1-r)*D1
    close('R identity',R,D+r*c0,r*.0015001)
    d=d0-d1
    I=D0-D1
    within=(p0+p1)/2*d
    mix=(d0+d1)/2*(p0-p1)
    close('symmetric split',I,within+mix)
    err=.0005*(1/p0+1/p1)
    print(name,'low fraction, D0,D1,I,D,R, remainder',r,D0,D1,I,D,R,(1-r)*D1)
    print(name,'eligible interaction +/- display, within, mix',d,err,within,mix)
    test('eligible sign robust to display rounding',d>err,True)
    res.append(N)
print('difference low n',res[1]-res[0])
print('nuPlan 07: released aggregate row 21 only')
obs=json.loads('{'+line('OBS',21).split('{',1)[1])
test('scope 07',[obs[k] for k in ('windows','replacements','top1_changes','labels_read')],[100,143158,22,False])
eps=obs['max_probability']
print('eps, twice eps, action share',eps,2*eps,22/143158)
x=[.058,.01618]+[(1-.058-.01618)/62]*62
y=[x[0]-eps,x[1]+eps]+x[2:]
close('compact normalization',sum(x),1)
close('inplace normalization',sum(y),1)
test('counterexample switched and margin above 0.0418',[x.index(max(x)),y.index(max(y)),x[0]-x[1]>.0418],[0,1,True])
print("synthetic",x[:2],y[:2],x[0]/x[1])
close("sharp margin example",x[0]-x[1]+y[1]-y[0],2*eps)
for source,i,a in [('MR',67,'2,563,170'),('A34',33,'1,915'),('A34',35,'31L')]:
    test('count reference '+source+str(i),a in line(source,i),True)
print('timing mean vs bound per eligible (all actions / eligible)',143158/100,2563170/1915)
print('synthetic counterexample; do nothing 0, switched A and B, unchanged C')
for b,goal in [(95,40),(40,0),(5,-35)]:
    base=100
    E=[100,40,95,80]
    E0=[100,90,b,80]
    M=[base-z for z in E0]
    K=[e0-e for e0,e in zip(E0,E)]
    H=base-min(E)
    same=max(0,base-E[3])
    top=E.index(min(E))
    fix=M.index(max(M))
    diff=H-max(M)
    test('H Hsame M_H K_H M_G K_G',[H,same,M[top],K[top],M[3],K[3]],[60,20,10,50,20,0])
    test('H-Hfixed',diff,goal)
    test('identity and bounds',diff==K[top]-(max(M)-M[top]) and K[fix]<=diff<=min(K[top],H-same),True)
print('RESULT: PASS')
