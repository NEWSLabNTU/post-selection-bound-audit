"""28F additional panels. No readers. Reuse the same order, masks and full paired draws."""
from dataclasses import dataclass
import numpy as np
import table2 as t
from table2 import MODELS, SEEDS, need

@dataclass(frozen=True)
class Pool:
    key:str
    ego:str
    pre:tuple          # signed distinct non-ego IDs before truncation
    slots:tuple        # occupied, non-ego
    outside:tuple
    legal:object       # None means no evidence; () means confirmed complete and empty
    eligible:object

@dataclass(frozen=True)
class Layer:
    key:str
    source:str
    excluded:int       # actual outer fold excluded when defining the cutpoints
    value:int          # signed fold-specific NDPNet layer, zero-based

@dataclass(frozen=True)
class Arm:
    key:str
    fold:int
    eligible:bool
    s:float
    cg:float
    n6:float

@dataclass(frozen=True)
class ArmSeed:
    model:str
    seed:str
    passed:bool
    basis:str          # totals over native for AB/NDP, increments over calibration for WF
    rows:tuple

AXES=('le14','15-31','gt31','32-44','45-64','65+')
CONTROLS=('S-CG(F0)','S-N6')

def index(rows,ids,kind):
    need(type(rows) is tuple and len(rows)==len(ids) and all(type(x) is kind for x in rows),'shape')
    keyed={x.key:x for x in rows}
    need(len(keyed)==len(ids) and set(keyed)==set(ids),'identity')
    return tuple(keyed[i] for i in ids)

def physical(v):
    if v is None:return 3
    need(t.finite(v) and v>=0,'speed')
    return 0 if v<.5 else 1 if v<5 else 2

def bands(n):
    if n<=14:return (0,)
    if n<=31:return (1,)
    return (2,3 if n<=44 else 4 if n<=64 else 5)

def levels(ids,folds,proof):
    if proof is None:return None
    by=index(proof,ids,Layer)
    for row,f in zip(by,folds):
        need(row.source=='NDPNet' and type(row.excluded) is int and row.excluded==f,'outer')
        need(type(row.value) is int and 0<=row.value<10,'layer')
    return np.array([r.value for r in by],dtype=int)

def inspect_pool(row):
    pre,slots,outs=row.pre,row.slots,row.outside
    for seq in (pre,slots,outs):
        need(type(seq) is tuple and all(type(i) is str and i for i in seq)
             and len(seq)==len(set(seq)) and row.ego not in seq,'pre')
    need(type(row.ego) is str and row.ego and not set(slots).intersection(outs)
         and set(slots+outs)==set(pre),'partition')
    if row.legal is None:
        need(row.eligible is None,'unknown')
        return
    need(type(row.legal) is tuple and type(row.eligible) is bool and bool(row.legal)==row.eligible
         and all(type(p) is tuple and len(p)==2 and p[0] in slots and p[1] in outs for p in row.legal)
         and len(set(row.legal))==len(row.legal),'physical-menu')

def context(ids,folds,pools,anchors,proof,ref=None):
    need(type(ids) is tuple and len(set(ids))==len(ids)>0 and all(type(i) is str and i for i in ids)
         and type(folds) is tuple and len(folds)==len(ids)
         and all(type(f) is int and 0<=f<5 for f in folds),'order')
    need(type(anchors) is dict and set(anchors)==set(ids),'anchor-axis')
    # Only the signed common history projection supplies these speeds. Never read a WF layer.
    v=np.array([physical(anchors[k]) for k in ids])
    dec=levels(ids,folds,proof)
    need(t.triples(pools),'three')
    projected={m:index(pools[m],ids,Pool) for m in MODELS}
    for m in MODELS:
        for r in projected[m]:inspect_pool(r)
    base=projected[MODELS[0]]
    for m in MODELS[1:]:
        for a,b in zip(base,projected[m]):
            need(a.ego==b.ego and set(a.pre)==set(b.pre),'pool-identity')
    n=np.array([len(x.pre) for x in base])
    flags={m:tuple(x.eligible for x in projected[m]) for m in MODELS}
    common=[]
    for i in range(len(ids)):
        rr=[flags[m][i] for m in MODELS]
        common.append(False if False in rr else None if None in rr else True)
    if ref is not None:
        need(ref.ids==ids and ref.folds==folds,'binding')
        expected=t.axis(ref)
        need(flags==ref.eligible and all(tuple(x.legal for x in projected[m])==ref.legal[m]
                                         for m in MODELS),'menu-binding')
        need(tuple(common)==tuple(expected),'common')
    return n,v,dec,flags,tuple(common)

def counts(ctx):
    n,v,dec,flags,common=ctx
    def cube(mask):
        result=np.zeros((6,4,4),dtype=np.int64)
        for k,s,x in zip(n,v,mask):
            for q in bands(k):
                result[q,0,s]+=1
                result[q,3 if x is None else 1 if x else 2,s]+=1
        need(np.array_equal(result[:,0],result[:,1:].sum(axis=1)) and
             np.array_equal(result[2],result[3:].sum(axis=0)) and result[:3,0].sum()==len(n),'rejoin')
        return result.tolist()
    tab=None
    if dec is not None:
        mat=np.zeros((6,10),dtype=np.int64)
        for k,h,x in zip(n,dec,common):
            if x is True:
                for q in bands(k):mat[q,h]+=1
        need(np.array_equal(mat[2],mat[3:].sum(axis=0)) and mat[:3].sum()==common.count(True),'ten-sum')
        tab=mat.tolist()
    return dict(objects=AXES,speed_mps=('[0,0.5)','[0.5,5)','[5,inf)','missing'),
                status=('all','eligible','no','unknown'),models={m:cube(flags[m]) for m in MODELS},
                common=cube(common),common_eligible_by_ndp_outer_layer_0_to_9=tab)

