"""Small, synthetic, fixed-row resampling. Use 29D certificates, never raw fitted values as floors."""
from dataclasses import dataclass, replace
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np
from blocks_29g import check, plane, validate


def donor_start(b,local=None):
    # 29D's second numerical start is a vector of ones in scaled coordinates.
    # Here use W ALONE with coefficient 1 in original coordinates (signed step 3).
    i=b.names.index('W')
    w=[Q(0)]*len(b.names)
    w[i]=Q(1)
    initial=plane.certify(b,w,local=local)
    if not b.x:
        return (initial,)
    X=np.asarray(b.x,dtype=float).T
    y=np.asarray(b.y,dtype=float)
    masses=np.asarray(b.count,dtype=float)
    a=np.zeros(len(b.keep))
    if any(b.columns[i]):
        j=next(j for j,k in enumerate(b.keep) if b.columns[k]==b.columns[i])
        a[j]=1./float(b.scales[j])
    bound=np.sum(np.repeat(masses,2)[:,None]*X**2)/float(plane.LIMIT)
    if not bound:
        return (initial,)
    constrained=np.array([not b.free[k] for k in b.keep])
    # Gradient of smoothed Euclidean loss. Fixed Lipschitz upper bound.
    for _ in range(64):
        delta=(y-X@a).reshape(-1,2)
        length=np.hypot(np.hypot(delta[:,0],delta[:,1]),float(plane.LIMIT))
        step=X.T@((masses/length)[:,None]*delta).reshape(-1)
        t=a+step/bound
        t[constrained]=np.maximum(0,t[constrained])
        if np.array_equal(t,a):
            break
        a=t
    candidate=[Q(0)]*len(b.names)
    for j,k in enumerate(b.keep):
        candidate[k]=Q(float(a[j]))*b.scales[j]
    return (initial,plane.certify(b,candidate,local=local))


@dataclass(frozen=True)
class Evidence:
    problem:plane.Block
    point:Q
    weights:tuple
    proof:object                 # None only for explicit missing-both receipt
    orthogonal:bool
    restarted:bool


def execute(b,third):
    if not any(b.count):
        return None
    local=plane.LocalFloor(b)
    result=plane.fit(b,local=local)
    attempts=result.attempts+(donor_start(b,local) if third else ())
    p=min(attempts,key=lambda a:a.point_hi)
    c=max(attempts,key=lambda a:a.lower)
    return Evidence(b,p.point_hi,p.w,c,any(t.path=='orthogonal' for t in attempts),
                    len(result.attempts)>1)


def accept(b,e):
    check(type(e) is Evidence and e.problem==b,'problem')
    # In-process evidence, recheck the submitted point and witness on these exact columns.
    w=e.weights
    check(len(w)==len(b.names) and all(f or x>=0 for f,x in zip(b.free,w)),'weights')
    r=tuple(y-plane.dot(w,tuple(c[i] for c in b.columns)) for i,y in enumerate(b.y))
    check(b.mean(tuple(a[1] for a in plane.norms(r)))==e.point,'point')
    if e.proof is None:
        return Q(0)
    c=e.proof
    # Frozen original columns and freshly expanded counts. No solve-side system.
    scales=tuple(plane.binary_scale(max(map(abs,b.columns[k]))) for k in b.keep)
    x=tuple(tuple(v*s for v in b.columns[k]) for k,s in zip(b.keep,scales))
    check((scales,x)==(b.scales,b.x),'original-scale')
    rebuilt=replace(b,scales=scales,x=x)
    check(isinstance(c,plane.Proof) and c==plane.certify(rebuilt,c.w) and
          c.path!='empty' and c.lower<=e.point,'certificate')
    return c.lower


