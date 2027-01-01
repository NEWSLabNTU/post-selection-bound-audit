"""In-memory observation of the original draw solve, retaining point and lower separately.
No extra resampling. The original paired_h algorithm below has only a passive observer added.
"""
from paired_h import (Counter,replace,Q,lru_cache,np,blocks,reduce,plane,check,N,METRICS,
                      schedule_ok,lengths,q025)
from types import SimpleNamespace as NS
from ledger_fields_j import series,small,separate_lower
from training_j import require

def mean_hi(b,x):
    return b.mean(tuple(z[1] for z in plane.norms(x)))

def width(b,r,h,delta):
    # Compare squared lengths to the exact threshold, not to rounded roots.
    short=[];long=[]
    for i in range(0,len(r),2):
        t=r[i]**2+r[i+1]**2
        d=h[i]**2+h[i+1]**2
        near=t<Q(1,10000)
        short.append(plane.root(d)[1] if near else Q(0))
        long.append(Q(0) if near else d/plane.root(t)[0])
    return 2*b.mean(tuple(short))+2*plane.root(2*delta*b.mean(tuple(long)))[1]+delta

def geometry(b,v,e):
    """Retain the witness which produced the actual lower, and the actual feasible weights."""
    proof=e.proof
    if proof is None or (not proof.lower and not getattr(proof,'rounded_positive',False)):
        # Missing or clipped at zero. The certified direction is the origin.
        # A positive lower rounded down to zero still has its own witness.
        proof=NS(path='zero',z=(Q(0),)*len(b.y),lower=Q(0),eigen=Q(0),debit=Q(0))
    u=b.y
    y=tuple(plane.dot(e.weights,tuple(col[j] for col in b.columns)) for j in range(len(u)))
    r=tuple(a-t for a,t in zip(u,y))
    h=tuple(a-t for a,t in zip(v,y))
    change=e.point-mean_hi(b,tuple(a-t for a,t in zip(u,v)))
    delta=e.point-proof.lower
    aim=plane._witness_inner(b,v,proof.z)
    # Right margin uses the size of v, never the size of u.
    debit_v=Q(0)
    if proof.eigen:
        least=Q(min(t for t in b.count if t),sum(b.count))
        cap=2*mean_hi(b,v)/plane.root(least*proof.eigen)[0]
        debit_v=cap*sum(abs(t) if b.free[j] else max(t,Q(0))
                        for j,x in zip(b.keep,b.x) for t in (b.inner(x,proof.z),))
    vfit=plane.fit(replace(b,y=v))
    new=vfit.point.point_hi
    require(change<=aim+delta+proof.debit and aim<=new+debit_v,'aim-chain')
    return NS(change=change,aim=aim,difference=aim-change,delta=delta,
              allowance=(proof.debit,debit_v),width=width(b,r,h,delta),new=new,
              new_gap=vfit.gap,route=proof.path)

def folded(rows,on):
    """Within a seed and speed group. Fold-specific all-free columns on disjoint gates."""
    y=np.stack([r.u for r in rows])
    pg=np.stack([r.pg if (not on or r.cg) else np.zeros_like(r.pg) for r in rows])
    x=pg.copy();x[:,:,1]=0.
    z=pg.copy();z[:,:,0]=0.
    cols=[('x',True,x),('y',True,z)]
    if on:cols.append(('n',True,np.stack([r.n6 for r in rows])))
    return plane.block(y,cols,(1,)*len(rows))

def deployed_v(rows):
    return plane.frames(np.stack([r.direct+r.alpha*r.s for r in rows]),len(rows))

def same_limit(remaining,whole2,missing,different):
    require(remaining<=whole2+plane.LIMIT,'whole-W2')
    if not missing and not different:require(remaining<=plane.LIMIT,'equal-support')

