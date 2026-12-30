"""One protected service operation. No grants, connection setup or deployment entry."""
import json
import os
import time

import live_q2 as live
import local29p as local
from bounded_q import seconds

s=local.s
wire,need,digest=s.wire,s.need,s.digest
LIMIT=32768
LEASE='one_write_readback'
MOVE='withdraw_first'
STORE='archive_once'
REVOKED='check_withdrawal'
STORED='check_archive'
ROLES={LEASE:'vault',MOVE:'vault',STORE:'vault',REVOKED:'observer',STORED:'observer'}


def packet(raw,scope,pid,op):
    need(type(raw) is bytes and 0<len(raw)<=LIMIT and op in ROLES and
         type(pid) is int and pid>0,'packet')
    req=json.loads(raw)
    nonce=req['nonce']
    body=req['body']
    need(s.valid_hash(nonce) and type(body) is dict and
         raw==wire(dict(version='CG_DEV_ONLY_2',role=ROLES[op],op=op,nonce=nonce,
                        pid=pid,scope=scope,body=body)),'envelope')
    keys={LEASE:{'entry','permit'},MOVE:{'entry','identity','receipt'},
          STORE:{'receipt','match'},REVOKED:{'first','pid'},STORED:{'archive'}}
    need(set(body)==keys[op],'request fields')
    if op in (MOVE,STORE):
        live.vault_body(raw,scope=scope,peer_pid=pid,operation=op)
    return nonce,body


def response(request,record):
    result=record['result']
    need(record['request']==digest(request) and 'event' not in result,'response binding')
    raw=wire(dict(request=record['request'],accepted=True,
                  result=dict(result,event=digest(wire(record)))))
    need(len(raw)<=LIMIT,'reply length')
    return raw


def _read(root,name):
    data=s._read(root,name)
    row=json.loads(data)
    need(type(row) is dict and wire(row)==data,'canonical record')
    return row


def _same(left,right,reason):
    need(wire(left)==wire(right),reason)


def _journal(root,name,row):
    return digest(local.exclusive(root,name,wire(row)))


def _facts(root,name,scope,entry,actor,until):
    # Only fixed authenticated administrative names. Publication by atomic no-replace.
    path=root.checked()/name
    while not path.exists():
        left=until-time.monotonic()
        if left<=0:
            raise TimeoutError('missing protected event')
        time.sleep(min(0.02,left))
    row=_read(root,name)
    need(time.monotonic()<until and live._stamp(row['event']) and type(row['value']) is dict,
         'event deadline')
    _same(row,dict(scope=scope,entry=entry,actor=actor,event=row['event'],value=row['value']),
          'evidence scope')
    return row


def _receipt(scope,writer,r):
    seed=scope['ticket']['seed']
    need(set(r)=={'scope','pid','days','common','system','audit','output_sha256'} and
         live._stamp(r['output_sha256']) and live._stamp(r['audit']['keys_sha256']),
         'receipt fields')
    _same([r['scope'],r['pid'],r['days']],[scope,writer,40],'writer binding')
    _same(r['audit'],dict(seed=seed,binding_sha256=scope['ticket']['expected_sha256'],
          activations=1,h5_checks=1,fetches=2915,unique=2915,closed=True,
          keys_sha256=r['audit']['keys_sha256']),'access totals')
    binding=dict(arm=s.ARM,seed=seed,profile='BOUND_DEV',windows=2915,days=40,
                 common=r['common'],system=r['system'])
    need(digest(wire(binding))==scope['ticket']['expected_sha256'],'receipt ticket')


def _previous(root,name,scope,entry,op,actor):
    need(not os.path.lexists(root.checked()/(name+'.failed')),'prior failure')
    row=_read(root,name+'.done')
    _same([row['scope'],row['entry'],row['op'],row['actor']],[scope,entry,op,actor],
          'previous operation')
    return row,digest(wire(row))


def _unique(independent,lease,body):
    _same(independent,dict(lease=lease,identity=body['identity'],receipt=body['receipt'],
          writes=1,readbacks=1,handles_closed=True,writer_blocked=True,
          readback_sha256=body['receipt']['output_sha256']),'unique readback')


