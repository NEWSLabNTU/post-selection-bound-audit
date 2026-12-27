"""Administrative synchronization on the original supervisor's two authenticated sessions.
Session methods send or receive one bounded JSON message before an absolute deadline.
Only public certificate offers and fixed administrative hashes cross the PC."""
import json,time
from bridge.reader import ident
from bridge.transfer import need,pinned,SEEDS
from dense_tls import PROFILE,ADDRESSES,LIMITS
from registry_ab import A,I

def coordinate(sessions,paired,deadline):
    need(set(sessions)=={A,I} and set(paired['plans'])=={A,I})
    need(paired['profile']==PROFILE and deadline<=paired['expiry'])
    def take(role,kind,s):
        need(time.time()<deadline)
        msg=sessions[role].receive(8192,deadline)
        h=dict(profile=PROFILE,role=role,kind=kind,seed=s,pair=paired['pairs'][str(s)],
               plan=paired['plans'][role],body=msg['body'])
        need(msg==h and len(json.dumps(msg))<8192)
        return msg
    def reply(msg,body):
        need(time.time()<deadline)
        sessions[msg['role']].send(dict(request=ident(msg),reply=body),8192,deadline)
    result={}
    for s in SEEDS:
        spec=dict(ips=list(ADDRESSES),seed=s,limits=list(LIMITS),pair=paired['pairs'][str(s)],
                  seconds=paired['timeout'],port=paired['ports'][str(s)])
        offers={r:take(r,'offer',s) for r in (A,I)}
        for r,m in offers.items():
            pub=m['body']
            need(set(pub)=={'source','der','spec'} and pub['spec']==spec and pub['source'] is (r==A))
            need(0<len(pub['der'])<=4096 and bytes.fromhex(pub['der']).hex()==pub['der'])
        need(offers[A]['body']['der']!=offers[I]['body']['der'])
        reply(offers[I],offers[A]['body'])
        reply(offers[A],offers[I]['body'])
        ready=take(I,'listening',s)
        wait=take(A,'wait-listening',s)
        h=ready['body']
        pinned(h)
        need(wait['body']==h)
        reply(ready,h)
        reply(wait,h)
        ends={r:take(r,'closed',s) for r in (A,I)}
        receipt=ends[I]['body']
        need(set(receipt)=={'channel','ack'} and receipt['channel']==h and receipt==ends[A]['body'])
        pinned(receipt['ack'])
        result[str(s)]=receipt['ack']
        for r in (I,A):reply(ends[r],receipt)
    return result

def reconcile(acks,source,intake,root,journal):
    """Only after authenticated outer exit receipts exist. Never infer success from a socket."""
    need(set(acks)==set(map(str,SEEDS)))
    for item,r in ((source,A),(intake,I)):
        need(item['role']==r and item['hold'] is False and item['rc']==0 and item['acks']==acks)
        for k in ('plan','result','outer_receipt'):pinned(item[k])
    return dict(source_exit=0,intake_exit=0,no_hold=True,acks=acks,source_plan=source['plan'],
                source_close=source['result'],intake_plan=intake['plan'],intake_close=intake['result'],
                root=root,intake_journal=journal)
