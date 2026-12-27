"""Restricted table projection only. No file reads, writing or approval.
Source objects must be authenticated and aligned by the original caller.
"""
from math import fsum, isfinite
import gain20 as g
from gain20 import SEEDS, require, number

def layout(line,passing,base,d,three=False):
    # The two supplemental cells go next to W2; R has no band.
    passing=tuple(passing)
    require(line in ('WF36','DenseTNT','NDPNet','ARM','Q6','MTR-F','WF-plan','MTR-plan'))
    require(three == (line in ('Q6','WF-plan','MTR-plan','ARM')))
    require(set(d)==set(passing) and tuple(s for s in SEEDS if s in passing)==passing)
    if base is None:base={}
    require(set(base)<=set(map(str,passing)))
    original={s:number(d[s]) for s in passing}
    clean={}
    for s in passing:
        cell=base.get(str(s))
        if cell is None or (isinstance(cell,dict) and (set(g.BASE)-set(cell) or
                any(cell[k] is None for k in g.BASE))):
            clean[str(s)]=None
        else:
            require(type(cell) is dict and set(cell)==set(g.BASE))
            clean[str(s)]={k:number(cell[k]) for k in g.BASE}
            require(all(v>=0 for v in clean[str(s)].values()))
    if three and passing!=SEEDS:
        # Don't invoke the generic two-seed pool for incomplete three-system sets.
        values={str(s):g.report((s,),{str(s):clean[str(s)]},{s:original[s]})['per'].get(str(s))
                for s in passing}
        pooled=None
    else:
        reports=g.report(passing,clean,original)
        values,pooled=reports['per'],reports['combined']
    main=[]; appendix=[]
    def row(members,point,desc,raw):
        key=(line,members,'mm')
        if desc is None:
            main.append(key+(point,None,None))
            appendix.append(key+(None,)*7)
            return
        a,b=desc['net_improve'],desc['net_avoid']
        main.append(key+(point,a,b))
        appendix.append(key+tuple(raw[k] for k in g.BASE)+
                        (desc['cost_improve'],desc['cost_avoid'],desc['R']))
    for s in passing:row((s,),original[s],values.get(str(s)),clean[str(s)])
    if (passing==SEEDS if three else len(passing)>=2):
        n=len(passing)
        means=None if pooled is None else {k:fsum(v[k] for v in clean.values())/n for k in g.BASE}
        row(passing,fsum(original.values())/n,pooled,means)
    return dict(W2_side_mm=tuple(main),gain_appendix_mm=tuple(appendix),
                absent=tuple(s for s in SEEDS if s not in passing),pool_available=pooled is not None)

def wf(rows,gates,split):
    # WF output.accept_aggregates_once, after the protected original table.
    require(set(gates)==set(SEEDS))
    ok=tuple(s for s in SEEDS if gates[s]['pass'])
    pairs=[(r[3][0],r[5]) for r in rows if r[:3]==('WF','F0-36','mm')
           and r[4]=='W2' and len(r[3])==1]
    require(len(pairs)==len(ok))
    return layout('WF36',ok,split,dict(pairs))

def t1(products,j,eps):
    # Same original T1 call, after acceptance, before discarding products.
    ok=tuple(j['passing'])
    d={s:j['per_seed'][str(s)]['views']['F0-29']['W2']['point'] for s in ok}
    return layout(j['model'],ok,g.t1(products,j,eps),d)

def arm(buffers):
    import arm20
    d={}
    base=arm20.aggregate(buffers,d)
    return layout('ARM',SEEDS,base,d,True)

def q6(reg,split):
    # Original aggregate support only. Never use the mean in lieu of any system.
    d={s:reg['S-N6'][str(s)]['point'] for s in SEEDS}
    g.same(fsum(d.values())/3,reg['S-N6']['average']['point'],1e-9)
    return layout('Q6',SEEDS,split,d,True)

def mtr_f(members,formal,points,ordered_ids,eps):
    require(len(ordered_ids)==len(set(ordered_ids))>0)
    w=[1./len(ordered_ids)]*len(ordered_ids)
    base=g.collect(members,formal,w,points,eps)
    return layout('MTR-F',members,base,{s:points[s][2] for s in members})

def plan(line,pop,triples,points,eps):
    require(line in ('WF-plan','MTR-plan'))
    base=g.collect(SEEDS,triples,g.plan_weights(pop),points,eps)
    return layout(line,SEEDS,base,{s:points[s][2] for s in SEEDS},True)
