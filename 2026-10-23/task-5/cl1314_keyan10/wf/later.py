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
    if unavailable is not None:
        need(type(unavailable) is str and unavailable.strip() and (winners is None or target is None))
        return dict(status='unavailable',reason=unavailable)
    need(winners is not None and target is not None)
    src=Counter();dst=Counter();choice={};keys={}
    known=set(ids)
    errors=Counter({k:0 for k in CASES})
    for sid,w in winners:
        src[sid]+=1
        if sid not in known:errors['misbound']+=1
        if src[sid]==1:choice[sid]=w
    for sid,grid in target:
        dst[sid]+=1
        if sid not in known:errors['misbound']+=1
        if dst[sid]!=1:continue
        grid=tuple(grid)
        if len(set(grid))!=len(grid):errors['duplicate']+=1
        if sid in known:
            ref=tuple(expected[sid])
            if set(ref)-set(grid):errors['missing_key']+=1
            if set(grid)-set(ref) or (set(ref)==set(grid) and grid!=ref):errors['misbound']+=1
            keys[sid]=set(grid)
    errors['duplicate']+=sum(n-1 for counts in (src,dst) for n in counts.values())
    denom=0;bad=Counter({k:0 for k in CASES})
    for sid in ids:
        if not src[sid] or not dst[sid]:errors['missing_record']+=1
        if src[sid]!=1 or choice[sid] is None:continue
        denom+=1
        w=choice[sid]
        if w not in expected[sid] or w[0]!=2:bad['misbound']+=1
        elif not dst[sid]:bad['missing_record']+=1
        elif dst[sid]!=1:bad['duplicate']+=1
        elif w not in keys[sid]:bad['missing_key']+=1
    status='stop' if any(errors.values()) or any(bad.values()) else 'matched'
    return dict(status=status,structural=dict(errors),winner=dict(bad),denominator=denom)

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
            r[mm][t]=row.get('R',{}).get('point')
            if mm==10:need('S' not in row)
            if not matched:
                need(all(row.get(k) is None for k in ('T','Tprime','S','Sprime')))
            if mm==100:
                for k in ('S','Sprime'):
                    normalized[t,k]=(row.get(k) or {}).get('interval')
    return m.aux.decide(raw,passed,search,zero_v,r[10],r[100],normalized)
def third(m,seed,support,second,third_receipt,proof):
    need(proof.seed_own_six_no_repeat(seed,second,third_receipt) is True)
    return m.aux.curve(seed,support,second,third_receipt)
