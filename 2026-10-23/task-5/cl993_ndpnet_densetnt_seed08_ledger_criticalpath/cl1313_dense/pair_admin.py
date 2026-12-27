"""Administrative synchronization on the original supervisor's two authenticated sessions.
Session methods send or receive one bounded JSON message before an absolute deadline.
Only public administration and end-to-end ciphertext transit the PC.
Extension of the original paired parent. No autonomous issue or retry."""
import json,time,hashlib
from pathlib import Path
import relay
from profile13 import PROFILE,ROUTE,LIMITS,RELAY,SEEDS,A,I,spec,valid,ident,need,pinned

def coordinate(sessions,paired,deadline):
    need(set(sessions)=={A,I} and set(paired['plans'])=={A,I})
    need(paired['profile']==PROFILE and deadline<=paired['expiry'])
    need(paired['route']==ROUTE and hashlib.sha256(Path(relay.__file__).read_bytes()).hexdigest()==RELAY)
    need(all(isinstance(x,relay.Stream) and x.deadline<=deadline for x in sessions.values()))
    need(set(paired['pairs'])==set(map(str,SEEDS)) and len(set(paired['pairs'].values()))==3)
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
        expected=spec(paired['pairs'][str(s)],s,paired['timeout'])
        offers={r:take(r,'offer',s) for r in (A,I)}
        for r,m in offers.items():valid(m['body'],r,expected)
        h=hashlib.sha256(relay.canon([offers[r]['body'] for r in (A,I)])).hexdigest()
        reply(offers[I],offers[A]['body'])
        reply(offers[A],offers[I]['body'])
        messages=[take(r,'channel',s) for r in (A,I)]
        need(all(m['body']==h for m in messages))
        for m in messages:reply(m,h)
        frames=relay.relay(sessions[A],sessions[I],LIMITS,deadline)
        ends={r:take(r,'closed',s) for r in (A,I)}
        receipt=ends[I]['body']
        need(set(receipt)=={'channel','ack','ciphertext'} and receipt['ciphertext']==frames and receipt['channel']==h and receipt==ends[A]['body'])
        pinned(receipt['ack'])
        result[str(s)]=receipt
        for r in (I,A):reply(ends[r],receipt)
    return result

def reconcile(transport,source,intake,root,journal):
    """Only after authenticated outer exit receipts exist. Never infer success from a socket."""
    acks={k:v['ack'] for k,v in transport.items()}
    need(set(acks)==set(map(str,SEEDS)))
    for item,r in ((source,A),(intake,I)):
        need(item['role']==r and item['hold'] is False and item['rc']==0 and item['acks']==acks and item['transport']==transport)
        for k in ('plan','result','outer_receipt'):pinned(item[k])
    return dict(route=ROUTE,transport=transport,source_outer=source['outer_receipt'],intake_outer=intake['outer_receipt'],
                source_exit=0,intake_exit=0,no_hold=True,acks=acks,source_plan=source['plan'],
                source_close=source['result'],intake_plan=intake['plan'],intake_close=intake['result'],
                root=root,intake_journal=journal)
