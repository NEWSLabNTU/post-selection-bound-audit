"""T3 aggregation only. The existing pairing and step1a implementations own their calculations."""
from math import fsum
from shared_j import T3, avg, cells, confirm, equal, finite, need, ranks, role, row, search, summary, three


def _swap_id(w,choice):
    if choice is None:
        return None
    return str(w.slots.index(choice[1])+1)+'|'+str(choice[2])


def _n2(b,route,g,j,paired):
    """Verify previously paired CL168 columns against this consumption. Never use T1 J0 for D'."""
    need(len(paired)==len(b.windows),'pair_count')
    inputs=[]
    for ix,(w,out) in enumerate(zip(b.windows,paired)):
        names=(('S0',),)+tuple(('D',s) for s in w.slots)+tuple(
            ('R',s,o) for s in w.slots for o in w.outside)
        v=cells(w,g.product,g.rows[ix],names,route.full[ix][2][j][1])
        swaps=names[1+len(w.slots):]
        d={key:v[0]-x for key,x in zip(swaps,v[1+len(w.slots):])}
        h=max(0.,max(d.values(),default=0.))
        # Swaps are already in slot order. Compare incoming IDs as UTF-8, not column indices.
        winner=min((k for k in d if d[k]==h),key=lambda k:(w.slots.index(k[1]),str(k[2]).encode('utf-8'))) if h>0 else None
        gain=d[w.winner] if w.winner is not None else 0.
        same=int(w.winner is not None and w.winner==winner)
        expected=dict(scenario_id=w.name,L_w=len(w.outside),J0_s=w.native,J0_t=v[0],
                      absdJ0=abs(w.native-v[0]),H_s=w.h,H_t=h,g_st=gain,g_ss=w.h,g_tt=h,
                      a_s=_swap_id(w,w.winner),a_t=_swap_id(w,winner),same_a=same,
                      both_abstain=int(bool(w.outside) and w.winner is None and winner is None))
        need(all(k in out and out[k]==val and not isinstance(out[k],bool)
                 for k,val in expected.items()),'pair')
        rho=out['rho_D']
        need(rho is None or (bool(w.outside) and finite(rho)),'rho_D')
        inputs.append((w.h,h,gain,abs(w.native-v[0]),same,rho,bool(w.outside)))
    src,dst,transfer,native,same,rho,mask=map(list,zip(*inputs))
    usable=[i for i,f in enumerate(mask) if f]
    defined=[v is not None for v in rho]
    return dict(R=summary(transfer,b.draws,base=dst),absdJ0=summary(native,b.draws),
                Hprime_over_H=dict(point=fsum(dst)/fsum(src) if fsum(src) else None),
                between=dict(n=len(usable),point=ranks([src[i] for i in usable],[dst[i] for i in usable])),
                within=summary([v if v is not None else 0 for v in rho],b.draws,mask=defined),
                excluded=summary([int(not d) for d in defined],b.draws,mask=mask,count=True),
                same=summary(same,b.draws,mask=mask))


def subset(b,route,consumed,pair_rows,beside):
    """Join one W10 Routed to its four consumed products and CL168 rows per N2 Product.
    pair_rows contains only (Product, rows) pairs for the two original epsilons.
    """
    need(route.seed==b.seed==route.main.seed and route.main.source==b.source and
         route.main.complete is True and route.main.usable is True,'source')
    need(tuple(r.scenario for r in route.main.rows)==tuple(w.name for w in b.windows) and
         equal(tuple((p,n) for p,n,_ in route.full),tuple((w.pos,w.name) for w in b.windows)),'original_order')
    named=tuple(p for p,_ in route.full[0][2])
    need(all(equal(tuple(p for p,_ in slots),named) for _,_,slots in route.full),'lane')
    confirm(b,route.access,named,consumed,'T3')
    need(equal(tuple(p for p,_ in pair_rows),named[2:]),'epsilon')
    rows={}
    for j,g in enumerate(consumed):
        if j<2:
            metrics,refs=search(b,g,tuple(r[2][j][1] for r in route.full),route.heads)
        else:
            metrics=_n2(b,route,g,j,pair_rows[j-2][1])
        rows[role(g.product)]=row(*role(g.product),metrics)
    if refs:
        beside(b.seed,refs)
    return dict(seed=b.seed,phase='T3',rows=rows)


