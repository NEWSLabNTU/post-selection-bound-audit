"""One bound in-memory reader per authorized seed. No opening, fitting certificate, or export."""
from types import SimpleNamespace as NS
import numpy as np
from . import features,features_v1,items18_k31,statistics_core,analysis_core,cl298_core,cl240_core,cl259_core,cl243_core
from . import native,independent,joint,executed29
from .native import need
def library():
    need(features_v1.K==cl240_core.K==31 and len(features.REP_NAMES)==36)
    need(features.features_v1 is features_v1 and cl298_core.K9 is cl259_core)
    need(cl259_core.C is cl240_core and cl298_core.AC is analysis_core)
    return NS(features=features,items=items18_k31,statistics=statistics_core,c298=cl298_core,
              c240=cl240_core,c259=cl259_core,c243=cl243_core,analysis=analysis_core)
def prelabel(model,inputs,roster):
    # Feed from the authorized existing integrity pass only. No new file read.
    seen=set();out=np.zeros(6,dtype=np.int64)
    for i,(meta,raw) in enumerate(inputs):
        need(meta.sid==roster[i] and meta.sid not in seen)
        seen.add(meta.sid)
        a=native.decode(model,meta.slots,meta.outs,meta.physical,raw)
        exact=(a.p==a.p.max(axis=1,keepdims=True)).sum(1)>1
        miss=~(a.k==a.win[:,None]).any(axis=1)
        out+=np.array([len(a.p),exact.sum(),miss.sum(),int(miss[0]),int(miss[0] and bool(meta.outs)),
                       int(np.sum(miss & ~exact))],dtype=np.int64)
    need(len(seen)==len(roster))
    return dict(zip(('actions','tied','outside','S0_outside','S0_replaceable_outside','outside_unique_max'),map(int,out)))
def executed_share(z,rows,acted,eps):
    # CL1329 r2. fit.acted, fit.s_choice and the rows follow the order of W1, W4 and W2.
    # Two separate scalars. Never part of native27 or of the four non-negative totals.
    try:return executed29.seed(z.W1,z.W4,z.W2,z.fit.acted['S|F0'],z.fit.s_choice,
                               [row.L for row in rows],z.independent,acted,eps)
    except executed29.CAUGHT as e:
        return dict(absent=str(e) or type(e).__name__)
def summarize_one(model,seed,ordered,superset,observations,cuts,train,draws,independent_inputs,tolerances):
    # Caller has applied eligibility, authorization and census checks. Views must be bound separately.
    lib=library()
    need(model in ('WF','MTR') and seed in (20261006,20261007,20261008))
    need(train is not None and len(train)==2)
    need(len(ordered)==len(set(ordered))==len(superset) and list(superset)==sorted(set(superset)))
    independent.compare_indices(draws,len(ordered))
    rows=[];menu_ids=[]
    for i,(m,raw,y,cv,o) in enumerate(observations):
        need(m.sid==ordered[i] and m.superset_index==superset[i])
        need(m.ego==m.slots[0])
        need(m.has_annotation is (m.selected_ids is not None))
        row=native.reduce_window(lib,model,m,raw,y,cv,o,cuts,i)
        need(row.X.shape==(36,) and int((row.kind==2).sum())==31*row.L)
        rows.append(row)
        if model=='MTR':menu_ids.append((m.sid,tuple(m.slots),tuple(m.outs),row.y))
    need(len(rows)==len(ordered))
    z=native.fit_seed(lib,rows,train,draws,seed)
    if not z.gate['pass']:return z
    z.independent=independent.review(rows,independent_inputs,z,seed,draws,train,*tolerances)
    for b,c in [(z.W1,z.W4+z.W2),(z.W1,z.fit.totals['S|F0']-z.fit.baseline)]:
        need(np.allclose(b,c,rtol=0.,atol=tolerances[0]))
    if model=='MTR':
        z.fixed_menu=tuple(menu_ids)
        # CL1327 private native Top-1 descriptive totals, never C or refitted.
        # Physical swap index follows the same ordering as frozen_C.
        from math import fsum
        empty=abstain=acted=0
        pairs=[]
        for i,row in enumerate(rows):
            on=bool(z.fit.acted['S|F0'][i])
            j=int(z.fit.s_choice[i])
            selected=0
            if on:
                swaps=np.flatnonzero(row.kind==2)
                need(0<=j<len(swaps))
                selected=int(swaps[j])
                acted+=1
            else:
                need(j==-1)
                if row.L:abstain+=1
                else:empty+=1
            pairs.append(tuple(float(a[k]) for k in (0,selected)
                               for a in (row.loss.J,row.loss.last)))
        need(acted+abstain+empty==len(rows))
        names=('S0_ADE30_mm','S0_FDE30_mm','S_native_ADE30_mm','S_native_FDE30_mm')
        z.native27=dict(zip(names,(fsum(col)/len(rows) for col in zip(*pairs))))
        z.native27.update(windows=len(rows),empty_swap=empty,
                          abstain_nonempty=abstain,acted=acted)
        z.executed29=executed_share(z,rows,acted,tolerances[0])
    return z
def frozen_C(reference,ordered_f,ordered_c,certificate):
    # Formal choices only. Both arms arrive already in the registered common support and local frame.
    # Implement S and N6 sensitivity, without treating a second fit as a certificate.
    need(tuple(ordered_f)==tuple(ordered_c) and len(ordered_f)==len(certificate))
    need(reference.gate['pass'] and len(set(ordered_f))==len(ordered_f))
    out=[]
    for i,(m,raw) in enumerate(certificate):
        key,slots,outs,target=reference.fixed_menu[i]
        need(key==ordered_f[i]==m.sid and slots==tuple(m.slots) and outs==tuple(m.outs))
        physical=tuple(x for x in native.menu(slots,outs) if x[0]==2)
        a=native.decode('MTR',m.slots,m.outs,m.physical,raw)
        swap=[j for j,idn in enumerate(m.physical) if idn[0]==2]
        need(tuple(m.physical[j] for j in swap)==physical)
        s0,menu=a.Y[0],a.Y[swap]
        calibration,n6_correction=reference.fit.calibration[i],reference.fit.n6_fixed[i]
        need(len(menu)==len(physical))
        y,x,c,q=(native.finite(a,(30,2)) for a in (target,s0,calibration,n6_correction))
        j=int(reference.fit.s_choice[i])
        s=x-c
        if reference.fit.acted['S|F0'][i]:
            need(0<=j<len(menu) and physical[j][0]==2)
            s=native.finite(menu[j],(30,2))-c
        else:need(j==-1)
        n6=x-c-q if reference.fit.acted['N6|F0'][i] else x-c
        loss=lambda z:1000*np.linalg.norm(z-y,axis=1).mean()
        out.append((loss(x-c)-loss(n6),loss(n6)-loss(s)))
    return np.asarray(out)
