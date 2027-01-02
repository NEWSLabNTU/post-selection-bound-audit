"""Supplement 02: in-memory adapter. Accept the single teacher/student packet;
never look up a ledger or produce a replacement target or student.
"""
from fractions import Fraction as Q
from types import SimpleNamespace as NS
import numpy as np
import weights_i as original
import plane_29d as plane

require=plane.require
ARMS=(('B',(),None),('V',('S',),'B'),('W',('D',),'B'),('J',('q',),'B'),('joint',('q','S'),'J'))

def groups(speed,parts):
    require(parts in (2,3) and speed.ndim==1 and speed.dtype.kind in 'iu' and
            ((0<=speed)&(speed<10)).all(),'strata')
    return np.searchsorted((3,) if parts==2 else (3,7),speed,side='right')

def split(cg,n6,s,d,q):
    x=cg.copy();x[:,:,1]=0.
    y=cg.copy();y[:,:,0]=0.
    return dict(x=x,y=y,n=n6,S=s,D=d,q=q)

def certify(u,columns,speed,train,weights,parts):
    """All weights and columns in original coordinates. Never refit or round.
    Return a compact witness summary. A failed or unavailable bound cannot pass.
    """
    g=groups(speed,parts)
    require(train.shape==speed.shape==(len(u),) and train.dtype==np.bool_ and train.any(),'train')
    require(set(weights)=={a[0] for a in ARMS},'five')
    proofs={}
    for arm,extra,_ in ARMS:
        names=('x','y','n')+extra
        w=weights[arm]
        require(w.shape==(parts,len(names)) and w.dtype==np.float64 and
                np.isfinite(w).all() and (w>=0).all(),'coefficients')
        upper=lower=Q(0)
        info=[]
        for j in range(parts):
            mask=train & (g==j)
            n=int(mask.sum())
            if not n:
                info.append((0,'empty',None,None))
                continue
            b=plane.block(u[mask],tuple((k,False,columns[k][mask]) for k in names),(1,)*n)
            cert=plane.certify(b,tuple(Q(float(x)) for x in w[j]))
            upper+=n*cert.point_hi
            lower+=n*cert.lower
            info.append((n,cert.path,cert.point_hi,cert.lower))
        count=int(train.sum())
        gap=(upper-lower)/count
        proofs[arm]=NS(upper=upper/count,lower=lower/count,gap=gap,within=gap<=plane.LIMIT,
                       blocks=tuple(info))
    return proofs

def sensitivity(u,cols,g,train):
    """Only change the partition. Preserve joint inheritance across all train windows."""
    weights={};out={}
    for name,extra,parent in ARMS:
        X=np.stack([cols[k] for k in ('x','y','n')+extra],axis=-1)
        start=np.zeros((3,X.shape[-1]))
        if parent:start[:,:-1]=weights[parent]
        z=start.copy()
        for k in range(3):
            mask=train & (g==k)
            z[k]=original.solve(u[mask],X[mask],start[k])
        require(np.isfinite(z).all() and (z>=0).all(),'coefficients')
        trial=original.predict(X,z,g)
        if parent:
            gain=(original.error(u[train],out[parent][train])-original.error(u[train],trial[train])).mean()
            if gain<=original.INHERIT:
                z=start
                trial=out[parent].copy()
        weights[name]=z
        out[name]=trial
    return weights,out

def bind(u,cg,n6,s,donor,q,speed,train):
    require(train.dtype==np.bool_ and train.shape==speed.shape==(len(u),) and train.any(),'train')
    for x in (u,cg,n6,s,donor,q):
        require(x.shape==(len(u),30,2) and x.dtype==np.float64 and np.isfinite(x).all(),'mm')
    g=groups(speed,3)
    base,pred=original.fit(u,cg,n6,s,donor,q,speed,train)
    cols=split(cg,n6,s,donor,q)
    fine,alt=sensitivity(u,cols,g,train)
    audit={k:_decide(u,cols,speed,train,w,k) for k,w in ((2,base),(3,fine))}
    require(pred['F'].tobytes()==(pred['direct']+pred['alpha'][:,None,None]*q).tobytes(),'F')
    return NS(weights=base,pred=pred,fine=fine,alt=alt,student=q,audit=audit,
              unresolved=tuple((k,arm) for k in audit for arm,p in audit[k].items() if not p.within))

# F0-29 training only. Enclose the *existing* plane.certify expression.
# The intervals below are not substitute dual vectors or stored exact gaps.
from math import isqrt

_ROOT = 1 << 112
_GRID = 1 << 192


