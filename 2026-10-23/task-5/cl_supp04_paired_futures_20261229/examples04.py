"""Independent constructive illustrations of signed L245. Not the private authors' input data.
Yield arrays of future samples and complete menus, a realized displacement and a numeric threshold.
Coordinates are in example units. All comparisons use the frame-average Euclidean metric.
"""
import numpy as np
import math
def vec(x,y=0):return np.array([x,y],float)
def traj(x,y=0):return np.tile(vec(x,y),(30,1))
def symmetric(v):
    return np.stack([v,-v]*100+[0*v])
def point(p):return np.repeat(p[None],201,axis=0)
def one():
    # Shared dispersion concentrated in the first half. Empirical loss at the spread action exceeds
    # the concentrated action by (202*.2812... - 1)/402. The signed example reports the rounded gap.
    p=traj(3);v=traj(0);v[:15,0]=1
    b=(.13881*402+1)/202
    a=np.stack([p+v,p+traj(b)])
    e=symmetric(v)
    return [(p,e,e,e,a,p+sample,0.) for sample in e]
def two():
    # X and Y groups have perpendicular dispersion. The shorter X action wins in the isotropic mixture.
    p=traj(3)
    x,y=symmetric(traj(1)),symmetric(traj(0,1))
    pool=np.concatenate((x,y))
    short=2*.09129+.25/201
    menu=np.stack([p+traj(short),p+traj(0,.25)])
    return [(p,e,pool,pool,menu,p+sample,0.) for e in (x,y) for sample in e]
def three():
    # Each group's local cloud is constant. First action is nearest, third wins on the raw pool.
    # An uncentered shared cloud instead selects the second action in the two extreme groups.
    p=traj(4)
    es=[point(traj(k)) for k in (-2.4,0,2.4)]
    raw=np.concatenate(es)
    D=math.hypot(1,.1)
    result=[]
    for direction,e in zip([1,0,-1],es):
        m=p+e[0]
        actions=np.stack([m+traj(0,1),m-traj((D+.2)*direction),m+traj((D+.3)*direction)]) if direction else m[None]
        result.append((p,e,np.zeros_like(raw),raw,actions,m+traj(.1*direction),0.))
    return result
def four():
    # The first group never opens Q but the full-pool action gains two. The third gains .4 by switching.
    p=traj(2)
    es=[point(traj(x)) for x in (-2,0,2)]
    raw=np.concatenate(es)
    return [(p,e,np.zeros_like(raw),raw,np.stack([traj(2),traj(4)]),traj(u),0.) for e,u in zip(es,[2,2,3.2])]
def approximate():
    # 201 samples, near a kink. The positive case needs the signed v term, the other retains negative c.
    t=np.stack([traj(120e-6),traj(-120e-6)]*100+[traj(0)])
    return [(t,traj(5e-6),traj(d)[None]) for d in (5.5e-6,4.9e-6)]

