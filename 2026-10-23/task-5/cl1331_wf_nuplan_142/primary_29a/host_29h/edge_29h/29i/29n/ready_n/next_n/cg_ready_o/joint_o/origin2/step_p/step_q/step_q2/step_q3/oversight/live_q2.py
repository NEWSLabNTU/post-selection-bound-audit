"""Original-domain adapters. No CLI, grant construction, discovery or role emulation."""
from functools import partial
import json
import os
from types import FunctionType
import linux_q as run

s = run.s
need, wire, digest = s.need, s.wire, s.digest


def _stamp(v):
    return s.valid_hash(v) and v != '0'*64


def _ticket(plan, seed):
    need(type(seed) is int and seed in s.SEEDS and plan.profile=='BOUND_DEV','member')
    t = plan.tickets[s.SEEDS.index(seed)]
    need(t.seed==seed and _stamp(t.expected_sha256),'ticket')
    return t


def message(address, entry, summary, proof, source_pid):
    """Private ready bytes, authenticated out of band. No secret, grant or path."""
    need(type(address) is bytes and type(summary) is bytes and _stamp(entry)
         and type(source_pid) is int and source_pid>0, 'ready pins')
    a,b=json.loads(address),json.loads(summary)
    need(wire(a)==address and set(a)=={'batch','seed','issue','pid','plan_sha256','binding_sha256'}
         and type(a['pid']) is int and a['pid']>0 and a['pid']!=source_pid and
         type(a['seed']) is int and a['seed'] in s.SEEDS and
         _stamp(a['plan_sha256']) and _stamp(a['binding_sha256']), 'ready target')
    need(type(proof) is dict and set(proof)=={'generation','basis','keys','pins','receipt'}
         and all(_stamp(proof[k]) for k in ('generation','basis','keys','receipt'))
         and set(proof['pins'])=={'roster','columns','projection'}
         and all(_stamp(h) for h in proof['pins'].values()), 'proof fields')
    need(_stamp(b['manifest']) and wire(dict(seed=a['seed'],source=proof['basis'],
         generation=proof['generation'],pins=proof['pins'],keys_sha256=proof['keys'],
         windows=2915,manifest=b['manifest']))==summary, 'ready commitment')
    return wire(dict(address=a,entry=entry,source_pid=source_pid,summary_sha256=digest(summary),
                     proof_sha256=digest(wire(proof))))


def source(batch, plan, seed, *, pid, binding_bytes, proof, entry, summary, token, key,
           root, child_ids, seconds, publish):
    """Sole source custodian after authenticated one_transfer. Never called by parent."""
    run._linux()
    address=run._target(plan,seed,pid,binding_bytes)
    raw=message(address,entry,summary,proof,os.getpid())
    with run.source_listener(plan=plan,seed=seed,pid=pid,binding_bytes=binding_bytes,
            entry=entry,summary=summary,token=token,key=key,root=root,child_ids=child_ids,
            seconds=seconds) as send_one:
        need(publish(raw) is True,'ready publication')
        send_one(batch)


def receive_pins(address, entry, proof, ready, pins):
    need(type(pins) is dict and type(ready) is bytes and
         set(pins)=={'address','entry','summary','source_pid','token','key','root',
                     'source_ids','attestor'} and pins['address']==address and pins['entry']==entry,
         'private handoff')
    need(ready==message(address,entry,pins['summary'],proof,pins['source_pid']), 'ready mismatch')
    return pins


def channels(*,operator,supervisor,peers,sockets):
    from custody2 import Channels
    return Channels(operator=operator,supervisor=supervisor,peers=peers,sockets=sockets)


def child(plan, seed, *, binding_bytes, proof, original, journal, authority, engine,
          original_code, review_bytes, channels, receive_seconds, take):
    """Called in one isolated worker. The original loader supplies per-process capabilities."""
    run._linux()
    from native_dev_q import Development
    ticket=_ticket(plan,seed)
    dev=Development(original,seed=seed,expected_sha256=ticket.expected_sha256,
                    binding_bytes=binding_bytes,proof=proof)

    def private_handoff(address,entry):
        ready,pins=take(address,entry)
        return receive_pins(address,entry,proof,ready,pins)

    return run.worker(plan,seed,binding_bytes=binding_bytes,proof=proof,dev=dev,journal=journal,
                      authority=authority,engine=engine,original_code=original_code,
                      review_bytes=review_bytes,channels=channels,receive_seconds=receive_seconds,
                      private_handoff=private_handoff)