def _binary(a):
    """a = integers / d. Recover each input bit as in Q(float(v))."""
    pairs = [v.as_integer_ratio() for v in a.ravel().tolist()]
    d = max(q for _, q in pairs)
    return [n * (d // q) for n, q in pairs], d


def _tick(s):
    """Exact plane.root(s/d**2)[1] in units of 1/(d * 2**112)."""
    if not s:
        return 0
    half = s.bit_length() // 2
    shift = 224 - 2 * half
    r = isqrt(s << shift if shift >= 0 else s >> -shift)
    r += int((r*r << (2*half)) < (s << 224))
    return r << half


def _ip(a, b):
    return sum(x*y for x,y in zip(a,b))


def _linear(coeffs, intervals):
    lo = hi = Q(0)
    for c, (x,y) in zip(coeffs, intervals):
        lo += c * (x if c >= 0 else y)
        hi += c * (y if c >= 0 else x)
    return lo,hi


def _project_bounds(G, dots, cross, yz, mass):
    """Same ordered nonnegative active set as plane._project. All columns
    here are one-sided. Exact dependence implies a zero projected product.
    A sign not determined by the intervals requires the original calculation.
    """
    active = []
    def sub(indices):
        return tuple(tuple(G[i][j] for j in indices) for i in indices)
    while True:
        basis = []
        for i in active:
            if plane.inverse(sub(basis+[i])) is not None:
                basis.append(i)
        inv = plane.inverse(sub(basis)) if basis else ()
        rhs = [dots[j] for j in basis]
        add = []
        for i, row in enumerate(G):
            if i in active:
                continue
            v = tuple(row[j] for j in basis)
            h = plane.mv(inv, v)
            if G[i][i] == plane.dot(h, v):
                continue
            lo,hi = _linear(h, rhs)
            if dots[i][0] > hi:
                add.append(i)
            elif dots[i][1] > lo:
                return None
        if not add:
            break
        active.extend(add)
    # ||correction||^2 = mass * rhs' inv rhs, and the removed
    # inner product with y is rhs' inv cross. No rank tolerance.
    sq_lo = sq_hi = Q(0)
    for row, (a,b) in zip(inv, rhs):
        c,d = _linear(row, rhs)
        endpoints = (a*c, a*d, b*c, b*d)
        sq_lo += min(endpoints)
        sq_hi += max(endpoints)
    sq_lo = max(Q(0), sq_lo * mass)
    sq_hi *= mass
    if sq_hi < sq_lo:
        return None
    if sq_lo == sq_hi:
        rlo = rhi = plane.root(sq_hi)[1]
    else:
        rlo = plane.root(sq_lo)[0]
        # Original relative root grid: the upward error is <= 2^-111
        # times sqrt(x), also when x is on the other side of a bin edge.
        rhi = plane.root(sq_hi)[1] * (1 + Q(1, 1 << 111))
    coeffs = plane.mv(inv, tuple(cross[i] for i in basis))
    a,b = _linear(coeffs, rhs)
    return max(Q(0), yz[0]-b)/(1+rhi), max(Q(0), yz[1]-a)/(1+rlo)


class _Group:
    """Temporary integer data for one training stratum, reused by five arms."""
    def __init__(self, y, cols):
        self.y, self.dy = _binary(y)
        self.m = len(y)*30
        ticks = sum(_tick(x*x+v*v) for x,v in zip(self.y[::2], self.y[1::2]))
        self.norm = Q(ticks, self.m*self.dy*_ROOT)
        self.cols = {k:_binary(a) for k,a in cols.items()}
        self.scale = {}
        self.duplicate = {}
        seen = {}
        for k, (x, _) in self.cols.items():
            m = max(map(abs, x))
            if m:
                # plane.binary_scale(max_abs) / d = 1 / 2**floor(log2(m)).
                self.scale[k] = 1 << (m.bit_length()-1)
                self.duplicate[k] = seen.setdefault(cols[k].tobytes(), k)
        self.gram = {}

    def _gram(self, i, j):
        if (i,j) not in self.gram:
            v = _ip(self.cols[i][0], self.cols[j][0])
            g = Q(v, self.m*self.scale[i]*self.scale[j])
            self.gram[i,j] = self.gram[j,i] = g
        return self.gram[i,j]

    def bound(self, names, w):
        keep = []
        seen = set()
        for k in names:
            if k in self.scale and self.duplicate[k] not in seen:
                keep.append(k)
                seen.add(self.duplicate[k])
        G = tuple(tuple(self._gram(i,j) for j in keep) for i in keep)
        eig = plane.eigen_floor(G) if keep else Q(0)
        # Use every submitted column, including duplicates, in the residual.
        d = max([self.dy]+[a.denominator*self.cols[k][1] for k,a in zip(names,w) if a])
        r = [v * (d//self.dy) for v in self.y]
        for k,a in zip(names,w):
            if a:
                col,dc = self.cols[k]
                coef = a.numerator * (d//(a.denominator*dc))
                r = [v-coef*c for v,c in zip(r,col)]
        z = [0]*len(r)
        hi = 0
        exact = True
        for i in range(0,len(r),2):
            x,y = r[i],r[i+1]
            s = x*x+y*y
            if s:
                tick = _tick(s)
                # z_true = (x,y) * 2**112 / tick has norm <= 1.
                require(tick*tick >= (s << 224), 'unit')
                hi += tick
                z[i], rx = divmod(x << 304, tick)
                z[i+1], ry = divmod(y << 304, tick)
                exact = exact and rx == ry == 0
        upper = Q(hi, self.m*d*_ROOT)
        def product(col, scale):
            # z/Grid <= z_true < (z+1)/Grid component by component,
            # including negative values. Enclose signed inner products.
            raw = _ip(col,z)
            radius = 0 if exact else sum(map(abs,col))
            den = self.m*scale*_GRID
            return Q(raw-radius,den),Q(raw+radius,den)
        yz = product(self.y,self.dy)
        dots = [product(self.cols[k][0], self.scale[k]) for k in keep]
        if eig:
            cap = 2*self.norm/plane.root(eig/self.m)[0]
            lo = max(Q(0),yz[0]-cap*sum(max(Q(0),b) for a,b in dots))
            hi = max(Q(0),yz[1]-cap*sum(max(Q(0),a) for a,b in dots))
            path = 'inverse'
        elif keep:
            cross = [Q(_ip(self.y,self.cols[k][0]),self.m*self.dy*self.scale[k]) for k in keep]
            result = _project_bounds(G,dots,cross,yz,self.m)
            if result is None:
                return None
            lo,hi = result
            path = 'orthogonal'
        else:
            lo,hi = (max(Q(0),v) for v in yz)
            path = 'zero-columns'
        if not Q(0) <= lo <= hi <= upper:
            return None
        return path,upper,lo,hi

def _exact_group(record):
    y, columns, w = record
    b = plane.block(y,columns,(1,)*len(y))
    cert = plane.certify(b,w)
    return cert.path,cert.point_hi,cert.lower,cert.lower


def _tighten(record, bounds):
    """r16 109-114. Improve only the witness for the submitted training weights."""
    path,upper,low,high = bounds
    if path != 'inverse' or upper-low <= plane.LIMIT:
        return bounds
    y,columns,w = record
    b = plane.block(y,columns,(1,)*len(y))
    G = plane.gram(b,range(len(b.x)))
    eig = plane.eigen_floor(G)
    require(eig > 0 and not any(b.free),'training-inverse')
    r = tuple(t-plane.dot(w,tuple(c[i] for c in b.columns)) for i,t in enumerate(b.y))
    length = tuple(t[1] for t in plane.norms(r))
    require(b.mean(length)==upper,'training-submitted')
    # Use the existing residual projection only to propose a direction. Truncate
    # toward zero on the common grid before projection to bound denominator cost.
    raw = tuple(Q(int(x*_GRID/length[i//2]),_GRID) if length[i//2] else Q(0)
                for i,x in enumerate(r))
    z,_,_ = plane._project(b,raw,tuple(b.free[i] for i in b.keep),G)
    require(plane._unit(b,z),'training-direction')
    # The inverse passed: retain its full weight cap and charge every positive
    # product on the original scaled columns, even for the improved direction.
    cap = 2*b.mean(tuple(t[1] for t in plane.norms(b.y)))/plane.root(eig/sum(b.count))[0]
    debit = cap*sum(max(Q(0),plane._witness_inner(b,x,z)) for x in b.x)
    lower = max(Q(0),plane._witness_inner(b,b.y,z)-debit)
    require(lower<=upper,'training-order')
    return (path,upper,lower,lower) if lower>high else bounds


class _Decision(NS):
    """Threshold decided with outward intervals. The old scalar attributes
    are never populated with estimates. If requested, resolve only that arm
    from the immutable in-process inputs with the original plane routine.
    """
    __slots__ = ('_pending',)

    def _materialize(self):
        parts = []
        total = Q(0)
        count = 0
        for n,bounds,record in self._pending:
            if not n:
                parts.append((0,'empty',None,None))
                continue
            path,hi,lo,top = bounds
            if lo != top:
                p,h,v,_ = _exact_group(record)
                require(p==path and h==hi and lo<=v<=top,'training-enclosure')
                lo = v
            count += n
            total += n*lo
            parts.append((n,path,hi,lo))
        value = total/count
        gap = self.upper-value
        decision = gap <= plane.LIMIT
        require(self.within is None or self.within == decision, 'training-decision')
        self.lower,self.gap,self.within,self.blocks = value,gap,decision,tuple(parts)
        self._pending = ()

    def __getattr__(self,name):
        if name not in ('lower','gap','blocks'):
            raise AttributeError(name)
        self._materialize()
        return self.__dict__[name]


def _alternative_witness(record, old, better):
    """Try another dual direction only. The submitted weights, loss and cone stay fixed."""
    from scipy.optimize import minimize
    path, upper, low, high = old
    y, columns, w = record
    if path not in ('inverse', 'orthogonal') or upper == high:
        return old
    require(not any(c[1] for c in columns), 'training-cone')
    # A smoothed norm only proposes unit vectors. Its objective is never scored.
    m = y.shape[0]*30
    x = np.stack([c[2] for c in columns], axis=-1).reshape(m, 2, -1)
    scales = np.max(np.abs(x), axis=(0,1))
    scales[scales == 0.] = 1.
    x /= scales
    at = scales*np.asarray(w, dtype=np.float64)
    eps = float(plane.LIMIT)/4.
    def residual(v):
        r = y.reshape(m,2)-np.einsum('ijk,k->ij', x, v)
        length = np.hypot(r[:,0], r[:,1])
        return r, length, r/np.maximum(length,eps)[:,None]
    def objective(v):
        _, size, z = residual(v)
        value = size-eps/2
        small = size < eps
        value[small] = size[small]**2/(2*eps)
        return value.mean(), -np.einsum('ijk,ij->k',x,z)/m
    if not np.isfinite(at).all():
        return old
    result = minimize(objective, at, method='L-BFGS-B', jac=True,
                      bounds=[(0.,None)]*len(at),
                      options=dict(maxiter=500, maxls=50, gtol=1.e-13, ftol=1.e-15))
    if not np.isfinite(result.x).all():
        return old
    # Refine the witness at a fixed active set; tiny objective differences
    # can be below floating point resolution before dual feasibility is tight.
    beta = result.x.copy()
    for _ in range(32):
        _, size, z = residual(beta)
        grad = -np.einsum('ijk,ij->k',x,z)/m
        use = (beta>0.) | (grad<0.)
        if not np.any(use) or np.max(np.abs(grad[use])) < 2.e-15:
            break
        # The clipped region has Hessian I/eps, including an exact coincidence.
        q = np.einsum('ijk,ij->ik',x,z)
        q[size<=eps] = 0.
        inv = 1./np.maximum(size,eps)
        h = (np.einsum('ijk,ijl,i->kl',x,x,inv)
             - np.einsum('ik,il,i->kl',q,q,inv))/m
        step = np.zeros_like(beta)
        step[use] = np.linalg.lstsq(h[np.ix_(use,use)],-grad[use],rcond=None)[0]
        val = objective(beta)[0]
        for i in range(32):
            nxt = np.maximum(0.,beta+step*(.5**i))
            if np.isfinite(nxt).all() and objective(nxt)[0] <= val+8*np.spacing(max(val,1.)):
                break
        else:
            break
        if np.array_equal(nxt,beta):
            break
        beta = nxt
    z = residual(beta)[2]
    if not np.isfinite(z).all():
        return old
    # Convert toward zero, then verify on the submitted binary columns, exactly.
    d = 1 << 48
    # Rounded division can exceed the unit disk by one ulp. Repair only
    # the affected frames, in integer arithmetic, before exact projection.
    numer = [int(a*d) for a in z.ravel()]
    for i in range(0,len(numer),2):
        p,q = numer[i:i+2]
        if p*p+q*q > d*d:
            j = i if abs(p)>=abs(q) else i+1
            other = numer[2*i+1-j]
            numer[j] = (1 if numer[j]>=0 else -1)*isqrt(d*d-other*other)
    raw = tuple(Q(p,d) for p in numer)
    require(all(u*u+v*v<=1 for u,v in zip(raw[::2],raw[1::2])),'training-unit-repair')
    b = plane.block(y,columns,(1,)*len(y))
    # A separate, feasible point can establish a failure to optimize.
    # Never substitute this point into the fitted policy.
    alt = beta/scales
    if np.isfinite(alt).all() and np.all(alt>=0):
        def endpoint(beta,side):
            r = tuple(t-plane.dot(beta,tuple(c[i] for c in b.columns))
                      for i,t in enumerate(b.y))
            return b.mean(tuple(t[side] for t in plane.norms(r)))
        saved = endpoint(w,0)-endpoint(tuple(Q(float(t)) for t in alt),1)
        better.append(len(y)*max(Q(0),saved))
    G = plane.gram(b,range(len(b.x)))
    direction,_,_ = plane._project(b,raw,(False,)*len(b.x),G)
    require(plane._unit(b,direction),'training-alternate-unit')
    # Orthogonality on every active column, nonpositive on every other one.
    # The positive part in the original inverse debit is therefore exactly zero.
    require(all(plane._witness_inner(b,c,direction)<=0 for c in b.columns),
            'training-alternate-cone')
    lower = max(Q(0),plane._witness_inner(b,b.y,direction))
    require(lower<=upper,'training-alternate-order')
    return (path,upper,lower,lower) if lower>high else old


def _decide(u,columns,speed,train,weights,parts):
    """Same partition, unsigned cone, weight order and weighted threshold as certify."""
    g = groups(speed,parts)
    require(train.shape==speed.shape==(len(u),) and train.dtype==np.bool_ and train.any(),'train')
    require(set(weights)=={a[0] for a in ARMS},'five')
    names = {arm:('x','y','n')+extra for arm,extra,_ in ARMS}
    records = {arm:[] for arm in names}
    for arm,keys in names.items():
        w = weights[arm]
        require(w.shape==(parts,len(keys)) and w.dtype==np.float64 and
                np.isfinite(w).all() and (w>=0).all(),'coefficients')
    for j in range(parts):
        mask = train & (g==j)
        n = int(mask.sum())
        if not n:
            for group in records.values():
                group.append((0,None,None))
            continue
        # Boolean indexing copies exactly this training stratum, once for all arms.
        y = u[mask]
        cols = {k:v[mask] for k,v in columns.items()}
        for a in (y,*cols.values()):
            require(a.shape==(n,30,2) and a.dtype==np.float64 and np.isfinite(a).all(),'frames')
            a.setflags(write=False)
        local = _Group(y,cols)
        for arm,keys in names.items():
            w = tuple(Q(float(a)) for a in weights[arm][j])
            record = y,tuple((k,False,cols[k]) for k in keys),w
            bound = local.bound(keys,w)
            if bound is None:
                bound = _exact_group(record)
            records[arm].append((n,bound,record))
        del local
    proofs = {}
    count = int(train.sum())
    for arm,items in records.items():
        upper,low,high = (sum(n*b[h] for n,b,_ in items if n)/count for h in (1,2,3))
        a,b = upper-high,upper-low
        initial = a,b
        if b > plane.LIMIT:
            items = [(n,_tighten(r,h),r) if n else (n,h,r) for n,h,r in items]
            low,high = (sum(n*h[i] for n,h,_ in items if n)/count for i in (2,3))
            a,b = upper-high,upper-low
        decision = True if b <= plane.LIMIT else False if a > plane.LIMIT else None
        proof = _Decision(upper=upper, lower_bounds=(low,high), gap_bounds=(a,b),
                          initial_bounds=initial, within=decision)
        proof._pending = tuple((n,h,r if n and h[2]!=h[3] else None) for n,h,r in items)
        if decision is None or low==high:
            proof._materialize()
        prior_gap = proof.gap_bounds
        if not proof.within:
            # Only a previously failed arm can enter. Preserve the exact upper and mass.
            better = []
            refined = [(n,_alternative_witness(r,h,better),r) if n else (n,h,r) for n,h,r in items]
            lo,hi = (sum(n*h[i] for n,h,_ in refined if n)/count for i in (2,3))
            require(low<=lo<=hi<=upper,'training-alternate-bounds')
            x,y0 = upper-hi,upper-lo
            flag = True if y0<=plane.LIMIT else False if x>plane.LIMIT else None
            proof = _Decision(upper=upper,lower_bounds=(lo,hi),gap_bounds=(x,y0),
                              initial_bounds=initial,within=flag)
            proof._pending = tuple((n,h,r if n and h[2]!=h[3] else None) for n,h,r in refined)
            if flag is None or lo==hi:
                proof._materialize()
            # This reports only an anonymous reason class, never a measured gain.
            proof.better_proved = sum(better,Q(0))/count > plane.LIMIT
            require(not (proof.better_proved and proof.within),'training-witness-contradiction')
        proof.prior_gap = prior_gap
        proofs[arm] = proof
    return proofs