def table1(ids,folds,pools,anchors,proof,*,candidate=None):
    return t.exact_payload(counts(context(ids,folds,pools,anchors,proof)),candidate)

def arm_means(ref,arms):
    need(t.triples(arms),'three')
    values=[]
    for m in MODELS:
        need(type(arms[m]) is tuple and len(arms[m])==3,'seeds')
        acc=[]
        for j,seed in enumerate(arms[m]):
            need(type(seed) is ArmSeed and seed.model==m and seed.seed==SEEDS[j]
                 and seed.passed is ref.gates[m][j],'gate')
            need(seed.basis==('increment' if m=='Wayformer' else 'total'),'basis')
            if not seed.passed:continue
            rows=index(seed.rows,ref.ids,Arm)
            for i,r in enumerate(rows):
                need(type(r.fold) is int and ref.folds[i]==r.fold and r.eligible is ref.eligible[m][i],'arm-axis')
                need(all(t.finite(x) for x in (r.s,r.cg,r.n6)),'arm-value')
            acc.append([(r.s,r.cg,r.n6) for r in rows])
        z=np.mean(acc,axis=0)
        values.append(z[:,0:1]-z[:,1:3])
    return np.column_stack(values)

def evaluate(mask,n,stratum,width,M,x):
    # Weights are fixed once on the union of all three child bands, including 45-64.
    target=mask & (n>31)
    if stratum is None:return dict(missing='no-certified-layers')
    if not target.any():return dict(missing='empty-target')
    if np.any(target & (stratum>=width)):return dict(missing='missing-speed',windows=int((target & (stratum>=width)).sum()))
    freq=np.bincount(stratum[target],minlength=width)
    den=int(freq.sum())
    out=np.zeros((len(M)+1,len(MODELS)*2))
    gaps=[]
    for k in np.flatnonzero(freq):
        take=target & (stratum==k)
        lo=take & (n<=44)
        hi=take & (n>=65)
        if not (lo.any() and hi.any()):
            gaps.append([int(k),int(lo.sum()),int(hi.sum())])
            continue
        out+=(int(freq[k])/den)*(t.means(M,x,hi)-t.means(M,x,lo))
    if gaps:return dict(missing='positive-weight-strata',index_low_high=gaps,weight_counts=freq.tolist())
    z=out.reshape(len(out),3,2)
    return dict(weight_counts=freq.tolist(),
                by_model={m:{a:t.stat(z[:,i,j]) for j,a in enumerate(CONTROLS)} for i,m in enumerate(MODELS)},
                equal={a:t.stat(z[:,:,j].mean(axis=1)) for j,a in enumerate(CONTROLS)})

def interpretation(ten,physical3):
    result={}
    for c in CONTROLS:
        if 'missing' in ten or 'missing' in physical3:
            result[c]=None
            continue
        band=ten['equal'][c]['A95']
        point=physical3['equal'][c]['point']
        result[c]=None if band is None or point is None else bool(band[0]>0 and point>0)
    return result

def _from_state(ref,M,state,pools,anchors,proof,arms,*,candidate=None):
    # Only inside the same trusted call, with unchanged references and draw order.
    ctx=context(ref.ids,ref.folds,pools,anchors,proof,ref)
    n,v,dec,_,_=ctx
    joint=state[0]
    fine={name:t._panel(M,state,joint & pick) for name,pick in
          zip(AXES[3:],((n>=32)&(n<=44),(n>=45)&(n<=64),n>=65))}
    data=dict(table2_children=fine,table1=counts(ctx))
    if arms is not None:
        x=arm_means(ref,arms)
        ten=evaluate(joint,n,dec,10,M,x)
        three=evaluate(joint,n,v,3,M,x)
        data['table3_4']={'ten':ten,'physical':three,'descriptive_only':interpretation(ten,three)}
    else:data['table3_4']={'missing':'no-certified-arms'}
    return t.exact_payload(data,candidate)

def _more(ref,batches,M,pin,pools,anchors,proof,arms,synthetic,*,candidate=None):
    state=t._prepare(ref,batches,M,pin,synthetic)
    return _from_state(ref,M,state,pools,anchors,proof,arms,candidate=candidate)

def additional(ref,batches,M,pin,pools,anchors,proof,arms,*,candidate=None):
    return _more(ref,batches,M,pin,pools,anchors,proof,arms,False,candidate=candidate)

def joint(ref,batches,M,pin,pools,anchors,proof,arms):
    # When both parts are authorized at once, give the overall panel first.
    state=t._prepare(ref,batches,M,pin,False)
    yield t.exact_payload(t._panel(M,state,state[0]))
    yield _from_state(ref,M,state,pools,anchors,proof,arms)