def _boot(loader,seed):
    try:
        run._linux()
        fields=loader(seed)
        need(type(fields) is dict and 'seed' not in fields,'worker arguments')
        child(seed=seed,**fields)
    except BaseException:
        raise SystemExit(1) from None


def _after(scope, sealed, closed, observed, reservation, first, matched, archived, archive, commit):
    """Check administrative projections only after the original supervisor returned."""
    entry=reservation['entry']
    need(_stamp(entry) and _stamp(reservation['projection']) and type(sealed['pid']) is int
         and sealed['pid']>0 and wire(sealed['scope'])==wire(scope) and
         wire(observed)==wire(dict(entry=entry,pid=sealed['pid'],exit=0)), 'observed exit')
    final=dict(sealed,exit=0)
    need('exit' not in sealed and 'accepted' not in sealed
         and wire(closed)==wire(dict(final,accepted=True)), 'closure')
    tag=digest(wire(final))
    need(first['entry']==entry and first['receipt']==digest(wire(sealed))
         and all(_stamp(first[k]) for k in ('object','lock')), 'first lock')
    events=matched['events']
    need(set(events)=={'control','observer'} and len(set(events.values()))==2
         and all(_stamp(v) for v in events.values()) and _stamp(matched['confirmation'])
         and matched['receipt']==tag, 'matched receipt')
    need(wire(archive)==wire(dict(scope=scope,receipt=tag)) and archived['sha256']==tag
         and _stamp(archived['confirmation']) and _stamp(archived['archive'])
         and _stamp(commit), 'archive closure')


def finish(plan,seed,watch):
    run._linux()
    t=_ticket(plan,seed)
    scope=s._scope(plan,t)
    def row(kind):
        return s._record(plan,seed,kind)
    def custody(kind):
        r=row('custody2-'+kind)
        need(wire(r)==wire(dict(scope=scope,value=r['value'])),'record scope')
        return r['value']
    sealed=row('sealed')
    s._verify_receipts(plan,t,sealed['pid'],sealed)
    raw=s._read(watch,str(seed)+'.observed')
    observed=json.loads(raw)
    need(wire(observed)==raw,'canonical exit')
    _after(scope,sealed,row('closed'),observed,custody('reservation'),custody('first'),
           custody('matched'),custody('archived'),row('archive'),custody('commit'))


def parent(plan,seed,*,loader,watch,lifetime,grace,prepared,prior,accepted,
           original_code,review_bytes,channels):
    """Only the loader's importable name and the active seed go through spawn."""
    run._linux()
    need(type(loader) is FunctionType and loader.__module__!='__main__'
         and loader.__qualname__==loader.__name__ and not loader.__closure__, 'trusted loader')
    result=run.supervise(plan,seed,boot=partial(_boot,loader),watch=watch,lifetime=lifetime,
                         grace=grace,prepared=prepared,prior=prior,accepted=accepted,
                         original_code=original_code,review_bytes=review_bytes,channels=channels)
    need(wire(result)==wire(dict(seed=seed,status='ACCOUNTED')), 'supervisor result')
    finish(plan,seed,watch)
    return result


def vault_body(raw, *, scope, peer_pid, operation):
    """Run only after original service authenticated the peer and consumed this nonce."""
    need(type(raw) is bytes and 0<len(raw)<=32768 and type(peer_pid) is int and peer_pid>0
         and operation in ('withdraw_first','archive_once'), 'vault request')
    req=json.loads(raw)
    body=req['body']
    need(type(body) is dict and s.valid_hash(req['nonce']) and
         raw==wire(dict(version='CG_DEV_ONLY_2',role='vault',op=operation,nonce=req['nonce'],
                        pid=peer_pid,scope=scope,body=body)), 'vault envelope')
    r=body['receipt']
    need(wire(r['scope'])==wire(scope) and type(r['pid']) is int and r['pid']>0,'vault scope')
    if operation=='withdraw_first':
        need(r['pid']==peer_pid and 'exit' not in r,'writer')
    else:
        need(r['pid']!=peer_pid and type(r['exit']) is int and r['exit']==0,'archive caller')
    return body


def vault(plan,seed,*,raw,peer_pid,operation,**evidence):
    run._linux()
    body=vault_body(raw,scope=s._scope(plan,_ticket(plan,seed)),peer_pid=peer_pid,
                    operation=operation)
    method=run.withdraw if operation=='withdraw_first' else run.archive
    return method(plan,seed,request=body,**evidence)