@dataclass(frozen=True)
class Part:
    key:tuple
    mass:int
    own:Q
    inherited:Q
    third:Q
    v:Q
    missing:tuple
    gap_over:tuple
    route2:bool
    min_eigen:object
    max_weight:Q
    point_weights:tuple

    def contribution(self,step):
        return self.mass*(self.inherited if step==2 else self.third)-self.v


def consume(frozen,counts,two,three,point_weights):
    b2,b3,local=frozen.draw(counts)
    m=sum(local)
    if not m:
        check(two is None and three is None,'empty-packet')
        return Part(frozen.key,0,Q(0),Q(0),Q(0),Q(0),(),(),False,None,Q(0),point_weights)
    v=sum((t*x for t,x in zip(local,frozen.v_upper)),Q(0))
    a=accept(b2,two)
    b=accept(b3,three)
    check(max(a,b)<=two.point,'nesting')
    pair=((2,two,a),(3,three,b))
    missing=tuple(j for j,r,h in pair if r.proof is None)
    over=tuple(j for j,r,h in pair if r.point-h>plane.LIMIT)
    ev=[r.proof.eigen for j,r,h in pair if r.proof is not None and r.proof.path!='zero-columns']
    return Part(frozen.key,m,a,max(a,b),b,v,missing,over,
                two.orthogonal or three.orthogonal or bool(missing),min(ev,default=None),
                max(map(abs,two.weights+three.weights)),(two.weights,three.weights))


@dataclass(frozen=True)
class Draw:
    parts:tuple
    denominator:int

    def difference(self,step,cut=None):
        check(step in (2,3) and cut in (None,'off','on'),'selector')
        return sum((p.contribution(step) for p in self.parts if cut is None or
                    p.key[-1]==cut),Q(0))/self.denominator

    @property
    def counts(self):
        return dict(empty=sum(p.mass==0 for p in self.parts),
                    inherited=sum(p.mass>0 and p.third>p.own for p in self.parts),
                    missing_blocks=sum(bool(p.missing) for p in self.parts),
                    missing_steps=sum(len(p.missing) for p in self.parts),
                    missing_draw=int(any(p.missing for p in self.parts)),
                    over_draw=int(any(p.gap_over for p in self.parts)),
                    route2_draw=int(any(p.route2 for p in self.parts)))


def assemble(layout,counts,packets,point_weights):
    validate(layout,counts)
    check(len(layout.blocks)==len(packets)==len(point_weights),'block-count')
    parts=tuple(consume(f,counts,p[0],p[1],w) for f,p,w in zip(layout.blocks,packets,point_weights))
    total=3*sum(counts)
    check(sum(p.mass for p in parts)==total,'denominator')
    return Draw(parts,total)


def summarize(draws):
    # Point excluded. Repeated draws remain separate observations.
    stats={k:sum(d.counts[k] for d in draws) for k in
           ('empty','inherited','missing_blocks','missing_steps','missing_draw','over_draw','route2_draw')}
    parts=[p for d in draws for p in d.parts if p.mass]
    stats.update(draws=len(draws),min_eigen=min((p.min_eigen for p in parts if p.min_eigen is not None),default=None),
                 max_weight=max((p.max_weight for p in parts),default=Q(0)))
    return stats


def series(layout,draws):
    """Point and supplied draws. Cache only identical frozen block and multiplicity tuples."""
    @lru_cache(maxsize=64)
    def solve(i,local):
        f=layout.blocks[i]
        mass=tuple(t for t in local for _ in range(30))
        return execute(replace(f.b2,count=mass),False),execute(replace(f.b3,count=mass),True)
    def packets(c):
        validate(layout,c)
        return tuple(solve(i,tuple(c[j] for j in f.positions)) for i,f in enumerate(layout.blocks))
    full=(1,)*len(layout.scenes)
    p=packets(full)
    weights=tuple((x.weights,y.weights) for x,y in p)
    point=assemble(layout,full,p,weights)
    result=tuple(assemble(layout,c,packets(c),weights) for c in draws)
    return point,result,summarize(result)
