"""In-memory planar checks. Require the original upstream representative IDs and
native scores. No substitute representative construction or cross-unit re-ranking.
"""
from types import SimpleNamespace as NS
import numpy as np
from account16 import aim30
from training_j import require
from ledger_fields_j import interval
import paired_h
import null_core

def length(x):
    return float(np.hypot(*x.T).mean())

def check_menu(menu):
    require(len(menu)>0 and all(type(k) is int and k>0 and x.shape==(30,2)
                                and x.dtype==np.float64 and np.isfinite(x).all()
                                for k,x in menu.items()),'menu')

def choose(keys,scores,tau):
    j=max(keys,key=lambda k:scores[k])
    return j if scores[j]>tau else 0

def review(u,menu,reps,source_reps,scores,tau,executed):
    """IDs are physical ordinals, positive, kept in the original menu order. 0 is still."""
    check_menu(menu)
    require(tuple(menu)==tuple(scores) and np.isfinite(list(scores.values())).all(),'original-scores')
    require(reps==source_reps and len(set(reps))==len(reps)==min(len(menu),7)
            and all(k in menu for k in reps),'rep-binding')
    require(choose(menu,scores,tau)==executed,'source-decision')
    keys=tuple(k for k in menu if k in reps)
    alt=choose(keys,scores,tau)
    if executed in keys:require(alt==executed,'winner')
    ordered={0:np.zeros_like(u),**menu}
    gain=lambda k:length(u)-length(u-ordered[k])
    full=max(gain(k) for k in ordered)
    reduced=max(gain(k) for k in (0,)+keys)
    near=min((0,)+keys,key=lambda k:(length(ordered[executed]-ordered[k]),k))
    sa,sr,sn=map(gain,(executed,alt,near))
    require(full>=max(reduced,sa,0.) and reduced>=sr,'oracles')
    # Recompute both menu maxima independently from the full residual matrix.
    all_gains=length(u)-np.hypot(*(u-np.stack(list(ordered.values()))).transpose(2,0,1)).mean(1)
    members=[j for j,k in enumerate(ordered) if k==0 or k in keys]
    require(abs(full-all_gains.max())<=1.e-9 and abs(reduced-all_gains[members].max())<=1.e-9,
            'menu-maxima')
    # Independent search including still, then separate checks of the two legs.
    axis_keys=(0,)+keys
    vectors=np.stack([ordered[k] for k in axis_keys])
    ds=np.hypot(*(ordered[executed]-vectors).transpose(2,0,1)).mean(1)
    pos=min(range(len(ds)),key=lambda k:(ds[k],axis_keys[k]))
    dist=length(ordered[executed]-ordered[near])
    e=np.hypot(*(u-vectors).transpose(2,0,1)).mean(1)
    es=length(u-ordered[executed])
    first,second=sa-sn,sn-sr
    require(near==axis_keys[pos] and abs(dist-ds[pos])<=1.e-9 and
            abs(first-(e[pos]-es))<=1.e-9 and abs(second-(e[axis_keys.index(alt)]-e[pos]))<=1.e-9
            and abs(first+second-(sa-sr))<=1.e-9,'nearest-two-legs')
    return NS(HA=full,HR=reduced,SA=sa,SR=sr,near=near,distance=dist,
              first=first,second=second,hit=int(executed in keys),closed=int(alt==0),pick=alt)

def axis(u,pg,own,other,pair):
    """Caller supplies the pair of pre-gate pG winners in the two native menus."""
    check_menu(own)
    if other is None:
        require(pair is None,'no-donor-winner')
        return (0.,)*6
    check_menu(other)
    winners=tuple(min(m,key=lambda k:length(pg-m[k])) for m in (own,other))
    require(winners==pair,'pre-gate-winners')
    return tuple(aim30(*(x[None] for x in (u,pg,own[pair[0]],other[pair[1]])))[0])

# Both adapters keep the ledger ordinal. AB projects S0 + R in ledger order.
def representatives(r,act):
    # null_core.window uses exactly S0 followed by the R rows in ledger order.
    axis=(0,)+r.positions
    Y=act['Y'] if act.get('projected',False) else act['Y'][list(axis)]
    ref=tuple(axis[j] for j in null_core.greedy(Y,null_core.NREP)[1:])
    # Independent farthest-first walk. Strict first maximum, including repeated outputs.
    chosen=[0]
    nearest=np.full(len(axis),np.inf)
    while len(chosen)<min(8,len(axis)):
        v=Y-Y[chosen[-1]]
        nearest=np.minimum(nearest,1000.*np.sqrt(np.sum(v*v,axis=2)).mean(1))
        nearest[chosen]=-np.inf
        chosen.append(int(nearest.argmax()))
    return tuple(axis[j] for j in chosen[1:]),ref

def direction(u,own,borrowed,i,has):
    if not has:return (0.,)*6
    def unit(x):
        n=np.hypot(*x.T)[:,None]
        return np.divide(x,n,out=np.zeros_like(x),where=n!=0)
    # Execution determines travel. Direction always comes from the pre-gate winner.
    a=unit(u)
    left,right=((a*unit(b.raw_mm[i])).sum(1) for b in (own,borrowed))
    result=[]
    for b in (own,borrowed):
        v=np.hypot(*b.move_mm[i].T)
        result.extend((v.mean(),(v*left).mean(),(v*right).mean()))
    return tuple(result)