def _apply(plan,seed,op,raw,pid,body,scope,entry,writer,supervisor,records,vault,archive,
           fact,applied):
    prefix=str(seed)+'.'
    if op==LEASE:
        need(body['entry']==entry and live._stamp(body['permit']),'permit')
        expected=dict(entry=entry,permit=body['permit'],exclusive=True,bounded=True)
        _same(fact('lease'),expected,'external lease')
        need(not os.path.lexists(plan.private.checked()/(prefix+'cg-dev')) and
             not os.path.lexists(vault.checked()/(prefix+'cg-dev')),'occupied')
        return dict(exclusive=True,empty=True,bounded=True)

    if op==MOVE:
        _,lease=_previous(records,prefix+LEASE,scope,entry,LEASE,writer)
        independent=fact('closed')
        _receipt(scope,writer,independent['receipt'])
        _unique(independent,lease,body)
        move=live.vault(plan,seed,raw=raw,peer_pid=pid,operation=op,
                        independent=dict(entry=entry,identity=independent['identity'],
                                         receipt=independent['receipt']),entry=entry,vault=vault)
        applied(move)
        _same(fact('denial'),dict(move=move,revoked=True,no_regrant=True,
              handles_closed=True,durable=True),'withdrawal enforcement')
        return dict(first=True,durable=True,revoked=True,handles_closed=True,
                    object=digest(wire(body['identity'])),receipt=digest(wire(body['receipt'])))

    if op==REVOKED:
        first=body['first']
        need(first['entry']==entry and all(live._stamp(first[k]) for k in ('lock','object','receipt')),
             'first reference')
        _same(body['pid'],writer,'process')
        _same(fact('exit'),dict(pid=writer,entry=entry,exit=0),'actual exit')
        _same(fact('revoked'),dict(first=first,revoked=True,unchanged=True,
              handles_closed=True,no_regrant=True),'independent denial')
        return dict(first=first['lock'],revoked=True,exit=0,unchanged=True)

    if op==STORE:
        moved,lock=_previous(records,prefix+MOVE,scope,entry,MOVE,writer)
        first=dict(entry=entry,lock=lock,object=moved['result']['object'],
                   receipt=moved['result']['receipt'])
        confirmation=fact('confirmation')
        _same(confirmation,dict(first=first,confirmation=body['match']['confirmation'],
              revoked=True,exit=0,unchanged=True),'first confirmation')
        result=live.vault(plan,seed,raw=raw,peer_pid=pid,operation=op,
                          archive_root=archive,control=fact('control'),observer=fact('observer'),
                          observed=fact('observed'),first=first,confirmation=confirmation['confirmation'])
        applied(result)
        _same(fact('durable'),dict(sha256=result,durable=True,first=True,
              readback=True,immutable=True),'archive retention')
        return dict(sha256=result,readback=True,durable=True,first=True)

    need(op==STORED and live._stamp(body['archive']),'archive reference')
    _,confirmation=_previous(records,prefix+REVOKED,scope,entry,REVOKED,supervisor)
    proof=fact('immutable')
    need(live._stamp(proof['sha256']),'archive pin')
    _same(proof,dict(archive=body['archive'],confirmation=confirmation,sha256=proof['sha256'],
          durable=True,immutable=True),'independent archive')
    return dict(sha256=proof['sha256'],durable=True,immutable=True)


def serve_one(plan,seed,*,operation,entry,writer,supervisor,peer,channel,
              records,sources,seconds_left,vault=None,archive=None):
    """In the original authenticated service only. Caller owns channel and failure containment."""
    live.run._linux()
    from custody2 import Peer,_peer
    need(operation in ROLES and type(peer) is Peer and live._stamp(entry)
         and all(type(p) is int and p>0 for p in (writer,supervisor))
         and len({writer,supervisor,os.getpid()})==3,'roles')
    pid=writer if operation in (LEASE,MOVE) else supervisor
    need(peer.pid==pid,'peer role')
    if ROLES[operation]=='observer':
        need(vault is None and archive is None,'observer scope')
    if operation==STORE:
        need(not sources['control'].checked().samefile(sources['observer'].checked()),
             'separate accounts')
    scope=s._scope(plan,live._ticket(plan,seed))
    until=time.monotonic()+seconds(seconds_left)
    name=str(seed)+'.'+operation
    ctx=dict(entry=entry,scope=scope,op=operation,actor=pid)
    _journal(records,name+'.attempt',dict(ctx,at=time.time_ns()))
    try:
        _peer(channel,peer)
        need(channel.gettimeout()<=seconds_left,'socket budget')
        raw,anc,flags,_=channel.recvmsg(LIMIT+1)
        need(not anc and not flags,'packet integrity')
        _peer(channel,peer)
        nonce,body=packet(raw,scope,pid,operation)
        ctx['request']=digest(raw)
        _journal(records,'nonce.'+nonce,ctx)
        _journal(records,name+'.request',ctx)
        evidence={}
        def fact(label):
            root=sources[label]
            need(not root.checked().samefile(records.checked()),'independent records')
            row=_facts(root,name+'.'+label,scope,entry,pid,until)
            need(row['event'] not in evidence.values(),'evidence reuse')
            evidence[label]=row['event']
            return row['value']
        def applied(pin):
            _journal(records,name+'.applied',dict(ctx,local=pin,at=time.time_ns()))
        need(time.monotonic()<until,'request deadline')
        result=_apply(plan,seed,operation,raw,pid,body,scope,entry,writer,supervisor,
                      records,vault,archive,fact,applied)
        _peer(channel,peer)
        done=dict(ctx,result=result,evidence=evidence,at=time.time_ns())
        reply=response(raw,done)
        _journal(records,name+'.done',done)
        need(time.monotonic()<until and channel.send(reply)==len(reply) and
             time.monotonic()<until,'delivery')
    except BaseException as exc:
        _journal(records,name+'.failed',dict(ctx,error=type(exc).__name__,at=time.time_ns()))
        raise
