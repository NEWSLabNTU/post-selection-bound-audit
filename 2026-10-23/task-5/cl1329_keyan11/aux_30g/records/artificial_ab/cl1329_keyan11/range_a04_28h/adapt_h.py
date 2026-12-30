"""Purely fictional 28H structural adapters. No external reader, export or reducer."""
from dataclasses import dataclass, replace
from route_h import Scope, Proof, require, absent, exact, symbol, validate, choose
from history_d1 import Contract, Ref, Window, Menu, finite

@dataclass(frozen=True)
class AB:
    scenario_id: str
    window_id: str
    selected: tuple
    outside: tuple
    L_w: int
    legal: object
    replaceable: object
    complete: bool

@dataclass(frozen=True)
class NDP:
    window_id: str
    slots: tuple
    outside: tuple
    R: object
    S_eligible: object
    complete: bool

@dataclass(frozen=True)
class Dev:
    window_id: str
    recording_id: str
    vehicle_day: str
    pre_non_ego: int
    L_w: int
    selected: tuple
    outside: tuple
    legal: object
    complete: bool

@dataclass(frozen=True)
class Batch:
    scope: Scope
    contract: Contract
    windows: tuple
    rows: tuple
    # Independent scene -> window mapping, in original order. AB WOMD only.
    mapping: tuple=()

@dataclass(frozen=True)
class Intake:
    scope: Scope
    proof: Proof
    gaps: tuple
    # Internal only. Pass to the existing in-memory interface only after separate approval.
    inputs: object
    def select(self,offers):
        return choose(self.scope,self.proof,offers)

def ids(xs):
    return type(xs) is tuple and all(symbol(x) for x in xs) and len(set(xs))==len(xs)

def anchors(c,r,w):
    exact(w,Window)
    require((w.key,w.ego)==(r.key,r.ego),'history-order')
    require(type(w.others) is tuple and all(type(x) is tuple and len(x)==2 for x in w.others)
            and tuple(k for k,t in w.others)==r.roster,'history-pool')
    n=c.history_n
    require(type(w.seconds) is tuple and type(w.pose) is tuple and len(w.seconds)==len(w.pose)==n
            and all(finite(t) and t<=0 and abs(t-(i+1-n)*c.tick_s)<=1e-10 for i,t in enumerate(w.seconds))
            and w.seconds[-1]==0 and all(t<u for t,u in zip(w.seconds,w.seconds[1:])),'history-clock')
    require(all(p is None or type(p) is tuple and len(p)==3 and finite(p[0]) and finite(p[1])
                and (p[2] is None or finite(p[2])) for p in w.pose)
            and w.pose[-1] is not None and w.pose[-1][:2]==(0,0),'ego-mask')
    for _,track in w.others:
        require(type(track) is tuple and len(track)==n and any(p is not None for p in track)
                and all(p is None or type(p) is tuple and len(p)==2 and all(map(finite,p))
                        for p in track),'object-mask')
    require(w.anchor_mps is None or finite(w.anchor_mps) and w.anchor_mps>=0,'anchor-speed')

def menu(c,r,x,kind,mapped,proof):
    exact(x,kind)
    require(x.window_id==r.key,'menu-order')
    if kind is NDP:
        require(ids(x.slots) and x.slots.count(r.ego)==1,'ego-slot')
        selected=tuple(k for k in x.slots if k!=r.ego)
        legal=x.R
        flag=x.S_eligible
    else:
        if kind is AB:
            require((x.scenario_id,r.key)==mapped,'scenario')
            flag=x.replaceable
        else:
            require((x.recording_id,x.vehicle_day)==(r.recording,r.vehicle_day),'recording')
            require(type(x.pre_non_ego) is int and x.pre_non_ego==len(r.roster),'pre-count')
            flag=None
        require(type(x.outside) is tuple and type(x.L_w) is int and x.L_w==len(x.outside),'outside')
        selected=x.selected
        legal=x.legal
    require(ids(selected) and ids(x.outside) and ids(selected+x.outside)
            and set(selected+x.outside)==set(r.roster),'partition')
    require(type(x.complete) is bool and (legal is not None)==x.complete,'legal-proof')
    if legal is not None:
        require(type(legal) is tuple and all(type(a) is tuple and len(a)==2 and
                a[0] in selected and a[1] in x.outside for a in legal)
                and len(legal)==len(set(legal)),'legal-actions')
    if kind is AB or flag is not None:
        require(flag is (None if legal is None else bool(legal)),'eligibility')
    # An uncertified pool budget or boolean never makes a legal action.
    return Menu(r.key,c.domain,c.model,len(r.roster),selected,x.outside,
                legal if proof.legal_basis else None)

def adapt(target,proof,batch):
    validate(target)
    kind={('WOMD','AutoBot'):AB,('WOMD','NDPNet'):NDP,
          ('nuPlan_dev','AutoBot'):Dev}.get((target.domain,target.model))
    require(kind is not None,'adapter')
    gaps=absent(proof)
    if any(k in gaps for k in ('ordered','main_view','all_windows','full_pool','history_only')):
        return Intake(target,proof,gaps,None)
    exact(batch,Batch)
    validate(batch.scope)
    require(batch.scope==target,'scope')
    c=batch.contract
    exact(c,Contract)
    require((c.domain,c.model)==(target.domain,target.model),'cell')
    require(c.history_only is True,'history-only')
    require(type(c.history_n) is int and c.history_n>0 and finite(c.tick_s) and c.tick_s>0,'axis')
    if kind is Dev:require((c.history_n,c.tick_s)==(21,.1),'cl162')
    require(all(type(s) is tuple for s in (c.ordered,batch.windows,batch.rows,batch.mapping))
            and len(c.ordered)==len(batch.windows)==len(batch.rows)>0,'all-windows')
    for r in c.ordered:
        exact(r,Ref)
        require(symbol(r.ego) and ids(r.roster) and r.ego not in r.roster,'roster')
        if kind is Dev:require(symbol(r.recording) and symbol(r.vehicle_day),'coverage')
        else:require(r.recording is None and r.vehicle_day is None,'coverage')
    keys=tuple(r.key for r in c.ordered)
    require(ids(keys),'keys')
    if kind is AB:
        require(all(type(p) is tuple and len(p)==2 for p in batch.mapping)
                and ids(tuple(p[0] for p in batch.mapping))
                and tuple(p[1] for p in batch.mapping)==keys,'mapping')
    else:require(batch.mapping==(),'mapping')
    menus=[]
    for i,(r,w,x) in enumerate(zip(c.ordered,batch.windows,batch.rows)):
        anchors(c,r,w)
        require(proof.anchor_source or w.anchor_mps is None,'anchor-source')
        menus.append(menu(c,r,x,kind,batch.mapping[i] if kind is AB else None,proof))
    if any(m.legal is None for m in menus):
        proof=replace(proof,legal_basis=False)
    gaps=absent(proof)
    if any(w.anchor_mps is None for w in batch.windows):
        gaps+=('missing-speed',)
    return Intake(target,proof,gaps,(c,batch.windows,tuple(menus)))