def _estimate(x):
    if x.get('status')=='integrity stop':
        return {'status':'integrity stop'}
    p,a=x['point'],x['A98']
    need((p is None or finite(p)) and (a is None or
         (len(a)==2 and all(map(finite,a)) and a[0]<=a[1])),'component')
    return dict(point=p,A98=a)


def combine(seeds,sheets,*,step_return=None):
    """Use the original step1a(res, comp_rows, integ) return in memory. Project only named fields.

    step_return must be from the same previously bound batch. No reconstruction of
    T, S, Tprime, Sprime or their bands from transferred point values.
    """
    got={}
    for sheet in sheets:
        s=sheet['seed']
        need(s not in got and sheet['phase']=='T3' and tuple(sheet['rows'])==T3,'sheet')
        need(all((v['method'],v['index'])==k for k,v in sheet['rows'].items()),'sheet_role')
        got[s]=sheet['rows']
    out=dict(means=three(seeds,got,T3),targets={},step='pending',interpretations=False)
    if step_return is None:
        return out
    res,_,integ=step_return
    need(set(res['targets'])==set(map(str,seeds)),'step_seeds')
    stops={(str(x['target']),str(x['epsilon'])) for x in integ['integrity_stop']}
    need(all(s in set(map(str,seeds)) and e in ('0.01','0.1') for s,e in stops),'stop_key')
    implicated=integ['original_implicated']
    need(type(implicated) is bool,'implicated')
    if implicated:
        return dict(step='original_integrity_hold',interpretations=False,targets={},means={})
    out['step']='item10_incomplete' if stops else 'received'
    if stops:
        for k in T3[2:]:
            out['means'][k]['point']=None
    for s,groups in got.items():
        r=res['targets'][str(s)]
        need(r['archive_only'] is False,'archive')
        if r.get('suppressed_small_cell'):
            out['targets'][s]=dict(suppressed_small_cell=True,units=r['units'])
            continue
        ordinary=r['ordinary']
        t=_estimate(ordinary['T'])
        if t['point'] is not None:
            need(all('Q_'+str(src) in ordinary and ordinary['Q_'+str(src)]['point'] is not None
                     and res['targets'][str(src)]['archive_only'] is False
                     for src in seeds if src!=s),'two_sources')
        result={'T':t}
        for k in T3[2:]:
            eps=groups[k]['metres']
            v=r['eps'][eps]
            measured=groups[k]['metrics']
            need(v['R']['point']==measured['R']['point'] and
                 v['Hprime_over_H']==measured['Hprime_over_H']['point'],'step_alignment')
            fields=('Tprime','Sprime')+(('S',) if eps=='0.1' else ())
            x={name:_estimate(v[name]) for name in fields}
            stop=(str(s),eps) in stops
            need(all((x[n].get('status')=='integrity stop')==stop
                     for n in ('Tprime','Sprime')),'integrity')
            if not stop:
                if x['Tprime']['point'] is not None:
                    need(all("Q'_"+str(src) in v and v["Q'_"+str(src)]['point'] is not None
                             and res['targets'][str(src)]['archive_only'] is False
                             for src in seeds if src!=s),'two_perturbed_sources')
                if x['Tprime']['point'] in (None,1) or v['R']['point'] is None:
                    need(x['Sprime']['point'] is None,'Sprime')
            if eps=='0.1' and (t['point'] in (None,1) or v['R']['point'] is None):
                need(x['S']['point'] is None,'S')
            result[eps]=x
        out['targets'][s]=result
    return out
