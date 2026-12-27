"""Import only by the independent issuer. Existing journal + authority, no provisioning/issuance."""
from custody30.channel import C,H,need,decode,send,recv,birth,pair
from custody30 import BUNDLE,RECEIVER
from dataclasses import asdict
from pathlib import Path
import os
from relay30 import Origin
from site_entry import Binding,argv_for,QUOTA

def pack(t):
    d={k:getattr(t,k) for k in ('identity','independent_run','ev','branch','run_fields','bundle','start')}
    d.update(plan=asdict(t.plan),signatures=[x.hex() for x in t.signatures])
    for k in ('before','after','original_config','manifest'):d[k]=getattr(t,k).hex()
    need(t.bundle==BUNDLE==H(t.manifest) and t.branch in ('A','C'))
    return d

def serve(sock,launcher_pid,t,authority,pipe):
    """Call synchronously in the independent parent after passing the other socket as stdin.
    authority.observe_parked returns the independently verified grant and original policy.
    authority.post_check_in_ordinary_domain owns separate collection and reconciliation.
    """
    cmd=['python','-I','-B','site_bootstrap.py','reader']+argv_for(t.run_fields)
    return _transport(sock,(launcher_pid,1000090),cmd,t,authority,pipe)

def _transport(sock,parent,expected_cmd,t,authority,pipe):
    with sock:
        endpoint=None
        launcher_pid=parent[0]
        need(Path('/proc/%d'%launcher_pid).stat().st_uid==parent[1])
        child=None
        b=None
        stage='order'
        used=set()
        while True:
            peer,(nonce,k,x)=recv(sock,{parent} if child is None else {parent,child})
            need(type(nonce) is str and len(nonce)==32 and nonce not in used)
            used.add(nonce)
            if peer==parent:
                if k=='exit':
                    need(stage in ('attach','active','held') and len(x)==3 and x[0]==b.pid)
                    pid,status,rc=x
                    need(type(status) is int and type(rc) is int and os.waitstatus_to_exitcode(status)==rc)
                    out=authority.exit_observed(pid,status,rc)
                    need(out is True)
                    if endpoint is not None:endpoint.exit(status,rc)
                    stage='collect'
                elif k=='collect':
                    need(stage=='collect' and x==[b.fingerprint(),status])
                    out=authority.post_check_in_ordinary_domain(b,status)
                    need(type(out) is int)
                    send(sock,[nonce,k,out])
                    return out
                else:
                    need(k==stage)
                    if k=='order':
                        approved=authority.authenticate_order(t)
                        need(x==BUNDLE and approved is True)
                        out=pack(t)
                        stage='authority'
                    elif k=='authority':
                        need(x==[t.identity,t.independent_run,H(C(asdict(t.plan))),t.branch])
                        out=approved
                        stage='slot'
                    elif k=='slot':
                        need(x==[QUOTA,t.identity,t.plan.run,BUNDLE,H(t.before),H(t.after),H(t.start.encode())])
                        proof=authority.admit_original_slot(*x)
                        out={key:getattr(proof,key) for key in ('quota','identity','run','first_closed','only_this_start',
                            'slot_exclusive','line','evaluations','operations','unknown','other_issuances')}
                        need((proof.quota,proof.identity,proof.run,proof.line)==(QUOTA,t.identity,t.plan.run,H(t.start.encode())))
                        need(proof.first_closed is True and proof.only_this_start is True and proof.slot_exclusive is True)
                        need(all(type(v) is int and v==0 for v in (proof.evaluations,proof.operations,proof.unknown,proof.other_issuances)))
                        stage='observe'
                    elif k=='observe':
                        pid,tick,fp,cmd=x
                        need(type(pid) is int and pid>1 and pid!=launcher_pid and birth(pid)==tick)
                        p=Path('/proc/%d'%pid)
                        need(int((p/'stat').read_text().rsplit(')',1)[1].split()[1])==launcher_pid)
                        need(p.stat().st_uid==parent[1] and cmd==expected_cmd)
                        need((p/'cmdline').read_bytes()==b'\0'.join(map(os.fsencode,cmd))+b'\0')
                        b=Binding(t.identity,t.plan.run,pid,tick,t.ev,C(t.run_fields),BUNDLE,t.branch,H(C(asdict(t.plan))))
                        b.verify(t.identity,t.plan,t.independent_run)
                        need(b.fingerprint()==fp)
                        need((p/'exe').samefile('/proc/%d/exe'%launcher_pid) and (p/'cwd').samefile('/proc/%d/cwd'%launcher_pid))
                        grant,policy=authority.observe_parked(b,cmd)
                        need(grant.binding==b and grant.plan==t.plan and tuple(grant.signatures)==tuple(t.signatures))
                        need(birth(pid)==tick)
                        child=(pid,parent[1])
                        out=fp
                        stage='attach'
                    else:raise RuntimeError('bad parent stage')
            else:
                need(peer==child and stage in ('attach','active') and birth(b.pid)==b.birth)
                try:
                    if stage=='attach':
                        need(k=='attach' and x==b.fingerprint() and grant.attest_peer(peer,b) is True)
                        need(grant.verify_authority_and_clock(QUOTA,b) is True)
                        endpoint=Origin(grant,pipe)
                        out=[b.fingerprint(),grant.binding.fingerprint(),grant.binding.bundle]
                        stage='active'
                    elif k=='account':
                        out=decode(endpoint.invoke(C(x)))
                    elif k=='isolation':
                        need(x==b.fingerprint())
                        out=policy.attest_isolated_namespace(t.plan)
                        need(out is True)
                    elif k=='clock':
                        need(x==b.fingerprint())
                        today,accepted=policy.taipei_today_and_acceptance()
                        out=[today.isoformat(),accepted.isoformat() if accepted is not None else None]
                    else:raise RuntimeError('unknown operation')
                except Exception:
                    # Break the reader's response binding, still receive actual wait status.
                    stage='held'
                    send(sock,[nonce,'held',None])
                    continue
            send(sock,[nonce,k,out])
