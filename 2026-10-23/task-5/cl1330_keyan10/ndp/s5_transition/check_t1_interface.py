"""Only the administrative T1 adapters using an in-memory synthetic source."""
from pathlib import Path
from unittest.mock import patch
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import notices_pc as n
b=n.verifier(n.DENSE/'admin30_s5/bridge_pc.py','b7c6cc20960e95d35c00e24f00f8a9bad2ca99226d04e099bc967aaeef81cb8e')
o=n.verifier(n.DENSE/'prep30_r4/order30.py','54e4a7e07e7f6ae0cbed8ac7bdaf6582660c8d630855260dbb1f16c6c65c8c0e')
s='11111111-2222-4333-8444-555555555555'
p='1'*64
g=dict(name='fixture')
attempt='DenseTNT-CL1330-T1-fixture'
session=dict(attempt=attempt)
detach=dict(accept='b'*64,pid=209,at=55)
docs={'start241':dict(session=o.ident(session),attempt=attempt,pid=209),'detach241':detach,
      'stage241':session,'permit':dict(owner=n.OWNER,request=n.REQUEST,attempt=attempt),
      'issue':dict(grant=o.ident(g)),'transport-draft':g}
def check(step,h):
    assert step=='detach' and h==p
def fixture(*args):
    check('detach',args[0])
    return dict(role='T1',boot=s,permit_sha=p,source_attempt=attempt,source_pin=o.ident(g),
                session=o.ident(session),go=o.ident(docs['issue']),pid=209,ack=detach['accept'],
                detach_sha=o.ident(detach)),55
def reject(f):
    try:f()
    except ValueError:return
    raise AssertionError('inconsistent identity accepted')
row=dict(pid=209,ppid=190,before_tick=131,after_tick=131,at_ns=56,boot=s,active=True,
         spawn_verified=True,anon_bytes=500001,session=o.ident(session),detach_sha=o.ident(detach))
outer=dict(pid=209,outer=190,argv='e'*64,event=row['session'],rc=0,returned='f'*64,when=57,
           maxrss_kib=1000,elapsed_ns=999,user_s=0.001,system_s=0.0)
doc=dict(status='closed',complete=True,release=False,go=o.ident(docs['issue']),detach_sha=row['detach_sha'],
         outer_exit=outer,returned=outer['returned'],exit_sha=o.ident(outer))
with patch.object(b,'chain',fixture),patch.object(n,'verifier',lambda *args:o),\
     patch.object(o,'event',docs.get),patch.object(o,'compare',check):
    live=b.live_fields(p,s,row,'2'*64)
    assert n.dense(live,True)['tick']==131
    reject(lambda:b.live_fields(p,s,dict(row,after_tick=132),'2'*64))
    reject(lambda:b.live_fields(p,s,dict(row,session='2'*64),'2'*64))
    reject(lambda:n.dense(dict(live,outer=191),True))
    def closed(d,h):
        return b.closed_fields(p,s,d,'4'*64,prior_live=h,outstanding_without_live=h is None)
    assert n.dense(closed(doc,live),False)['tick']==131
    assert n.dense(closed(doc,None),False)['tick'] is None
    reject(lambda:closed(dict(doc,complete=False),live))
    reject(lambda:closed(dict(doc,exit_sha='4'*64),live))
    reject(lambda:closed(doc,dict(live,outer=191)))
    reject(lambda:closed(dict(doc,outer_exit=dict(outer,rc=1)),live))
    print('PASS interface only, live and two confirmed-return cases, seven refusals. No real receipts or notices.')
