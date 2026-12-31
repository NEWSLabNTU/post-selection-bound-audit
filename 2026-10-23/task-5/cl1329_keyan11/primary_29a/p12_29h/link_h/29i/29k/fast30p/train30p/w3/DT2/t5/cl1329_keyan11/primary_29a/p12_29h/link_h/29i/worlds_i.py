"""One projection from each cell's own reader. No file/data API."""
from pathlib import Path
from hashlib import sha256
import sys,math
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[4]
def require(test,msg):
    if not test: raise ValueError(msg)

def pin(p,h):
    require(sha256(p.read_bytes()).hexdigest()==h,'code-'+p.name)

pin(HERE.parent/'common_link.py','71b692c4a1b8b68a48aa434ec9a9d3e313e074dac44ee0d38d4ddc181e6cec82')
sys.path.insert(0,str(HERE.parent))
import common_link as link
require(Path(link.__file__).resolve()==HERE.parent/'common_link.py','link-origin')
import numpy as np
from dataclasses import dataclass
from shared_target import _fixed

# Original pure generator, lines 17-70. Never import the old driver.
T = np.arange(1, 31) / 30.
SHAPE = (T + T ** 2) / (T + T ** 2).mean()               # its mean over the thirty frames is one: a size in mm is then a mean distance over the frames
AXIS = dict(along=np.array([1., 0.]), across=np.array([0., 1.]))
OTHER = dict(along='across', across='along')


def stream(*name):
    return np.random.Generator(np.random.PCG64(int(sha256('|'.join(map(str, name)).encode()).hexdigest()[:16], 16)))


def noise(name, sid, metres, axis):
    """metres: half of the windows end less than about this far off after three seconds."""
    r = stream(name, 'noise', sid)
    a, b, w, size = r.uniform(0, 2 * math.pi), r.uniform(0, 2 * math.pi), r.uniform(.2, .8), metres * math.exp(r.normal(0, .6))
    main, side = AXIS[axis], AXIS[OTHER[axis]]
    u, v = (math.cos(x) * main + .4 * math.sin(x) * side for x in (a, b))
    return size * (w * T[:, None] * u + (1 - w) * T[:, None] ** 2 * v) + r.normal(0, .01, (30, 2))


def sides(name, X, speed, can):
    """(n,) of +1 and -1 for the windows with a replacement, 0 for the others. Only the first forward pass and the past are looked at."""
    out, x = np.zeros(len(X)), X[can]
    sd = x.std(0)
    z = np.clip((x[:, sd > 0] - x.mean(0)[sd > 0]) / sd[sd > 0], -3, 3)
    score = z @ stream(name, 'weights').standard_normal(z.shape[1])
    layer = np.searchsorted(np.quantile(speed[can], np.arange(1, 10) / 10), speed[can], side='right')
    s = np.empty(len(x))
    for k in np.unique(layer):
        m = layer == k
        s[m] = np.where(score[m] > np.median(score[m]), 1., -1.)
    out[can] = s
    return out


def nearest(menu, s0, side, push, axis):
    """Place in the menu of the replacement nearest to S0 pushed by side * push (m, mean over the frames) along axis; the first of equal ones."""
    want = s0 + side * push * SHAPE[:, None] * AXIS[axis]
    return int(np.linalg.norm(menu - want, axis=2).mean(1).argmin())


def signals(name, axis, size_a, push_b, X, speed, S0, menus):
    """(A, B, place): the two planted displacements (n, 30, 2) in m, and which replacement B leads to, -1 without one. menus[i]: (k, 30, 2), empty where there is none."""
    can = np.array([len(m) > 0 for m in menus])
    A, B, place = np.zeros_like(S0), np.zeros_like(S0), np.full(len(S0), -1)
    a, b = sides(name + '|A', X, speed, can), sides(name + '|B', X, speed, can)
    for i in np.flatnonzero(can):
        A[i] = a[i] * size_a * SHAPE[:, None] * AXIS[axis]
        place[i] = nearest(menus[i], S0[i], b[i], push_b, OTHER[axis])
        B[i] = menus[i][place[i]] - S0[i]
    return A, B, place


