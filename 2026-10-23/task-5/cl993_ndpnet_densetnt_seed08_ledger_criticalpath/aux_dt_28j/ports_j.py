"""Field adapters for already verified, same-consumption in-memory objects, never paths.

Caller supplies results keyed by original Product and the original ledger/window
objects. Do not feed the W10 acknowledgment or the paper export to these functions.
"""
from shared_j import Base, Window, Consumed, T3, T4, equal, finite, need, role, symbol, draw_keys


def _named(w, action):
    # projected.Windows original (kind,slot,out,in,j,ade,gain); 1-based non-ego slots.
    k,i,old,new,j=action[:5]
    if k==0:
        need((i,old,new,j)==(-1,'','',-1),'s0')
        return ('S0',)
    need(k in (1,2) and 1<=i<=len(w.slots) and str(w.slots[i-1])==old,'outgoing')
    if k==1:
        need(j==-1 and new=='','delete')
        return ('D',w.slots[i-1])
    need(0<=j<len(w.outside) and str(w.outside[j])==new,'incoming')
    return ('R',w.slots[i-1],w.outside[j])


def from_main(model,seed,source,windows,originals,ledger,draws):
    """W10 windows have no ego. ledger is the original per-seed output of projected.ledger."""
    final=[(i,w) for i,w in enumerate(windows) if w.final]
    need(ledger['label']==str(seed) and tuple(ledger['windows'])==tuple(w.name for _,w in final),
         'ledger_order')
    rows=[]
    seen=0
    for i,w in final:
        v=ledger['windows'][w.name]
        need(w.L==v['L_w']==len(w.outside) and len(w.slots)==v['n_occ'],'counts')
        pos=v['best_swap']
        win=None
        if pos==-1:
            need(v['H_w_mm']==0,'false_abstention')
        else:
            actions=ledger['actions'][w.name]
            need(0<=pos<len(actions) and len(actions)==len(w.common),'winner_span')
            point=actions[pos]
            win=_named(w,point)
            need(win[0]=='R' and win==w.common[pos] and point[6]==v['H_w_mm']>0,'winner_binding')
        original=None
        if w.L>=32:
            need(seen<len(originals) and equal(originals[seen].locator,w.original),'u32')
            original=originals[seen]
            seen+=1
        rows.append(Window(i,w.name,w.slots,w.outside,v['J_S0_mm'],v['H_w_mm'],win,original))
    need(seen==len(originals),'u32_count')
    return Base(model,seed,source,tuple(rows),draws)


def translations(base,access,named,consumed):
    """consumed: ordered (Product, ((source_index,scene,((original_draw_key,ADE_mm),...)),...)).
    T3 uses the first two requested products. T4 uses only its separately named set.
    The group is bound here, then checked against the actual symbols at aggregation.
    """
    need(tuple(named) and equal(tuple(named),tuple(p for p,_ in consumed)),'product_list')
    result=[]
    for p,data in consumed:
        need(role(p) in T3[:2]+T4 and p.seed==base.seed and p.source==base.source
             and p.model==base.model and len(data)==len(base.windows),'translation')
        rows=[]
        for w,(i,key,v) in zip(base.windows,data):
            need(equal((i,key),(w.pos,w.name)),'scene')
            need(equal(tuple(k for k,x in v),tuple(draw_keys(w,p.method))),'draw_key')
            rows.append((i,key,tuple((symbol(w,p,k),ade) for k,ade in v)))
        result.append(Consumed(access,p,tuple(rows)))
    return tuple(result)


def from_n2(base,route,consumed):
    """consumed: (Product, step1a's n2[(seed,ei)]) for each of the two arms.
    The paired rows are already CL168's original->perturbed comparison.
    """
    need((route.seed,route.main.source)==(base.seed,base.source),'source')
    need(tuple(role(p) for p,x in consumed)==T3[2:],'n2_scope')
    packets=[]; pairs=[]
    for j,(p,pack) in enumerate(consumed):
        led=pack['ledger']
        need(led['label']==str(base.seed)+'/eps'+str(j) and
             equal(p,route.full[0][2][2+j][0]),'target')
        comparison=tuple(pack['rows'])
        need(tuple(z['scenario_id'] for z in comparison)==tuple(w.name for w in base.windows)
             and len(route.full)==len(base.windows),'paired_order')
        rows=[]
        for w,paired,(i,name,streams) in zip(base.windows,comparison,route.full):
            ref,vector=streams[2+j]
            need(equal((i,name,ref),(w.pos,w.name,p)),'consumed')
            entries=led['actions'][name]
            need(len(entries)==len(vector)==1+len(w.slots)*(1+len(w.outside)),'action_count')
            need(entries[0][0]==0 and paired['J0_t']==entries[0][5],'perturbed_origin')
            out=[]
            for a,token in zip(entries,vector):
                k=_named(w,a)
                need(equal(symbol(w,p,k),token) and finite(a[5]),'physical_key')
                out.append((token,a[5]))
            rows.append((i,name,tuple(out)))
        packets.append(Consumed(route.access,p,tuple(rows)))
        pairs.append((p,comparison))
    return tuple(packets),tuple(pairs)