class Observe:
    def __init__(self,cell,out,fixed):
        self.cell=cell
        self.held=out.held
        self.fixed=fixed
        self.originals={}
        self.points=[]

    def items(self,f):
        return tuple(self.held[f.key[0]][i] for i in f.positions)

    def original(self,f,x,y):
        require(f.key not in self.originals,'duplicate-point')
        rows=[v.row for v in self.items(f)]
        on=f.key[-1]=='on'
        v=deployed_v(rows)
        second=geometry(f.b2,v,x)
        third=geometry(f.b3,v,y)
        if on:first=second
        else:
            baseline=plane.block(np.stack([r.u for r in rows]),(),(1,)*len(rows))
            first=geometry(baseline,v,reduce.execute(baseline,False))
        fifth={};score=Q(0)
        for g in sorted({r.fold for r in rows}):
            part=[r for r in rows if r.fold==g]
            b=folded(part,on)
            e=reduce.execute(b,False)
            score+=len(part)*e.point
            fifth[g]=(len(part),geometry(b,deployed_v(part),e))
        require(score<=len(rows)*(x.point+plane.LIMIT),'B5')
        self.originals[f.key]=NS(first=first,second=second,third=third,fifth=fifth,mass=len(rows))

    def summary(self):
        """Point descriptions only. Both B2 cuts use the full live denominator."""
        n=len(self.cell.live)
        denom=3*n
        require(n and all(sum(t.mass for k,t in self.originals.items() if k[0]==s)==n
                          for s in range(3)),'point-support')
        def total(parts):
            parts=tuple(parts)
            def avg(fn):
                return sum((mass*fn(e) for mass,e in parts),Q(0))/denom
            change=avg(lambda e:e.change)
            aim=avg(lambda e:e.aim)
            return NS(change=change,aim=aim,difference=aim-change,new=avg(lambda e:e.new),
                      delta=avg(lambda e:e.delta),width=avg(lambda e:e.width),
                      allowance=(avg(lambda e:e.allowance[0]),avg(lambda e:e.allowance[1])),
                      new_gap=avg(lambda e:e.new_gap))
        def opponent(name,cut=None):
            return total((t.mass,getattr(t,name)) for k,t in self.originals.items()
                         if cut is None or k[-1]==cut)
        return NS(first=opponent('first'),second=opponent('second'),third=opponent('third'),
                  fifth=total(v for t in self.originals.values() for v in t.fifth.values()),
                  off=opponent('second','off'),on=opponent('second','on'))

    def block(self,f,local,x,y):
        mass=sum(local)
        if not mass:return (Q(0),Q(0))
        items=self.items(f)
        def loss(k):return sum(n*Q(float(item.loss[k])) for n,item in zip(local,items))/mass
        b1=x.point if f.key[-1]=='on' else sum(n*mean_hi_single(item.row.u)
                                                  for n,item in zip(local,items))/mass
        limit=plane.LIMIT
        require(b1<=loss('B')+limit and x.point<=b1+limit,'B1-B2')
        require(y.point<=min(x.point,loss('W'))+limit,'B3')
        return mass*x.point,mass*y.point

    def take(self,d,amounts):
        t=len(self.points)
        row=self.fixed.point if not t else self.fixed.draws[t-1]
        if not d.denominator:
            require(row is None,'undefined')
            self.points.append(None)
            return
        def diff(j,cut):
            return sum((a[j]-p.v for a,p in zip(amounts,d.parts) if p.key[-1]==cut),Q(0))/d.denominator
        points={}
        for cut in ('off','on'):
            two,three=diff(0,cut),diff(1,cut)
            def get(k):return Q(float(row[cut+'_'+k]))
            require(three<=min(two,get('total'),get('whole1'))+plane.LIMIT,'three-ceiling')
            same_limit(three,get('whole2'),get('missing'),get('different'))
            points[cut]=(two,three)
        off=points['off'][0]
        # Derive O_borrow from the same rational operands to prevent cancellation.
        O=Q(float(row['O']))
        own=Q(float(row['off_total']))
        a,b=small(O,O-own,own,off)
        require(a==b,'small')
        points['small']=a
        self.points.append(points)

def mean_hi_single(u):
    return sum((x[1] for x in plane.norms(plane.frames(u[None],1))),Q(0))/30

def assess(cell,out,ids):
    fixed=series(cell,out,ids)
    obs=Observe(cell,out,fixed)
    profile=paired(cell,out.rows,ids,obs)
    require(len(obs.points)==1+N,'observations')
    left=[None if v is None else v[2] for v in profile[3]]
    other=[None if v is None else v['off_total'] for v in fixed.draws]
    return NS(fixed=fixed,profile=profile,points=obs.points,originals=obs.originals,
              lower=separate_lower(left,other),unresolved=out.unresolved)

