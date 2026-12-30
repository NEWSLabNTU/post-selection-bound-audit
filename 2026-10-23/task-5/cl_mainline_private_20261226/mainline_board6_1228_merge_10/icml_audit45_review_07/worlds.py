"""Finite, fully specified worlds. Run as python -B -u <folder>/worlds.py. No research input files or random draws.
All distances use one two-dimensional frame repeated identically in 30 frames. The rules choose a whole action.
Units are synthetic mm. Group means are exact sums over centers, mixture components and menu outcomes."""
import sys
from math import dist,fsum,isclose
from statistics import mean
print("Python",sys.version,"stdlib only, finite enumeration")
def eq(actual,expect):
    assert isclose(actual,expect,rel_tol=1e-10,abs_tol=1e-10),(actual,expect)
def cost(t,a): return fsum(dist(x,a) for x in t)/len(t)
def best(t,menu):return min(range(len(menu)),key=lambda b:cost(t,menu[b]))
def shift(v,dx):return [(x+dx,y) for x,y in v]
def show(x):return '%+.9f'%x
def geom(J,n):
    m=(2.,2.)
    X=[(1.,2.)]*n+[m]*(J-2*n)+[(3.,2.)]*n
    Y=[(2.,1.)]*n+[m]*(J-2*n)+[(2.,3.)]*n
    M1=[(3.,2.),(2.,2.8)]
    M2=[(2.,6.),(2.,2.8)]
    print("\nJ",J,"atom counts",n,J-2*n,n,"local A,B and pooled mean distances")
    for name,t in [('X',X),('Y',Y),('pool',X+Y)]:
        print(name,*(show(cost(t,d)) for d in M1),"best",best(t,M1),"abstain",show(cost(t,(0.,0.))))
    print("name, T, H, K, Z, speed, H_under_mixed_held, H_minus_mix, H_best_fixed(Both groups share menu), win_vs_independent_local, gain_vs_center_action, pool_forecast_regret, Q_forecast_edge")
    rows={}
    for tag,real,menus,ref in [
        ('match',[X,Y],[M1,M1],X+Y),
        ('common_X',[X,X],[M1,M1],X+Y),
        ('reverse',[Y,X],[M1,M1],X+Y),
        ('common_X_truth_pool',[X,X],[M1,M1],X+X),
        ('common_X_menu2',[X,X],[M1,M2],X+Y),
        ('common_X_onegate',[X,X],[M1,M1],X+Y),
        ('different_laws_common_ranking',[X,[(1.05,2.)]*n+[m]*(J-2*n)+[(2.95,2.)]*n],[M1,M1],X+Y)]:
        ag=[]
        held=real[0]+real[1]
        byfit=[X,Y]
        gates=[1,0] if tag=='common_X_onegate' else [1,1]
        for i,(q,t,menu,mask) in enumerate(zip(byfit,real,menus,gates)):
            Q,C,M,P,S=[menu[best(l,menu)] for l in (q,ref,[m],ref,byfit[1-i])]
            assert cost(q,Q)<cost(q,(0.,0.))
            G=lambda d:mask*(cost(t,(0.,0.))-cost(t,d))
            T,H,K=G(C)-G(M),G(Q)-G(C),G(C)-G(P)
            Z,sp=G(Q)-G(M),G(Q)-G(P)
            eq(Z,T+H);eq(sp,H+K)
            mix=mask*(cost(held,C)-cost(held,Q))
            comp=mask*(cost(ref,Q)-cost(ref,C))
            loc=mask*(cost(q,C)-cost(q,Q))
            assert min(comp,loc)>=-1.e-10
            # H is improvement under true law. In the fitted local and pooled laws it is +loc and -comp.
            if tag=='match':eq(H,loc)
            if tag=='common_X_truth_pool':eq(H,-comp)
            eq(H+comp,mask*((cost(t,C)-cost(t,Q))-(cost(ref,C)-cost(ref,Q))))
            ag.append((T,H,K,Z,sp,mix,H-mix,(G(Q)-G(S))*.5,G(Q)-G(m),comp,loc))
        row=list(map(mean,zip(*ag)))
        oracle=mean([gates[i]*cost(real[i],menus[i][best(byfit[i],menus[i])]) for i in (0,1)])
        fixed=min(mean(gates[i]*cost(real[i],M1[k]) for i in (0,1)) for k in (0,1))-oracle if menus[1]==M1 else float('nan')
        row.insert(7,fixed);rows[tag]=row
        print(tag,*(show(z) for z in row))
    eq(rows['match'][1],rows['common_X'][1])
    eq(rows['match'][1],-rows['common_X_truth_pool'][1])
    for tag in ['common_X','common_X_menu2','common_X_onegate']:
        eq(rows[tag][6],0.)
    assert rows['common_X_menu2'][8]>0 and rows['common_X_onegate'][8]>0
    assert rows['match'][6]>0>rows['reverse'][6] and rows['match'][9]<0
    print("Expected matching and common H identical, reverse <0, common with oracle pool <0, matched W below direct. checked.")
    # Same raw Q, C and P, but per-fold weights or masks could differ. Exact 2 by 2 permutation arithmetic.
    return rows
