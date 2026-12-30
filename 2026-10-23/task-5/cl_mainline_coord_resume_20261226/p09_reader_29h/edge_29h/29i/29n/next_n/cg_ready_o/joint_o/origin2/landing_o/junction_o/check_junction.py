"""Fictional administrative boundaries. Nothing executable is supplied to the remote domain."""
from pathlib import Path
from types import SimpleNamespace as NS
from threading import Lock
from unittest.mock import patch
import os
import sys
import json
import ast

HERE=Path(__file__).resolve().parent
WF=HERE.parents[10]/'cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o'
J=HERE.parents[2]
sys.path[:0]=list(map(str,(HERE,HERE.parents[1],J/'ready2',J,J.parent,WF/'joint_o/access2',
                           WF/'joint_o/origin2',WF/'joint_o',WF)))
import junction_o as x
import source_batch as sb
import transfer_o as tr
import origin_ready as o
import native_s0
s=x.s
def check(label,seen,expected):
    print(label,'observed',seen,'expected',expected,flush=True)
    if seen!=expected:raise AssertionError(label)
def tag(v):
    return s.digest(s.wire(v))

def inputs():
    common={k:tag(k) for k in ('features','folds','cache_index','eval_list','dev_store','group_map')}
    prior=[]
    rows=[]
    tickets=[]
    for seed in s.SEEDS:
        issue='pc-only-'+str(seed)
        auth,slot=tag([seed,'a']),tag([seed,'s'])
        src=dict(shared=dict(common=common),system={k:tag([seed,k]) for k in
                 ('checkpoint','ledger_header','ledger_index')},historical_index=tag('old'))
        pins=dict(columns=tag('columns'),roster=tag('roster'),projection=tag(seed))
        summary=s.wire(dict(seed=seed,source=o.basis(seed,src),windows=2915,pins=pins))
        raw=tr.binding(seed,src,summary,tag('runtime'),auth,slot)
        prior.append((seed,issue,auth,slot))
        rows.append((seed,issue,raw))
        tickets.append(s.Ticket(seed,issue,s.digest(raw)))
    plan=s.Plan('imaginary','BOUND_DEV',tag('runtime'),tuple(tickets),
                s.Root(tr.ADMIN,7,11),s.Root(tr.PRIVATE,7,12))
    return plan,tuple(rows),tuple(prior)

plan,rows,prior=inputs()
seed=s.SEEDS[0]
raw=rows[0][2]
def change(items,i,j,value):
    result=list(items)
    row=list(result[i])
    row[j]=value
    result[i]=tuple(row)
    return tuple(result)

def parent(case):
    prepared,claims=rows,prior
    if case=='count':prepared=rows[:-1]
    if case=='seed':prepared=change(rows,1,0,seed)
    if case=='issue':prepared=change(rows,1,1,'x')
    if case=='prior':claims=change(prior,2,1,'y')
    if case=='auth':claims=change(prior,1,2,tag('other'))
    if case=='slot':claims=change(prior,2,3,tag('other'))
    if case=='body':prepared=change(rows,2,2,rows[2][2]+b' ')
    if case=='type':prepared=change(rows,1,2,bytearray(rows[1][2]))
    # Only the new accept boundary. No construction, capture, delivery or issuance.
    batch=sb.Batch.__new__(sb.Batch)
    batch._pid,batch._lock,batch._state=os.getpid(),Lock(),'PENDING'
    batch.batch,batch.runtime=plan.batch,plan.runtime
    batch._bindings,batch.context,batch.entries=rows,b'pc',()
    batch.witness=NS(bindings=lambda *args:case!='deny')
    def accepted(key):
        return dict(batch=key,plan=tag('foreign') if case=='foreign' else s.digest(tr.plan_bytes(plan)),
                    accepted=case!='notaccepted',event=tag('accept'))
    with patch.object(x.order2,'supervise',autospec=True) as gate:
        result='ok'
        try:
            canonical=x.review(plan,prepared=prepared,prior=claims)
            x.accept_at_source(batch,plan,reviewed=canonical if case!='review' else b'other')
            x.supervise(plan,seed,prepared=prepared,prior=claims,accepted=accepted,
                        original_code=None,review_bytes=None,channels=None,launch=None)
        except (o.Stop,s.Hold) as exc:
            result=str(exc)
        check(case+' supervisor calls',gate.call_count,int(case=='good'))
        if case=='good':
            sent=gate.call_args.kwargs['bindings']
            check('source accept',batch._state,'READY')
            check('only ordered original bytes',type(sent) is tuple and len(sent)==3 and
                  all(type(v) is bytes and v is row[2] for v,row in zip(sent,rows)),True)
        return result

