"""T1 scalar keys at the already admitted in-memory seam only.

No reader or receipt. Accept a minimum field view, plus the original ledger
from projected.ledger. The caller owns authorization, verified membership and
the existing U32 references. Do not rebuild from released tables.
"""
from typing import NamedTuple
import index10 as ix
from shared_j import equal, finite, need
import members_k


class Bound(NamedTuple):
    x: members_k.Inputs
    winners: tuple
    cohort: tuple


def _saved_winner(api,s,row,actions,slots,outside):
    sid=row['id']
    need('winner' in row and 'abstain' in row,'missing_choice')
    recorded=row['winner']
    # Verify an explicit choice, never replace a missing or non-maximal choice.
    win,count=api.step1a.original_winner(actions)
    info=dict(seed=s,ledger='original',scenario_id=sid)
    if recorded is None:
        need(row['abstain'] is True and win is None,'false_abstention')
        return dict(info,kind='abstain')
    need(row['abstain'] is False and type(recorded) is list and len(recorded)==2 and
         all(type(i) is int for i in recorded) and win is not None and
         recorded==[win[1],win[4]],'source_winner')
    i,j=recorded
    need(1<=i<=len(slots) and 0<=j<len(outside) and
         (win[2],win[3])==(str(slots[i-1]),str(outside[j])),'source_ids')
    return dict(info,kind='swap',a_type=2,o_slot=i,i_index=j,o_id=win[2],
                i_id=win[3],positive_ties=count)


def attach(api,p,ledger,source,originals,M,refs,assignment):
    """p contains the already verified seed fields and approved scalar scene keys.
    ledger is the in-memory original K31 projection of those same scenes.
    """
    seed=p['seed']
    need(p['model']=='DenseTNT' and type(seed) is int and seed in api.C.SEEDS and
         p['gate']['pass'] is True and ledger['label']==str(seed),'main')
    census=tuple((sid,keep) for sid,keep in p['census'])
    need(all(type(keep) is bool for _,keep in census) and
         len(set(sid for sid,_ in census))==len(census),'census')
    ids=[sid for sid,keep in census if keep]
    rows=p['scenes']
    need(ids==[row['id'] for row in rows] and ids==list(ledger['windows']) and
         p['ordered_ids_sha256']==api.C.ids_digest(ids),'final_order')
    boot=p['bootstrap']
    need(boot['seed']==api.C.MATRIX_SEED and boot['shape']==list(M.shape)
         and M.shape==(api.C.TOTAL_ROWS,len(ids)) and M.dtype.kind in 'iu'
         and boot['sha']==api.draws.matrix_digest(M),'matrix')
    need(bool(p['binding']) and bool(p['fold_sha']),'binding')
    windows=[]; winners=[]; common=[]
    used=0
    for sid,keep in census:
        if not keep:
            windows.append(ix.Window(sid,False,0,(),(),(),None))
            continue
        row=rows[len(winners)]
        full=tuple(row['slots'])
        slots=full[1:]
        outside=tuple(row['outside'])
        need(full and len(slots)<=31 and (not outside or len(slots)==31)
             and len(set(full+outside))==len(full)+len(outside),'roster')
        L=len(outside)
        menu=(('S0',),)+tuple(('D',o) for o in slots)+tuple(
            ('R',o,a) for o in slots for a in outside)
        # The original view has O after S0/D/R. Only compare the retained projection.
        acts=ledger['actions'][sid]
        need(len(acts)==len(menu),'original_width')
        for (kind,i,old,new,j,ade,_),key in zip(acts,menu):
            fields=((0,-1,'','',-1) if key[0]=='S0' else
                    (1,slots.index(key[1])+1,str(key[1]),'',-1) if key[0]=='D' else
                    (2,slots.index(key[1])+1,str(key[1]),str(key[2]),outside.index(key[2])))
            need(equal((kind,i,old,new,j),fields) and finite(ade) and ade>=0,'physical')
        winners.append(_saved_winner(api,seed,row,acts,slots,outside))
        ref=None
        if L>=32:
            need(used<len(originals) and originals[used].locator.window==sid,'original_u32')
            ref=originals[used].locator
            used+=1
        windows.append(ix.Window(sid,True,L,slots,outside,menu,ref))
        common.append((sid,row['index'],row['fold'],full,outside))
    need(used==len(originals),'extra_u32')
    x=members_k.inputs(seed,source,windows,originals,ledger,M,refs,assignment)
    return Bound(x,tuple(winners),(p['binding'],p['fold_sha'],census,tuple(common)))


def directed_inputs(api,batch,*,retained=None,first_pair=None,m_mm=None):
    """One of two explicit inputs: held originals, or an independently permitted
    first CL168 call over the saved T1 keys/scalars. No implicit regeneration.
    The second input is the original already K31-bound wrapper module.
    """
    need((retained is None)!=(first_pair is None),'pair_source')
    by={b.x.base.seed:b for b in batch}
    need(len(batch)==len(by)==3 and set(by)==set(api.C.SEEDS),'seed_set')
    ref=by[api.C.SEEDS[0]]
    ids=tuple(w.name for w in ref.x.base.windows)
    M=ref.x.base.draws
    for b in batch:
        need(b.cohort==ref.cohort and
             (b.x.base.draws is M or api.draws.matrix_digest(b.x.base.draws)==api.draws.matrix_digest(M)),
             'pair_cohort')
    winners={s:by[s].winners for s in api.C.SEEDS}
    if retained is not None:
        return retained,winners
    need(first_pair is api.WR and first_pair.K==31 and finite(m_mm),'pair_kernel')
    pairs={}
    for a,b in api.C.PAIRS:
        got=first_pair.cl168_run(by[a].x.ledger,by[b].x.ledger,m_mm,ids,M[:api.C.PREFIX_ROWS])
        # Do not carry any unrelated analysis or action-array payload to Step 1a.
        pairs[a,b]=dict(cl168=dict(series=got['series'],rows=[
            dict(scenario_id=r['scenario_id'],g_st=r['g_st'],g_ts=r['g_ts']) for r in got['rows']]))
    return pairs,winners
