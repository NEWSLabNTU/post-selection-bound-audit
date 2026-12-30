"""Independent audit of the external review. All numbers synthetic. python -B -u pooling.py"""
import sys
from math import dist,fsum
from statistics import mean
print(sys.version)
def J(q,a):return fsum(dist(t,a) for t in q)/len(q)
def pick(q,d):return min(d,key=lambda a:J(q,a))
def fade(q,c):return [(t[0]+c[0],t[1]+c[1]) for t in q]
def center_only():
    shifts=[(-1,0),(0,0),(1,0)]
    p=(4.,4.)
    c=[p]*201
    pool=fade(shifts,p)*201
    for k in [0.,.05]:
        rows=[]
        for dx,dy in shifts:
            m=(p[0]+dx,p[1]+dy)
            menu=[(m[0]+1,m[1]),(m[0],m[1]+.8)]
            noise=[(0,-k)]*80+[(0,0)]*41+[(0,k)]*80
            loc=fade(noise,m)
            full=[(p[0]+r[0]+x,p[1]+r[1]+y) for r in shifts for x,y in noise]
            C=fade(full,(dx,dy))
            Q,Cc,M,P,W=[pick(q,menu) for q in (loc,C,[m],full,fade(noise,m))]
            assert J(loc,Q)<J(loc,(0,0))
            V=lambda a:-J(loc,a)
            row=(V(Cc)-V(M),V(Q)-V(Cc),V(Cc)-V(P),V(Q)-V(P),V(Q)-V(M),V(Q)-V(W),V(m)-V(p))
            rows.append(row)
            print('case',k,'shift',dx,'choices Q,Cc,M,P,local-shape-pool',*[menu.index(d) for d in (Q,Cc,M,P,W)],'pooled costs at local center',*[J(C,d) for d in menu])
        values=list(map(mean,zip(*rows)))
        print('within-group scale',k,'T,H,K,H+K,Z,H vs pool after removing group shifts,unrestricted direct center effect',*[round(t,8) for t in values])
        if k==0:assert all(abs(a-b)<1e-12 for a,b in zip(values,[-.2,.2,-1/15,2/15,0,0,1]))
center_only()
# Half rotation is an artificial benchmark. A misspecified common library can favor the fitted assignment even when all labels follow X.
m=(2,2);X=[(1,2)]*80+[m]*41+[(3,2)]*80;Y=[(2,1)]*80+[m]*41+[(2,3)]*80
m1=[(3,2),(2,2.8)];m2=[(2,6),(2,2.8)]
for tag,q,f,menus in [('common_tied', [X,Y],[X,X],[m1,m1]),('common_different_menu',[X,Y],[X,X],[m1,m2]),('different_menus_same_marginal',[X,Y],[Y,X],[m1,m2]),('other_menu_same_marginal',[X,Y],[X,Y],[m2,m1])]:
    hist=[]
    for k in [0,1]:
        M=menus[k];own=pick(q[k],M);exchange=pick(q[1-k],M);cp=pick(X+Y,M)
        val=lambda d:-J(f[k],d)
        h=val(own)-val(cp);match=(val(own)-val(exchange))/2;loc=(val(own)+val(exchange))/2-val(cp)
        mix=J(X+Y,cp)-J(X+Y,own) if tag.endswith('marginal') else J(X,cp)-J(X,own)
        assert abs(h-match-loc)<1.e-12
        hist.append([h,match,loc,h-mix])
    print('rotation',tag,'H,match,loc,H-minus-mix',*map(mean,zip(*hist)))
print('PASS. All gates open in these examples. Test scores computed without re-fitting.')