def rounded(y):
    return np.array(y, np.float32).astype(np.float64)    # as the labels are

ORDER=(('AB','both'),('none','blank'),('A','direct'),('B','move'))
CONFIG=('before06','across',.45,30,.1)

@dataclass(frozen=True)
class Basis:
    cell:object
    view:object
    s0:np.ndarray
    e:np.ndarray
    A:np.ndarray
    B:np.ndarray
    place:np.ndarray

    def bank(self,items):
        world=dict(ORDER)[items]
        y=rounded(self.s0+self.e+('A' in items)*self.A+('B' in items)*self.B)*1000.
        def supply(c,v,w):
            return c.name,v.name,w,tuple(zip(c.keys,v.pins,y))
        return link.target_bank(self.cell,self.view,world,supply)

def basis(data,view,ab_features=None):
    """data from original intake. AB supplies only aligned live F0 features and v0."""
    cell=link.project(data)
    link.bind_view(cell,view)
    first=cell.records[0]
    raw=data['seeds'][0][1]
    s0=np.stack([r['top_m'][0] for r in raw])
    menus=[r['top_m'][list(rec.positions)] for r,rec in zip(raw,first)]
    if cell.name=='Wayformer':
        require(ab_features is None,'wf-no-side')
        wf=wf_modules()[0]
        require(cell.columns==wf.COLUMNS,'wf-columns')
        X=np.stack([r.x for r in first])
        speed=X[:,20]
    else:
        require(ab_features is not None,'ab-live-F0')
        keys,live_x,v0=ab_features
        ix=list(cell.live)
        require(keys==tuple(cell.keys[i] for i in ix),'ab-live-order')
        require(live_x.shape==(len(ix),36) and v0.shape==(len(ix),)
                and live_x.dtype==v0.dtype==np.float64 and np.isfinite(live_x).all()
                and np.isfinite(v0).all() and (v0>=0).all(),'ab-live-shapes')
        # Only live indices are touched by sides(). No invented missing features.
        X=np.full((len(first),36),np.nan)
        speed=np.full(len(first),np.nan)
        X[ix]=live_x
        speed[ix]=v0
    name,axis,metres,size_a,push_b=CONFIG
    e=np.stack([noise(name,k,metres,axis) for k in cell.keys])
    a,b,where=signals(name,axis,size_a/1000,push_b,X,speed,s0,menus)
    return Basis(cell,view,*(_fixed(x) for x in (s0,e,a,b)),where)

WF_FILES=[
 [
  "cl1328_wf_origin/p12_29h/wf29h.py",
  "9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f"
 ],
 [
  "cl1328_wf_origin/p12_29h/wire29h.py",
  "b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"
 ],
 [
  "cl1328_wf_origin/p12_29h/fit_h/kernels.py",
  "2a4c242db5a662925edef40396f05ff8aba94cfc1697649e0e769f5d1dc4eba9"
 ],
 [
  "cl1328_wf_origin/p12_29h/fit_h/prepare_h.py",
  "bc2b8967fd29d454370f4093b01d3fddb2f1425fd022114a6b39228244d0ea75"
 ],
 [
  "cl1328_wf_origin/p12_29h/fit_h/choose_h.py",
  "e3fb02498a43adce10c34e4521acaf30537f11f8fbfc3f87a252839e924d7d28"
 ]
]
def wf_modules():
    for p,h in WF_FILES: pin(ROOT/p,h)
    sys.path.insert(0,str(ROOT/'cl1328_wf_origin'))
    from p12_29h import wf29h, wire29h
    from p12_29h.fit_h import kernels,prepare_h,choose_h
    mods=(wf29h,wire29h,kernels,prepare_h,choose_h)
    for mod,(p,h) in zip(mods,WF_FILES):
        require(Path(mod.__file__).resolve()==ROOT/p,'wf-origin')
    return mods

def wf_fit(src,items):
    require(src.cell.name=='Wayformer','wf-only')
    *_,prep,choose=wf_modules()
    bank=src.bank(items)
    p=prep.prepare(src.cell,bank)
    return p,choose.iter_folds(p)
