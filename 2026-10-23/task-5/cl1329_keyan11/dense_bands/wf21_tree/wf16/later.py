"""WF reads 2 and 3, aggregate routing only. Never starts a worker.
Use in the original restricted parent. Jobs that stop cannot publish a
completion marker. Only independently certified unaffected cells survive.
"""
from collections import Counter
from math import isfinite
from .item7 import need, SEEDS
CASES=('missing_record','missing_key','duplicate','misbound')
LEVELS=(10,100)
class Stop(Exception):pass

def join_counts(ids,winners,expected,target,unavailable):
    """Per source x target x amplitude. The caller authenticates the original
    full records and winner provenance BEFORE key projection. No dict coercion
    of raw duplicates. None is the recorded abstention only in a present row.
    """
    need(len(ids)==len(set(ids))==5858)
    source_missing=winners is None
    target_missing=target is None
    absent=source_missing or target_missing
    if absent:need(type(unavailable) is str and unavailable.strip())
    else:need(unavailable is None)
    known=set(ids)
    need(known==set(expected))
    errors=Counter({k:0 for k in CASES})
    bad=Counter({k:0 for k in CASES})
    src={};dst={}
    if not source_missing:
        for sid,w in winners:
            if sid not in known:errors['misbound']+=1
            src.setdefault(sid,[]).append(w)
    if not target_missing:
        for sid,grid in target:
            if sid not in known:errors['misbound']+=1
            dst.setdefault(sid,[]).append(tuple(grid))
    denom=0
    for sid in ids:
        ref=tuple(expected[sid])
        need(len(ref)==len(set(ref)))
        a=src.get(sid,[])
        b=dst.get(sid,[])
        if not source_missing and not a:errors['missing_record']+=1
        if not target_missing and not b:errors['missing_record']+=1
        errors['duplicate']+=max(len(a)-1,0)+max(len(b)-1,0)
        for grid in b:
            hits=Counter(grid)
            errors['duplicate']+=sum(x-1 for x in hits.values())
            errors['missing_key']+=len(set(ref)-set(hits))
            if set(hits)-set(ref) or (len(grid)==len(ref) and set(grid)==set(ref) and grid!=ref):
                errors['misbound']+=1
        acted=[w for w in a if w is not None]
        if not acted:continue
        denom+=1
        duplicate=len(a)>1 or len(b)>1 or any(grid.count(w)>1 for grid in b for w in acted)
        if duplicate:bad['duplicate']+=1
        if any(w not in ref or w[0]!=2 for w in acted):bad['misbound']+=1
        if target_missing:continue
        if not b:bad['missing_record']+=1
        elif duplicate:continue
        elif any(w not in b[0] for w in acted):bad['missing_key']+=1
    status='stop' if any(errors.values()) or any(bad.values()) else ('unavailable' if absent else 'matched')
    return dict(status=status,reason=unavailable,structural=dict(errors),winner=dict(bad),
                source_missing=source_missing,target_missing=target_missing,
                denominator=None if source_missing else denom)

def retain_T(m,ordinary,seed,idx,eps):
    # Recompute from verified original scalar transfers, never a band or a ratio of endpoints.
    import numpy as np
    x,y,H=ordinary.original_components(seed)
    n=len(H)
    need(n==idx.shape[1]==len(x)==len(y))
    a,b,h=m.secondary.means(np.column_stack((x,y,H)),idx,eps)
    incoming=[m.secondary.ratio(v,h) for v in (a,b)]
    prefix=ordinary.verified_prefix(seed)
    need(len(prefix)==2)
    for stream,base in zip(incoming,prefix):
        need(np.shape(base)==(2000,) and np.allclose(stream[1:2001],base,rtol=0,atol=eps,equal_nan=True))
    return m.secondary.band((incoming[0]+incoming[1])/2,n)

