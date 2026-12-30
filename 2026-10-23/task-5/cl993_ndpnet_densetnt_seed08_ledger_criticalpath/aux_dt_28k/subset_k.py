"""T3 linkage using only original, previously scored scalar columns in memory.
The enclosing receiver still owns its unique reservation, actual receipt and true exit.
"""
from typing import NamedTuple
import numpy as np
from shared_j import T3, equal, finite, need, role
from members_k import ordered, translation
import ports_j
import w11_j


class Private(NamedTuple):
    # For the originating custodian only. Never emit these ledgers as an ACK.
    main: object
    summary: dict
    n2: dict


def _grid(w):
    yield 'S0',(0,-1,'','',-1)
    for i,old in enumerate(w.slots,1):
        yield 'D:%d'%i,(1,i,str(old),'',-1)
    for i,old in enumerate(w.slots,1):
        for j,new in enumerate(w.outside):
            yield 'R:%d:%d'%(i,j),(2,i,str(old),str(new),j)


def _actions(w,keys,projected):
    """From scoring.actions_projection tuples, checked against the r7 keys in the same order."""
    want=1+len(w.slots)*(1+len(w.outside))
    need(len(keys)==len(projected)==want,'action_count')
    result=[]
    for key,line,(wire,identity) in zip(keys,projected,_grid(w)):
        sid,kind,i,old,new,j,ade,gain=line
        need(sid==w.name and key==wire,'action_key')
        need(equal((kind,i,str(old),str(new),j),identity),'action_identity')
        need(finite(ade) and ade>=0 and finite(gain),'action_mm')
        result.append(identity+(ade,gain))
    return result


def _n2(x,p,block,targets):
    # r7 N2 has no order control. observed entries: keys, (actions_projection, windows_projection).
    label=str(x.base.seed)+'/eps'+p.index
    actions={}; windows={}
    for w,keys,(projection,win) in ordered(x,p,block):
        need((win['n_occ'],win['L_w'])==(len(w.slots),len(w.outside)),'structure')
        rows=_actions(w,keys,projection)
        need(rows[0][5]==win['J_S0_mm'],'origin_mm')
        windows[w.name]=win
        actions[w.name]=rows
    return dict(label=label,actions=actions,windows=windows,t1=targets)


def consume(x,route,groups,targets,wr,m_mm,beside):
    """wr is the already bound projected.WR (K31), targets are scoring.t1_targets by Product.
    For already paired data, pass the original packs to ports_j.from_n2 directly instead.
    """
    b=x.base
    need(wr.K==31 and finite(m_mm),'pair_binding')
    ids=tuple(w.name for w in b.windows)
    need(route.seed==b.seed and route.main.source==b.source and route.main.complete is True
         and route.main.usable is True and tuple(r.scenario for r in route.main.rows)==ids,
         'main_binding')
    named=tuple(p for p,_ in route.full[0][2])
    need(tuple(map(role,named))==T3 and set(targets)==set(named[2:]),'t3_scope')
    it=iter(groups)
    packet=[]; packs=[]; n2={}
    for j,p in enumerate(named):
        block=next(it,None)
        need(block is not None,'subset_missing')
        if j<2:
            packet.append(translation(x,route.access,p,block))
        else:
            target=_n2(x,p,block,targets[p])
            raw=wr.cl168_run(x.ledger,target,m_mm,ids,b.draws[:2000],mode='n2')
            need(raw['recon']['ok'] is True,'reconciliation')
            one={'ledger':target,'rows':raw['rows']}
            packs.append((p,one))
            n2[(b.seed,j-2)]=one
    extra=object()
    need(next(it,extra) is extra,'subset_extra')
    affected,paired=ports_j.from_n2(b,route,tuple(packs))
    summary=w11_j.subset(b,route,tuple(packet)+affected,paired,beside)
    return Private(x,summary,n2)


class Receiver:
    """Callable at the existing consume(request,route,emit) boundary inside the original worker.

    Source supplies only already admitted same-request objects to this callback.
    Commit receives an in-domain Private, and must finish custody before producing
    the existing issuer's authenticated acknowledgements. No receipt minted here.
    """
    def __init__(self,source,wr,commit,beside):
        self.source,self.wr,self.commit,self.beside=source,wr,commit,beside

    def __call__(self,request,route,emit):
        need(request['phase']=='T3' and request['access']==route.access
             and request['seed']==route.seed and request['release'],'request')
        x,groups,targets,m_mm=self.source(request,route)
        need(x.base.model==request['model'],'model')
        saved=[]
        result=consume(x,route,groups,targets,self.wr,m_mm,
                       lambda s,r: saved.append((s,r)))
        for seed,original in saved:
            self.beside(seed,original)
        return self.commit(request,route,result,emit)


def finish(api,private,*,pairs=None,winners=None):
    """Consume original CL168 per-pair rows + 2000-row series and saved original winner records.
    api exposes C, draws and step1a from projected. No fallback to summary tables or truth.
    """
    seeds=tuple(api.C.SEEDS)
    sheets=[v.summary for v in private]
    seen=[v.main.base.seed for v in private]
    need(len(set(seen))==len(seen) and all(s in seeds for s in seen),'seeds')
    if set(seen)!=set(seeds) or pairs is None or winners is None:
        return w11_j.combine(seeds,sheets)
    by={v.main.base.seed:v for v in private}
    first=by[seeds[0]].main.base
    ids=tuple(w.name for w in first.windows)
    roster=tuple((w.pos,w.name,w.slots,w.outside) for w in first.windows)
    M=first.draws
    led={}; n2={}
    need(len(ids)==M.shape[1] and M.shape[0]==api.C.TOTAL_ROWS,'matrix')
    for s in seeds:
        part=by[s]
        b=part.main.base
        need(part.summary['seed']==s and b.model==first.model and
             equal(tuple((w.pos,w.name,w.slots,w.outside) for w in b.windows),roster),'cohort')
        need(b.draws is M or np.array_equal(b.draws,M),'matrix')
        need(part.main.ledger['label']==str(s) and set(part.n2)=={(s,0),(s,1)},'targets')
        led[s]=part.main.ledger
        n2.update(part.n2)
    expected=tuple(api.C.PAIRS)
    if set(expected)-set(pairs) or set(seeds)-set(winners):
        return w11_j.combine(seeds,sheets)
    need(set(pairs)==set(expected) and set(winners)==set(seeds),'join_scope')
    for key in expected:
        raw=pairs[key]['cl168']
        need('rows' in raw and 'series' in raw and
             tuple(row['scenario_id'] for row in raw['rows'])==ids,'pair_inputs')
        need(all(len(raw['series'][d][k])==api.C.PREFIX_ROWS
                 for d in ('st','ts') for k in ('transfer','Hbar')),'prefix')
    # Keep the actual Step 1a precedence, including missing/malformed winner records.
    outcome=api.step1a.step1a(ids,seeds,led,n2,pairs,api.draws.Draws(M),len(M),len(ids),winners)
    return w11_j.combine(seeds,sheets,step_return=outcome)
