"""Optional original-operator adapter, no CLI. Use only with the existing
authenticated operator, fixed modules, clock and PC handoff. No site discovery.
No defaults for missing costs. Does not grant an attempt or create P or A.
"""
from hashlib import sha256

def require(x):
    if not x:
        raise ValueError('HP07 HOLD or LOCK if already issued')

def natural(x):
    require(type(x) is int and x>=0)
    return x

def positive(x):
    require(natural(x)>0)
    return x

def phases():
    """Payload estimates for incremental planning, not total resident peaks.
    Full package proxy and extras stay charged throughout as a conservative
    allowance. Release seed-specific payload only after real exit. Remaining
    pages (including allocator retention) belong in the residuals.
    """
    n,w,m=3139908,4817,41478758
    shared=3985589386+226057337+30433317
    ledger=n*(7233+64)
    h=w*5*30*2*8
    full=5*h
    cpu=17007168+(m//7233)*(728+480)
    reply=32*(w+1)
    menus=n*2*30*2*4
    rows={}
    def add(phase,i,live,**kw):
        terms=dict(shared=shared,ledgers=live*ledger,**kw)
        rows[phase+str(i)]=terms
    add('cache',0,0)
    for i in (1,2,3):
        # Only the parent decodes raw ledger shards. Child i starts afterwards.
        add('load',i,i,buffers=2*m,earlier=(i-1)*(cpu+h+reply))
    add('cpu',3,3,active=3*(cpu+h+reply))
    for i in (1,2,3):
        left=4-i
        prefix=(i-1)*full
        # All H children have finished CPU preflight. At most one model,
        # one pair of menus, no ledger reads. Waiting workers retain plans.
        add('weight',i,left,completed=prefix,h=left*h)
        add('pair',i,left,completed=prefix,waiting=(left-1)*h,current=full,
            menus=menus,policy=2*17007168)
        # During send the parent's new copy can coexist with the child's.
        add('send',i,left,completed=prefix,waiting=(left-1)*h,current=full,receiver=full)
    add('audit',3,0,paths=3*full)
    return rows

def capacity(net,extra,concurrent):
    """Per phase, use net bytes BEFORE HP and before still-to-arrive work.
    Do not subtract processes already reflected in MemAvailable a second time.
    extra is the supported inclusive residual above the payload estimate,
    including reserve and any COW, fragmentation or earlier retained memory.
    concurrent is the additional overlap actually scheduled in that phase.
    """
    parts=phases()
    require(set(net)==set(extra)==set(concurrent)==set(parts))
    spare={}
    for key,values in parts.items():
        spare[key]=positive(net[key])-positive(extra[key])-natural(concurrent[key])-sum(values.values())-1
        require(spare[key]>=0)
    return spare

def check_scope(assessment):
    require(assessment.authenticated is True)
    require(assessment.no_writable_shared_maps is True and assessment.alias_and_rename_control is True)
    require(assessment.exit_restricted is True and assessment.writer_guard_through_close is True)
    require(assessment.assigned=='HP07-a01' and assessment.order_resolved is True)
    require(assessment.uninterrupted is True)
    require(set(assessment.fd_room)==set(assessment.fd_peak)=={'outer','parent','6','7','8'})
    for key in assessment.fd_room:
        require(positive(assessment.fd_room[key])>=positive(assessment.fd_peak[key]))
    # Minimum path-chain and protocol counts, over an idle process baseline.
    require(assessment.fd_peak['parent']>=4+2+9 and assessment.fd_peak['outer']>=7)

def prepare(inputs,o,resources,activation,adapter,pc,plan,record,now_ns,assessment):
    """Original holder, before coordinator P. assessment is part of the
    existing authenticated quota, domain and scheduling evidence. Keys use
    bytes and FD counts. fd_room is unused slots after baseline open FDs.
    Authentication, pinning and the factual exclusion guarantee are external.
    """
    check_scope(assessment)
    for k in ('host','boot','uid','run','manifest','grant','quota_basis','domain_basis','runtime_basis'):
        require(getattr(record,k)==getattr(assessment,k))
    require(assessment.exclusion_basis==record.evidence['readonly_exclusion'])
    require(assessment.release_basis==record.evidence['mtr_accept_release'])
    require(record.run==assessment.assigned)
    require(positive(assessment.start_ns)<=positive(now_ns)<positive(assessment.end_ns))
    require(assessment.end_ns-now_ns>=positive(assessment.full_run_ns))
    spare=capacity(assessment.net,assessment.extra,assessment.concurrent)
    snapshot,margins=inputs.before_prefix(o,resources,activation,adapter,pc,plan,record,now_ns)
    # Do not replace the approved strict reservation by this planning view.
    # Operator quota must also account for the scheduled concurrent load.
    for phase in spare:
        require(snapshot['quota']['memory_headroom']<=assessment.net[phase]-assessment.concurrent[phase])
    return snapshot,margins,spare

def continue_once(inputs,observer,o,activation,adapter,initial,verified,archive,
                  exchange,snapshot,assessment,now_ns):
    """Original holder after the sole authenticated P. Call once under the
    coordinator's durable original lock. Exceptions leave that lock closed.
    Revalidate the uninterrupted slot before and at the sole P,A exchange.
    """
    def current():
        t=positive(now_ns())
        check_scope(assessment)
        require(assessment.assigned==verified.run==o.RUN)
        for phase in capacity(assessment.net,assessment.extra,assessment.concurrent):
            require(snapshot['quota']['memory_headroom']<=assessment.net[phase]-assessment.concurrent[phase])
        for k in ('host','boot','uid','manifest','grant','quota_basis','domain_basis','runtime_basis'):
            require(getattr(assessment,k)==snapshot[k])
        require(assessment.release_basis==verified.evidence['mtr_accept_release'])
        require(assessment.exclusion_basis==verified.evidence['readonly_exclusion'])
        require(assessment.start_ns<=t and t+positive(assessment.full_run_ns)<=assessment.end_ns)
        inputs.compare_before_entry(o,snapshot,initial,verified,t)
    current()
    require(sha256(archive).hexdigest()==o.BUNDLE)
    def continuation(p,a):
        current()
        receipt=exchange(p,a)
        current()
        return receipt
    return observer.origin(activation,o,adapter,initial,verified,archive,continuation)