def route(m,ordinary,seed,idx,eps,summary,joins,keeper):
    # Call on retained records after source authentication and before decide().
    need(seed in SEEDS and set(summary)==set(m.aux.SECOND))
    for mm in LEVELS:
        rows=[joins[s,seed,mm] for s in SEEDS if s!=seed]
        if any(x['status']=='stop' for x in rows):
            dependencies,source_fault=keeper.private.trace_all_fault_dependencies(joins)
            keeper.stop(dependencies,source_fault)
        need(len({x['target_missing'] for x in rows})==1)
        target_missing=rows[0]['target_missing']
        source_missing=any(x['source_missing'] for x in rows)
        z=summary['N2',mm]
        need(target_missing==('unavailable' in z))
        if target_missing and not source_missing:
            # Only an absent perturbed target. The original grid and both incoming winners still exist.
            need('T' not in z)
            z['T']=retain_T(m,ordinary,seed,idx,eps)
    return summary

class Preserved:
    """Values indexed by dependency tokens assigned by the frozen projection,
    not by an untrusted payload. No free-form serialization or partial release.
    """
    def __init__(self,private):
        self.private=private
        self.saved={}
        self.stopped=False
    def keep(self,key,cell):
        need(not self.stopped and key not in self.saved)
        deps=self.private.frozen_dependencies(key)
        need(type(deps) is frozenset and deps)
        # Site projection performs suppression before writing; immutable handle only.
        handle=self.private.suppress_then_retain(key,cell)
        need(self.private.readback_matches(key,handle) is True)
        self.saved[key]=deps,handle
    def stop(self,faults,source_fault):
        need(not self.stopped and faults and type(source_fault) is bool)
        self.stopped=True
        # On uncertain attribution withhold the cell. No new read or inferred zero.
        allowed={key:handle for key,(deps,handle) in self.saved.items()
                 if deps.isdisjoint(faults) and self.private.independent_clear(key,handle,faults) is True}
        need(self.private.lock_partial_and_unissued(allowed,faults,source_fault,
            '第 10 项不完整、不作判读') is True)
        raise Stop('incomplete, no retest interpretation')

def finalize_second(m,raw,passed,zero_v,reductions,joins,proof):
    need(set(reductions)==set(SEEDS))
    need(all(set(q)==set(m.aux.SECOND) for q in reductions.values()))
    need(set(joins)=={(s,t,mm) for t in SEEDS for s in SEEDS if s!=t for mm in LEVELS})
    need(all(x['status'] in ('matched','unavailable') for x in joins.values()))
    need(proof.same_support_exits_and_independent_reductions(reductions,joins) is True)
    search={};r={10:{},100:{}};normalized={}
    for t in SEEDS:
        if not passed[t]:continue
        for key in m.aux.SEARCH:
            cell=reductions[t][key,100]
            search[t,key]=cell.get('rho',{}).get('interval')
        for mm in LEVELS:
            row=reductions[t]['N2',mm]
            matched=all(joins[s,t,mm]['status']=='matched' for s in SEEDS if s!=t)
            r[mm][t]=(row.get('R') or {}).get('point')
            if mm==10:need('S' not in row)
            if not matched:
                need(row.get('Tprime') is None and row.get('Sprime') is None)
                incoming=[joins[s,t,mm] for s in SEEDS if s!=t]
                if any(g['source_missing'] for g in incoming):
                    need(row.get('T') is None and row.get('S') is None)
                else:
                    need(all(g['target_missing'] for g in incoming) and row.get('T') is not None)
                    need(row.get('R') is None and row.get('S') is None)
            if mm==100:
                for k in ('S','Sprime'):
                    normalized[t,k]=(row.get(k) or {}).get('interval')
    return m.aux.decide(raw,passed,search,zero_v,r[10],r[100],normalized)
def third(m,seed,support,second,third_receipt,proof):
    need(proof.seed_own_six_no_repeat(seed,second,third_receipt) is True)
    return m.aux.curve(seed,support,second,third_receipt)
