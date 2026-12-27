"""Exact population LAD and a five-fold construction. No experimental data."""
from fractions import Fraction as Q
from itertools import combinations
import sys
print('Python',sys.version,'stdlib. All scalars are 1D displacements repeated every frame, arbitrary unit, no random draws.')
def check(tag,val,expected):
    print(tag,'observed',val,'expected',expected)
    assert val==expected
# Nonnegative a, b; affine corrections a+b*S. In all cases T=E[S|z]=1 at each speed. CG=1, N6=0.
# Minimum of a finite polyhedral convex objective on a pointed orthant occurs at a vertex of the arrangement.
def solve(points,joint):
    lines=[(Q(1),Q(0),Q(0)),(Q(0),Q(1),Q(0))]+[(Q(1),Q(x),Q(y)) for x,y in points]
    candidates=[]
    for (p,q,r),(s,t,u) in combinations(lines,2):
        det=p*t-q*s
        if det==0:continue
        a,b=(r*t-q*u)/det,(p*u-r*s)/det
        if a<0 or b<0 or (not joint and b!=0):continue
        err=sum(abs(y-a-b*x) for x,y in points)/len(points)
        candidates.append((err,a,b))
    return min(candidates)
def cases(name,L,H):
    print(name)
    for g,P in [('L',L),('H',H)]:
        check(g+' teacher mean',Q(sum(x for x,y in P),len(P)),1)
    gaps=[]
    for scale in ('shared','split'):
        out=[]
        for joint in [False,True]:
            groups=[L,H] if scale=='split' else [L+H]
            ans=[solve(g,joint) for g in groups]
            risk=sum(r[0]*len(g) for g,r in zip(groups,ans))/len(L+H)
            print(scale,'joint',joint,'risk',risk,'one optimum by group',[[str(v) for v in r] for r in ans])
            out.append(risk)
        gaps.append(out[0]-out[1])
    print('I shared, split',*gaps,'floats',*map(float,gaps))
    return gaps
cases('A: conditional distribution varies even where median does not',[(0,0)]*12+[(4,0)]*3+[(4,4)],[(1,1)]*16)
cases('B: usefulness reverses with speed',[(0,0),(2,2)],[(0,2),(2,0)])
cases('C: low response fully recoverable from query',[(0,0)]*3+[(4,4)],[(1,1)]*4)
# Five validation folds, one row per fold (or equal replication). All at same speed.
# G=1,T=S=1,u=1 in the first four, G=0,T=S=1 in the last. Alternative last target 0.
# Fit by exact nonnegative LAD. With the special row in training, fitted sums are unique since
# both target values are simultaneously attainable. Without it, only the sum is fixed.
for last in (1,0):
    print('D: T=S for all rows and folds. Last target',last)
    errors=[]
    rows=[(1,1)]*4+[(0,last)]
    for f,(g,u) in enumerate(rows):
        if f==4:
            wT=(Q(1,2),Q(1,2))
            wJ=(Q(1,3),)*3
        else:
            wT=(Q(1-last),Q(last))
            wJ=(Q(1-last),Q(last,2),Q(last,2))
        # tie rule inherits the T fit when the lifted fit is also optimal
        wNew=wT+(Q(0),)
        def pred(w,x):return w[0]*x+sum(w[1:])
        losses=[sum(abs(y-pred(w,x)) for i,(x,y) in enumerate(rows) if i!=f) for w in (wT,wJ,wNew)]
        check('fold '+str(f)+' fit loss',losses,[0,0,0])
        print('test fold',f,'G,T,X,u',g,1,1,u,'pred T+,J,inherited',*(pred(w,g) for w in (wT,wJ,wNew)))
        errors.append([abs(u-pred(w,g)) for w in (wT,wJ,wNew)])
    et,ej,en=[sum(e)/5 for e in zip(*errors)]
    print('R(T+), R(J), R(J inherited)',et,ej,en)
    print('I before and after',et-ej,et-en)
# Four aggregates and same-size uniform baseline without simulation.
for z,subset in [([],[]),([1,-3],[]),([1,-3],[0,1]),([3,-2,5,4],[0,2]),([3,-2,5,4],[1,3])]:
    n,k=len(z),len(subset)
    tot=sum(z);sel=sum(z[i] for i in subset)
    opts=[sum(tmp) for tmp in combinations(z,k)]
    cost=sel-(Q(k*tot,n) if n else 0)
    check('four fields '+str((n,k,tot,sel)),cost,sel-Q(sum(opts),len(opts)))
print('All cases synthetic. No cross-model or empirical inference.')