def native_window(p,i,u):
    f,z,impl=p.fit,p.z,p.impl
    rows=p.seed.rows
    r=rows[i]
    s,cg,d=(p.arms[k] for k in ('S','CG','Sdonor'))
    donor=int(d.source[i])
    require(donor==z.donor[i] and donor>=-1,'original-donor')
    menu=dict(zip(r.positions,r.delta))
    # Both recipes use the recipient's prior. Verify both directions against
    # the native objective without using millimetre geometry to open a gate.
    def score(k,arms):
        act=z.acts[k]
        y=act['Y']
        pri=[]
        for b,label in arms:
            ch=p.choices[label]
            v=ch['lam']*f.prediction_m[impl.K9.ALPHAS.index(ch['alpha']),i]
            require(np.array_equal(-1000.*v,b.prior_mm[i]),'recipe-prior')
            pri.append(v)
        matrix=impl.P.dhat(y,0,np.stack(pri))[:,act['kind']==impl.C.A_REP]
        for line,(b,label) in zip(matrix,arms):
            j=int(line.argmax())
            # Only T1 S stores the separate geometric score in b.score.
            raw=b.original_score if getattr(p,'view',None)=='F0-29' and b is s else b.score
            require(b.source[i]==k and j==b.j[i] and line[j].tobytes()==raw[i].tobytes()
                    and bool(np.isfinite(line[j]) and line[j]>p.choices[label]['tau'])==b.act[i],
                    'source-recipe')
        return matrix[0]
    scores=score(i,((s,'S'),(p.R,'Sdonor')) if p.R.source[i]>=0 else ((s,'S'),))
    chosen=int(s.executed_position[i]) if s.act[i] else 0
    reps,source=representatives(r,z.acts[i])
    a=review(u,menu,reps,source,dict(zip(r.positions,scores)),p.choices['S']['tau'],chosen)
    other=None
    x,y=(int(slot[i]) for slot in f.pg_pair)
    require(0<=x<len(menu),'own-pg')
    pair=None
    if donor>=0:
        score(donor,((d,'Sdonor'),(p.T,'S')))
        dr=rows[donor]
        other=dict(zip(dr.positions,dr.delta))
        require(0<=y<len(other),'donor-pg')
        pair=r.positions[x],dr.positions[y]
    else:
        require(y==-1 and not d.act[i] and not p.T.act[i],'missing-menu')
    b=axis(u,cg.raw_mm[i],menu,other,pair)
    require(abs(b[1]-sum(b[2:5]))<=1.e-9 and abs(b[3]-(b[1]-b[5])/2)<=1.e-9,'axis-split')
    a.fired=int(s.act[i])
    a.ownSize=len(menu)
    a.otherSize=0 if other is None else len(other)
    a.missing=int(other is None)
    for label,arm in (('D',d),('T',p.T)):
        for field,v in zip(TRAVEL,direction(u,s,arm,i,other is not None)):
            setattr(a,label+field,float(v))
    return a,b

TRAVEL=('ownlen','ownL','ownR','otherlen','otherL','otherR')

def ratios(cell,items,ids,*,native=False):
    """items maps (seed,scene) to (review,axis). Ratio of sums on the same sampled support."""
    paired_h.schedule_ok(ids,len(cell.keys))
    fields=('HA','HR','SA','SR','first','second','hit','closed','distance')
    if native:
        fields+=('fired','missing','ownSize','otherSize')+tuple(k+j for k in ('D','T') for j in TRAVEL)
    require(set(items)=={(j,cell.keys[i]) for i in cell.live for j in range(3)},'alignment')
    def collect(i,j):
        r,a=items[j,cell.keys[i]]
        return tuple(getattr(r,k) for k in fields)+tuple(a)
    matrix=np.array([[collect(i,j) for j in range(3)] for i in cell.live]).mean(axis=1)
    require(matrix.shape==(len(cell.live),len(fields)+6) and np.isfinite(matrix).all(),'shape')
    def sample(count):
        if not count.sum():return None
        v=(count@matrix)/count.sum()
        z=dict(zip(fields,v))
        z['L']=z['SA']-z['SR']
        if native:
            z['selectedFraction']=None if not z['fired'] else z['hit']/z['fired']
            z['distanceIfSelected']=None if not z['fired'] else z['distance']/z['fired']
            for k in ('D','T'):
                a,b,c,d,e,f=(z[k+j] for j in TRAVEL)
                z[k+'Direction']=None if not a or not d else (b/a-c/a+e/d-f/d)/2
                z[k+'Choice']=None if not a or not d else (b/a+c/a-e/d-f/d)/2
                z[k+'RatioGap']=None if not a or not d else b/a-f/d
        z['Q']=None if z['HA']==0 else z['HR']/z['HA']*z['SA']-z['SR']
        denom=v[-6]
        for k,x in zip(('A0','parallel','perp','noaxis','mirror'),v[-5:]):
            z[k]=None if denom==0 else x/denom
        return z
    point=sample(np.ones(len(cell.live),dtype=np.int64))
    draws=[sample(np.bincount(d,minlength=len(cell.keys))[list(cell.live)]) for d in ids]
    values={k:[None if z is None else z[k] for z in draws] for k in point}
    return NS(point=point,draws=draws,bands={k:interval(v) for k,v in values.items()},
              undefined={k:v.count(None) for k,v in values.items()})
