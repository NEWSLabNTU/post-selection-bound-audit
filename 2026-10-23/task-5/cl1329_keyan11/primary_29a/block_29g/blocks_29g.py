"""P12 29G: synthetic planar block assembly. No file or sampling interface."""
from dataclasses import dataclass, replace
from fractions import Fraction as Q
import numpy as np
from book16 import axis_rule
import plane_29d as plane

check=plane.require
GRID=(1,2,3,5,7,10,15,20)  # integer tenths


@dataclass(frozen=True)
class Row:
    seed:int
    scene:str
    fold:int
    speed:int                       # zero-based, fold-specific
    cg:bool
    nh:bool
    rg:int
    rs:int
    cg10:int
    s10:int
    pg:np.ndarray
    ps:np.ndarray                   # original score-time field
    score:float
    pick:int
    s_on:bool
    s:np.ndarray                    # already executed
    n6:np.ndarray
    base:np.ndarray
    direct:np.ndarray               # V without S
    alpha:float
    W:np.ndarray                    # full deployed base-plus-donor
    D:np.ndarray                    # executed S_donor
    T:np.ndarray                    # executed T-degree
    u:np.ndarray                    # synthetic target minus calibration


def signature(rows):
    return tuple((r.seed,r.scene,r.fold,r.pick,np.float64(r.score).tobytes(),
                  r.s_on,r.s.tobytes(),r.ps.tobytes()) for r in rows)


@dataclass(frozen=True)
class Frozen:
    key:tuple
    positions:tuple
    folds:tuple
    gates:tuple
    tests:tuple
    originals:tuple
    b2:plane.Block
    b3:plane.Block
    v_upper:tuple
    axis_bytes:tuple

    def draw(self,counts):
        local=tuple(counts[i] for i in self.positions)
        mass=tuple(c for c in local for _ in range(30))
        # Preserve all original column bytes, scales, indices and ordering.
        return replace(self.b2,count=mass),replace(self.b3,count=mass),local


def split(x,axis):
    col=x.copy()
    col[:,:,1-axis]=0.
    return col


def _one(key,records):
    rows=tuple(r for i,r in records)
    size=len(rows)
    ones=(1,)*size
    off=key[-1]=='off'
    used=np.array([r.cg for r in rows],dtype=bool)
    params=[np.array([getattr(r,field) for r in rows],dtype=np.int64)
            for field in ('rg','rs','cg10','s10')]
    def stack(k):
        return np.stack([getattr(r,k) for r in rows])
    ps=stack('ps')
    tests=tuple(axis_rule(*params,used,ps[:,:,a],off) for a in (0,1))
    folds=tuple(sorted({(r.fold,r.rg,r.rs,r.cg10,r.s10) for r in rows}))
    gates=tuple((r.scene,r.cg,r.nh) for r in rows)
    pg=stack('pg')
    u=stack('u')
    direct=stack('direct')
    if off:
        common=[('pG.'+side,True,split(pg,j)) for j,side in enumerate('xy')]
        two=plane.block(u,common,ones)
    else:
        cg=np.where(used[:,None,None],pg,0.)
        common=[('CG.x',True,split(cg,0)),('CG.y',True,split(cg,1)),
                ('N6',True,stack('n6')),('B',False,stack('base')),('V.direct',False,direct)]
        two=plane.deployed(u,cg,stack('n6'),stack('base'),direct,ones)
    alpha=np.array([r.alpha for r in rows],dtype=float)[:,None,None]
    rich=common+[('W',False,stack('W')),('alpha.D',False,alpha*stack('D')),
                 ('alpha.T',False,alpha*stack('T'))]
    axis_bytes=[]
    for j,side in enumerate('xy'):
        if all(tests[j]):
            continue
        col=split(ps,j)
        bits=b''.join(r.ps[:,j].tobytes() for r in rows)
        check(col[:,:,j].tobytes()==bits,'score-axis-bits')
        axis_bytes.append((side,bits))
        rich.append(('pS.'+side,True,col))
    three=plane.block(u,rich,ones)
    k=len(two.names)
    check((two.names,two.free,two.columns)==
          (three.names[:k],three.free[:k],three.columns[:k]),'nested')
    v=plane.frames(direct+alpha*stack('s'),size)
    roots=plane.norms(tuple(y-x for y,x in zip(two.y,v)))
    per_window=tuple(sum(z[1] for z in roots[i:i+30])/30 for i in range(0,len(roots),30))
    return Frozen(key,tuple(i for i,r in records),folds,gates,tests,signature(rows),
                  two,three,per_window,tuple(axis_bytes))


@dataclass(frozen=True)
class Layout:
    scenes:tuple
    blocks:tuple
    original:tuple

    def unchanged(self,rows):
        check(signature(rows)==self.original,'S-changed')


def prepare(rows):
    """One synthetic cell and world, all three seeds, one row per seed/scene."""
    before=signature(rows)
    scenes=tuple(r.scene for r in rows if r.seed==0)
    check(len(set(scenes))==len(scenes)>0 and set(r.seed for r in rows)=={0,1,2},'support')
    index={s:i for i,s in enumerate(scenes)}
    for j in range(3):
        check(tuple(r.scene for r in rows if r.seed==j)==scenes,'order')
    groups={}
    tuning={}
    for r in rows:
        check(type(r.speed) is int and 0<=r.speed<10 and type(r.fold) is int and 0<=r.fold<5,'stratum')
        check(all(type(a) is int for a in (r.rg,r.rs,r.cg10,r.s10)) and
              r.cg10 in GRID and r.s10 in GRID,'grid')
        p=(r.rg,r.rs,r.cg10,r.s10)
        check(tuning.setdefault((r.seed,r.fold),p)==p,'fold-params')
        check(all(type(b) is bool for b in (r.cg,r.nh,r.s_on)),'gate')
        check(np.isfinite(r.alpha) and r.alpha>=0 and np.isfinite(r.score),'coefficient')
        for k in ('pg','ps','n6','base','direct','W','D','T','s','u'):
            a=getattr(r,k)
            check(type(a) is np.ndarray and a.dtype==np.float64 and
                  a.shape==(30,2) and np.isfinite(a).all(),'xy')
        on=r.cg or r.nh
        check(r.nh or not r.n6.any(),'N6-closed')
        check(r.s_on or not r.s.any(),'S-closed')
        check(on or not (r.base.any() or r.direct.any()),'off-direct')
        key=(r.seed,'low' if r.speed<3 else 'high','on' if on else 'off')
        groups.setdefault(key,[]).append((index[r.scene],r))
    ans=Layout(scenes,tuple(_one(k,v) for k,v in groups.items()),before)
    ans.unchanged(rows)
    return ans


def validate(layout,counts):
    check(type(counts) is tuple and len(counts)==len(layout.scenes) and
          all(type(i) is int and i>=0 for i in counts) and sum(counts)==len(counts),'draw')