def paired(cell,rows,ids,observer):
    schedule_ok(ids,len(cell.keys))
    layout=blocks.prepare(rows)
    check(layout.scenes==tuple(cell.keys[i] for i in cell.live),'live-axis')
    book={(r.seed,r.scene):r for r in rows}
    # Upper fixed-weight endpoint needs a LOWER enclosure of V.
    fixed_v=[]; baseline=[]
    for f in layout.blocks:
        block=[book[f.key[0],layout.scenes[i]] for i in f.positions]
        executed=plane.frames(np.stack([r.direct+r.alpha*r.s for r in block]),len(block))
        residual=tuple(y-x for y,x in zip(f.b2.y,executed))
        fixed_v.append(lengths(replace(f.b2,y=residual,columns=()),(),0))
        baseline.append([lengths(replace(f.b2,columns=()),(),j) for j in (0,1)])

    @lru_cache(maxsize=128)
    def solve(i,local):
        f=layout.blocks[i]
        counts=tuple(k for k in local for _ in range(30))
        pair=tuple(reduce.execute(replace(b,count=counts),t) for b,t in ((f.b2,False),(f.b3,True)))
        return pair

    full=(1,)*len(cell.live)
    w0=[]
    for i,f in enumerate(layout.blocks):
        x,y=solve(i,tuple(1 for _ in f.positions))
        w0.append((x.weights,y.weights))
        observer.original(f,x,y)

    @lru_cache(maxsize=256)
    def consumed(i,local):
        f=layout.blocks[i]
        c=[0]*len(full)
        for k,n in zip(f.positions,local):c[k]=n
        x,y=solve(i,local)
        p=reduce.consume(f,tuple(c),x,y,w0[i])
        paths=tuple(e.proof.path if e.proof is not None else 'missing' for e in (x,y) if e is not None)
        return p,paths,observer.block(f,local,x,y)

    def take(c):
        parts=[]; routes=Counter(); b1=Q(0)
        amounts=[]
        for i,f in enumerate(layout.blocks):
            local=tuple(c[k] for k in f.positions)
            p,paths,amount=consumed(i,local)
            amounts.append(amount)
            routes.update(paths)
            parts.append(p)
            if f.key[-1]=='on':b1+=p.contribution(2)
            else:b1+=sum(v*k for v,k in zip(baseline[i][0],local))-p.v
        d=reduce.Draw(tuple(parts),3*sum(c))
        check(sum(p.mass for p in parts)==d.denominator,'support-count')
        observer.take(d,amounts)
        if d.denominator==0:return d,None,routes
        v=(b1/d.denominator,)+tuple(d.difference(step,cut) for step in (2,3) for cut in (None,'off','on'))
        check(v[1]==v[2]+v[3] and v[4]==v[5]+v[6],'cuts')
        return d,v,routes

    point,pv,_=take(full)
    draws=[]; left=[]; freqs=[]; paths=Counter()
    for sampled in ids:
        a=np.bincount(sampled,minlength=len(cell.keys))
        c=tuple(int(a[k]) for k in cell.live)
        d,values,r=take(c)
        freqs.append(c);draws.append(d);left.append(values);paths.update(r)
    layout.unchanged(rows)
    stats=reduce.summarize(draws)
    stats.update(routes=dict(paths),undefined=sum(v is None for v in left))
    if stats['undefined']:
        return point,pv,draws,left,stats,None

    @lru_cache(maxsize=512)
    def fixed_loss(i,step,w):
        f=layout.blocks[i]
        if step==1 and f.key[-1]=='off':return baseline[i][1]
        return lengths(f.b3 if step==3 else f.b2,w,1)

    def fixed(d,j):
        step=1 if j==0 else 2 if j<=3 else 3
        cut={2:'off',3:'on',5:'off',6:'on'}.get(j)
        v=[Q(0) for _ in full]
        for i,(f,p) in enumerate(zip(layout.blocks,d.parts)):
            if cut and p.key[-1]!=cut:continue
            w=p.point_weights[int(step==3)]
            for k,x,y in zip(f.positions,fixed_loss(i,step,w),fixed_v[i]):
                v[k]+=x-y
        return tuple(v)

    @lru_cache(maxsize=128)
    def band(v):
        return q025([sum((x*k for x,k in zip(v,c)),Q(0))/(3*sum(c)) for c in freqs])

    brackets={}
    for j,name in enumerate(METRICS):
        z=[a[j] for a in left]
        idx=sorted(range(N),key=lambda k:z[k])[:60]
        profiles=[fixed(point,j)]+[fixed(draws[k],j) for k in idx]
        lower=q025(z)
        upper=min(band(w) for w in profiles)
        check(lower<=upper,'bracket')
        brackets[name]=(lower,upper,sum(y>0 for y in z),tuple(idx),len(profiles))
    return point,pv,draws,left,stats,brackets
