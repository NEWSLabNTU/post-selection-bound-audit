"""PC integration candidate only. No issuer, counter, persistence, host or evaluation.
Parent prebinds an exclusive use and chooses integrated OR standalone before opening.
No old timing ticket, no re-entry, no result-based admission. run_bucket is unmodified.
"""
from dataclasses import dataclass
from time import monotonic_ns,process_time_ns
from os import getpid

BUCKETS='3a01e7adbecc5a8c753ace14512959ac2c7e3961b17031257979bc794f69befe'
READER='72f6f224b60db23b4ae3908709de943481d2dd1af468cf8b4a0e4e335bce0dda'
P0=(1,'P0',0,0)

def need(x):
    if not x:raise ValueError('S5 first bucket mismatch')

@dataclass(frozen=True)
class Claim:
    # Only current commitments. Mutually exclusive K6/T1 alternatives share a
    # single envelope counted once upstream. Retired commitments have no entry.
    name:str
    cap:int
    # Tuple of (unique verified anonymous process or shared object identity, bytes).
    # Only non-reclaimable bytes reflected in this same available-memory snapshot.
    resident:tuple=()

def headroom(available,claims):
    """Bytes after all remaining commitments, including each proposed worker once.
    Caller applies the current host/cgroup minimum, no old fixed subtraction.
    """
    need(type(available) is int and available>=0)
    names=set()
    used=set()
    left=available
    pending={}
    for c in claims:
        need(c.name and c.name not in names and type(c.cap) is int and c.cap>0)
        names.add(c.name)
        seen=0
        for ident,size in c.resident:
            need(ident and ident not in used and type(size) is int and size>=0)
            used.add(ident)
            seen+=size
        pending[c.name]=max(0,c.cap-seen)
        left-=pending[c.name]
    return left,pending

@dataclass(frozen=True)
class Limits:
    # Parent must bind one method, limit function, group list, code, inputs,
    # grant, use record, CPU and process identity to this immutable context.
    context:str
    mode:str
    start_ns:int
    max_group_ns:int
    worker_bytes:int

@dataclass(frozen=True)
class Stage:
    context:str
    pid:int
    first_pin:str
    total_ns:int
    group_ns:int
    cpu_ns:int
    peak_bytes:int
    seeds:int=3
    views:int=6

class Hold(RuntimeError):
    """The use is spent. No next group or new attempt."""

def first(engine,buckets,bound,limits,peak_bytes,checkpoint):
    """Call after admission, source verification and the one exclusive registration.
    checkpoint appends the administrative stage to the existing receipt and fsyncs.
    For integrated mode the authenticated parent checks a fresh snapshot including
    this live worker, commits a unique continue/stop decision and immediately replies
    (context, pid, first_pin, room_bytes, priority_and_other_limits_ok).
    The parent receives no outcomes. No additional registration during handoff.
    """
    from retained107.binding5 import Group
    s=bound.series
    mode=limits.mode
    need(mode in ('integrated','standalone') and limits.context and limits.worker_bytes>0)
    need(0<limits.start_ns<=monotonic_ns() and limits.max_group_ns>0)
    block=buckets.partition(engine)[1]
    need(block[0]==P0 and len(block)==12 and not s.results and not s.base and not s.failed)
    need(bound.host.scope=='E9' and tuple(s.dbs)==engine.SEEDS)
    pid=getpid()
    called=[]
    policy={}
    def after_zero():
        now=monotonic_ns()
        row=s.results[P0]
        need(row['views']==6 and tuple(row['retained'])==engine.SEEDS)
        need(s.base['draw']==1 and row['passing']==s.base['passing'])
        for seed in engine.SEEDS:
            for view in engine.VIEWS:
                obj=s.base[seed,view]
                need(obj.identity[:3]==(seed,view,1))
                policy[seed,view]=obj
        stage=Stage(limits.context,pid,first_pin,now-limits.start_ns,now-start,
                    process_time_ns()-cpu,peak_bytes())
        need(type(stage.peak_bytes) is int and stage.peak_bytes>0)
        ack=checkpoint(stage)
        need(ack[:3]==(limits.context,pid,first_pin) and len(ack)==5)
        if mode=='standalone':
            need(ack[4] is False)
            return
        if (stage.group_ns>limits.max_group_ns
            or stage.peak_bytes>limits.worker_bytes or type(ack[3]) is not int
            or ack[3]<0 or ack[4] is not True):
            raise Hold('P0 retained, continuation closed')
        need(s.results[P0] is row and getpid()==pid)
    def make(g):
        need(pid==getpid() and g==block[len(called)] and tuple(s.results)==tuple(called))
        if len(called)==1:
            after_zero()
        if called:
            need(len(policy)==6 and all(s.base[k] is val for k,val in policy.items()))
        p=dict(engine.SPEC,group=list(g))
        sha=s.main.identity(p)
        cfg=dict(bound.fixed,plant=p,scientific_approval=sha,positive_control=sha)
        pin=s.main.identity(cfg)
        if not called:need(pin==first_pin)
        called.append(g)
        return Group(bound,g,pin),cfg
    plan=dict(engine.SPEC,group=list(P0))
    digest=s.main.identity(plan)
    first_pin=s.main.identity(dict(bound.fixed,plant=plan,scientific_approval=digest,positive_control=digest))
    start,cpu=monotonic_ns(),process_time_ns()
    if mode=='standalone':
        # No bucket packet. Exact P0, internal data stay restricted and cannot be resumed.
        f,cfg=make(P0)
        g,row=s.next(f,cfg)
        need(g==P0 and f.seen==list(engine.SEEDS) and len(f.targets)==3 and all(not t.y for t in f.targets.values()))
        after_zero()
        return None
    packet=buckets.run_bucket(engine,s,1,make)
    need(tuple(called)==block and packet[1][P0] is s.results[P0])
    return packet
