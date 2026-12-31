"""Acceleration of the P12 bound on submitted binary columns.

The only new witness choice is a componentwise truncation towards zero
inside the unit disk (signed supplement 03, section 4). All dot products,
Gram matrices, per-frame length enclosures and their averages are exact.
The fit and the independent verifier each build their own integer columns.
"""
from fractions import Fraction as Q
from math import isqrt

UNIT = 1 << 160
ROOT_BITS = 112


def lift(a):
    # Every input is a binary float or an exact power-of-two scaling thereof.
    d = max((v.denominator for v in a), default=1)
    if d & (d - 1) or any(d % v.denominator for v in a):
        raise ValueError("expected binary input")
    return tuple(v.numerator * (d // v.denominator) for v in a), d


def residual(target, cols, weights):
    # Same residual as the original column dot, with a common binary scale.
    y, d = target
    w, den = lift(tuple(q / h for q, (_, h) in zip(weights, cols)))
    m = max(den, d)
    r = [v * (m // d) for v in y]
    for a, (c, _) in zip(w, cols):
        if a:
            a *= m // den
            r = [x - a * y for x,y in zip(r,c)]
    return r, m


def enclose(x, den, count, direction=False):
    # floor(sqrt(s)*2**t) takes the identical binary scale as plane.root.
    # Every term can be aligned to a single denominator den * 2**112.
    lo = hi = 0
    u = []
    for j, k in enumerate(count):
        a, b = x[2*j], x[2*j+1]
        if not k or not (a or b):
            if direction:
                u.extend((0,0))
            continue
        s = a*a + b*b
        shift = (s.bit_length() // 2)
        t = ROOT_BITS - shift
        n = isqrt(s << (2*t) if t >= 0 else s >> (-2*t))
        lower = n << shift
        upper = lower if lower*lower == s << (2*ROOT_BITS) else (n+1) << shift
        lo += k*lower
        hi += k*upper
        if direction:
            # Truncation only decreases absolute components. Check exactly.
            scale = ROOT_BITS + 160
            ax = (abs(a) << scale) // upper
            by = (abs(b) << scale) // upper
            if ax*ax + by*by > UNIT*UNIT:
                raise ArithmeticError("direction")
            u.extend((ax if a>=0 else -ax, by if b>=0 else -by))
    divisor = (den << ROOT_BITS)*sum(count)
    return Q(lo,divisor), Q(hi,divisor), tuple(u)


def inner(a,b,m,total):
    x,dx = a
    y,dy = b
    return Q(sum(u*v*k for u,v,k in zip(x,y,m) if k and u and v), dx*dy*total)


class System:
    def __init__(self, b, p):
        self.b = b
        self.p = p
        self.y = lift(b.y)
        self.cols = tuple(lift(c) for c in b.columns)
        self.m = tuple(t for k in b.count for t in (k,k))
        self.total = sum(b.count)
        self.unscaled = None
        self.bound = None

    def point(self,w):
        r,d = residual(self.y,self.cols,w)
        return enclose(r,d,self.b.count)[1]

    def setup(self):
        b,p = self.b,self.p
        cols = tuple(self.cols[k] for k in b.keep)
        a = [[None]*len(cols) for _ in cols]
        for i,x in enumerate(cols):
            for j in range(i+1):
                a[i][j] = a[j][i] = inner(x,cols[j],self.m,self.total)*b.scales[i]*b.scales[j]
        self.G = tuple(map(tuple,a))
        self.eig = p.eigen_floor(self.G) if cols else Q(0)
        self.bound = Q(0)
        if self.eig:
            low = p.root(self.eig*Q(min(k for k in b.count if k),self.total))[0]
            self.bound = 2*enclose(*self.y,b.count)[1]/low

    def certificate(self,w):
        b,p = self.b,self.p
        if self.bound is None:
            self.setup()
        r,d = residual(self.y,self.cols,w)
        lo,hi,u = enclose(r,d,b.count,True)
        flags = tuple(b.free[i] for i in b.keep)
        products = tuple(inner(x,(u,UNIT),self.m,self.total) for x in self.cols)
        objective = inner(self.y,(u,UNIT),self.m,self.total)
        correction = debit = Q(0)
        active = ()
        z = tuple(Q(v,UNIT) for v in u)
        if self.eig:
            path = 'inverse'
            prod = tuple(products[k]*s for k,s in zip(b.keep,b.scales))
            debit = self.bound*sum((abs(a) if f else max(a,Q(0))) for a,f in zip(prod,flags))
        elif b.x:
            # Original exact singular-column construction and original-column checks.
            path = 'orthogonal'
            z,correction,active = p._project(b,z,flags,self.G)
            products = tuple(p._witness_inner(b,c,z) for c in b.columns)
            objective = p._witness_inner(b,b.y,z)
            p.require(p._unit(b,z),'direction')
        else:
            path = 'zero-columns'
        if not self.eig:
            p.require(all(t==0 if f else t<=0 for t,f in zip(products,b.free)),'original-columns')
        lower = max(Q(0),objective-debit)
        p.require(lower<=hi,'order')
        return p.Proof(w,lo,hi,lower,hi-lower,path,z,self.eig,self.bound,debit,correction,active,products)
