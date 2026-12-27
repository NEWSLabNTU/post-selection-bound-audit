"""PC-only HP07-a04 accounting adapter. No persistence, activation authority or host IO.
Use the existing counter, not a second copy of it. Before admission the source
receipt can only commit to grant, plan, holders and existing reviewed files.
The later attested admission links back to that receipt. Its digest cannot be
taken as part of the earlier receipt. Never receive paths or file-level events.
"""
import csv, io, hashlib, re
from typing import NamedTuple

RUN='HP07-a04'
GRANT='694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6'
MANIFEST='448e30a1b78857dbdeba5d935ee2d53c710c8b35967136b9925e0a0070031b5a'
PLAN='3d3ce464775b7bee378d3aa7ac4b241452411aad9d5feed42f421bd66751e848'

def need(v):
    if not v: raise ValueError('HP07 LOCK')

def digest(h):
    need(type(h) is str and re.fullmatch('[a-f0-9]{64}',h) and int(h,16))
    return h

def obligations(plan):
    need(type(plan) is bytes and hashlib.sha256(plan).hexdigest()==PLAN)
    rows=tuple(csv.DictReader(io.StringIO(plan.decode('utf-8-sig')),delimiter='\t'))
    need(len(rows)==len(set(r['item'] for r in rows))==18)
    need(all(r['run']==RUN and r['state']=='NOT_SPENT' for r in rows))
    need(all(r['phase']=='H' for r in rows[:15]) and sum(int(r['members']) for r in rows[:15])==24104)
    need([r['item'] for r in rows[15:]]==['weight_2026100'+s for s in '678'])
    need(all(r['phase']=='pair' and r['members']=='1' for r in rows[15:]))
    return tuple((r['item'],r['phase'],r['historical_bindings'],int(r['members'])) for r in rows)

class Pre(NamedTuple):
    run:str
    grant:str
    manifest:str
    original_holder:str
    combo_holder:str
    pc:str
    plan:bytes
    plan_sha:str
    activation:int
    pc_prelog:str
    admission_sha256:object
    authenticated:bool

def initial(plan,counter):
    """For compose and bind only. Counter receipt covers the original prefix P.
    Its entries must come from the attested original, never from this checker.
    Compare times on the time base used by the original outer envelope.
    """
    lines=obligations(plan)
    need(counter.authenticated is True and counter.run==RUN and counter.grant==GRANT)
    need(counter.manifest==MANIFEST and not getattr(counter,'admission_sha256',None))
    digest(counter.sha256)
    need(counter.plan_sha==PLAN and tuple(counter.entries)==lines)
    holders=counter.original_holder,counter.combo_holder,counter.pc
    need(len(set(holders))==3 and all(type(x) is str and x.strip() for x in holders))
    need(type(counter.activation) is int and counter.activation>0)
    return Pre(RUN,GRANT,MANIFEST,*holders,plan,PLAN,counter.activation,counter.sha256,None,counter.authenticated)

def link(plan,counter,continuation):
    """For project and disposition only. Never mutate the PC prefix.
    continuation is the actual authenticated PC receipt for the pair (P,A).
    The origin independently recomputes A in bind before launch.
    """
    pre=initial(plan,counter)
    need(continuation.authenticated is True and continuation.run==RUN and continuation.grant==GRANT)
    need(continuation.pc==pre.pc and continuation.pc_prelog==pre.pc_prelog)
    need(digest(continuation.admission_sha256)!=pre.pc_prelog)
    return pre._replace(admission_sha256=continuation.admission_sha256)

def reconcile(disposition,plan,counter,continuation,heldout,combination,outer,original_readback):
    lock=dict(run=RUN,retry=False,state='LOCK',technical_independence=False)
    try:
        pre=link(plan,counter,continuation)
        need(all(x.authenticated is True for x in
                 (heldout,combination,outer,original_readback)))
        need(heldout.original_domain is True and heldout.reopened is False)
        need(all(x is True for x in (heldout.cpu_receipts_bound,
                                      heldout.process_checked,heldout.lease_verified)))
        expected=obligations(plan)
        for source,rows in ((heldout,expected),(combination,[r for r in expected if r[0].startswith('combo_')])):
            need(set(source.tickets)=={r[0] for r in rows})
            for k,phase,bindings,n in rows:
                t=source.tickets[k]
                need(all(type(v) is int for v in (t.attempts,t.verified,t.closed)))
                need((t.attempts,t.verified,t.closed)==(1,n,n) and t.conflict is False)
        result=disposition(pre,heldout,combination,outer,original_readback)
        need(result['state']=='ACCOUNTED_ONLY' and result['retry'] is False)
        need(result['run']==RUN and result['technical_independence'] is False)
        need(digest(result['pending'])==outer.proof)
        return result
    except (ValueError,TypeError,KeyError,AttributeError,IndexError):return lock