for case,want in dict(good='ok',count='three rows',seed='ordered member',issue='ordered member',
        prior='prior identity',auth='prior mismatch',slot='prior mismatch',body='ticket bytes',
        type='ticket bytes',review='reviewed plan',deny='independent ticket check',
        notaccepted='unconfirmed batch',foreign='unconfirmed batch').items():
    check(case,parent(case),want)

def child(case):
    keys=(tag('key'),)
    snap=native_s0.Snapshot(seed,tag('src'),tag('generation'),{},keys,{},dict(projection=tag(1)))
    proof=dict(generation=tag('other') if case=='generation' else snap.generation,
               basis=snap.source_id,pins=snap.pins,keys=tag(keys))
    journal,authority,dev=object(),object(),object()
    port,receiver,attestor=object(),object(),object()
    addr=tr.target(plan,seed,os.getpid(),raw)
    calls=[]
    def endpoint(address,entry):
        calls.append((address,entry))
        return receiver,attestor
    def take(plan,seed,**kw):
        check(case+' proof separate',kw['proof'] is proof and kw['proof'] is not journal,True)
        recv=kw['receive_one']
        value=recv(s.SEEDS[1] if case=='other' else seed,
                   '0'*64 if case=='entry' else tag('entry'))
        if case=='twice':recv(seed,tag('entry'))
        return value
    with patch.object(x.order2,'worker',autospec=True,side_effect=take) as worker, \
         patch.object(x.child_o,'receive_one',autospec=True,return_value=snap) as receive, \
         patch.object(x.holder_o,'bind',autospec=True,return_value=port) as bind, \
         patch.object(x.child_o,'child_exit',autospec=True) as forbidden:
        result='ok'
        try:
            value=x.worker(plan,seed,binding_bytes=raw,proof=proof,channels=None,engine=None,
                      original_code=b'pc',review_bytes=b'pc',endpoint=endpoint,
                      authority=authority,dev=dev,journal=journal)
            check('same port',value is port,True)
        except s.Hold as exc:
            result=str(exc)
        n=int(case not in ('other','entry'))
        check(case+' route',(worker.call_count,receive.call_count,bind.call_count,forbidden.call_count),
              (1,n,int(case in ('pass','twice')),0))
        check(case+' pid and entry',calls==[(addr,tag('entry'))]*n,True)
        if n:
            kw=receive.call_args.kwargs
            check(case+' target',kw['receiver'] is receiver and kw['attestor'] is attestor
                  and kw['binding_bytes'] is raw,True)
        if bind.call_count:
            kw=bind.call_args.kwargs
            check(case+' holder',kw['snapshot'] is snap and kw['proof'] is journal and
                  kw['dev'] is dev and kw['authority'] is authority and kw['binding_bytes'] is raw
                  and kw['expected_sha256']==s.digest(raw),True)
        return result

for case,want in dict(**{'pass':'ok'},other='transfer identity',entry='transfer identity',
                      twice='spent transfer',generation='snapshot commitment').items():
    check(case,child(case),want)

def route(filename,function):
    module=ast.parse(Path(filename).read_bytes())
    fn=next(t for t in module.body if isinstance(t,ast.FunctionDef) and t.name==function)
    names=[ast.unparse(t.func) for t in ast.walk(fn) if isinstance(t,ast.Call)]
    return sorted(x for x in names if x.split('.')[-1] in ('worker','worker_exit','child_exit'))
check('static worker',route(x.__file__,'worker'),['order2.worker'])
check('static order',route(x.order2.__file__,'worker'),['base.worker'])
check('static custody',route(x.order2.base.__file__,'worker'),['joint.worker_exit'])
check('same modules',x.child_o.joint_o is x.order2.base.joint and
      x.holder_o is x.child_o.holder_o and tr.sup is s,True)
print('RESULT: PASS')