for J,n in [(5,2),(201,80),(101,40)]:geom(J,n)
def line(vals):return [(float(v),0.) for v in vals]
def r1(tag,p,eps,bi,b0,menu,truth):
    m=p+bi; m0=p+b0
    q=shift(eps[:201],p); c=shift(eps,m-b0); pt=line([m]); pool=shift(eps,p)
    out=[menu[best(t,menu)] for t in (q,c,pt,pool)]
    a,b,h,y=[d[0] for d in out]
    V=lambda x:abs(truth)-abs(truth-x)
    T,H,K=V(b)-V(h),V(a)-V(b),V(b)-V(y)
    eq(T+H,V(a)-V(h));eq(H+K,V(a)-V(y))
    assert cost(q,(a,0.))<cost(q,(0.,0.))
    print(tag,"b0",b0,"m,m0",m,m0,"Q,C,M,P",a,b,h,y,"T,H,K,Z,speed",*(show(x) for x in (T,H,K,T+H,H+K)),"direct center delta",show(V(m)-V(m0)),"H cap, speed cap",show(abs(a-b)),show(abs(a-y)))
    return T,H,K,V(m)-V(m0)
r=r1('center',4,line([3]*201+[0]*402),3,0,line([2,8]),5.1)
for i,x in enumerate((0,0,.2,-.8)):eq(r[i],x)
for b in [-1,0,1]:
    z=r1('even_pool',3,line([1]*201+[-1]*201),1,b,line([3.6,4.6]),3.6)
    eq(z[0],-1 if b==-1 else 0)
# One more check: the center effect can reverse as the fixed shape changes.
# Probability at 0 is >1/2 in both centered laws below, making 0 their unique spatial median.
print('A center shift can interact with changing the shape. Q,C,P and D (local shape at pooled center)')
def crosscase():
    # raw pool contains exact local samples and a disjoint remainder
    p=6.
    local=line([1]*105+[-3]*96)
    total=local+line([0]*402)
    m=7.;m0=6.
    menu=line([4,8.5])
    q=shift(local,p);c=shift(total,m);pool=shift(total,p);d=shift(local,m0-1)
    opts=[best(t,menu) for t in (q,c,pool,d)]
    print('options',opts,'pair risks',[(cost(t,menu[0]),cost(t,menu[1])) for t in (q,c,pool,d)])
    print('same center effect under two paths?',(opts[0]-opts[3])==(opts[1]-opts[2]))
crosscase()
print('J=201, |pool|=2600, 2 additional full-pool rankings relative to 1 already-selected local pass',2*2600/201)
for b in [20,472,923]:
    print('illustrative menu',b,'relative candidate-pair count vs 20',b/20,'two passes, total planar norms at 3247 windows, 2600 donors, 30 frames, 1 seed',2*b*3247*2600*30)
print("PASS enumerated equalities and signs. No fitted model, data, or label used.")