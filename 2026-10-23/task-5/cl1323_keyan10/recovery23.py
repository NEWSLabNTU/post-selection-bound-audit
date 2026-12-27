"""CL1323 offline loss accounting. Never issue, read a path, or return a launch decision.
Only a custodian can supply authenticated inputs. The old two-lane prefix comes from
plan07.propose under the previous assignment. The current ordered route comes from
link22.layout with ticket, original placement, phases and runtime already verified.
There is no new permission to generate inputs for this module.
"""
from hashlib import sha256
import json
from plan07 import CARDS, WIDTH, need, sha, propose

def encode(x):
    return json.dumps(x,sort_keys=True,separators=(',',':')).encode('ascii')

def digest(x):
    need(type(x) is str and len(x)==64 and all(c in '0123456789abcdef' for c in x))
    return x

def inventory(seed, route, assignment, raw, raw_pins, previous=None):
    need(seed in (20261007,20261008) and len(raw)==len(raw_pins)==2)
    need(len(route)==5858)
    slots=tuple(tuple(r[1]) for r in route)
    need(sha(encode(((seed,),slots)))==digest(assignment))
    if seed==20261007:
        need(previous is not None)
        todo,old=propose(*previous)
        need(encode(route)==encode(old))
    else:
        need(previous is None and all(role=='new' and hx is None for role,_,hx in route))
    cursor=0
    for i,(n,k,w,c,v) in enumerate(slots):
        need(all(type(a) is int for a in (n,k,w,v)))
        need((n,k)==(i,cursor) and c in CARDS and v in (0,1) and w>0)
        cursor+=w
    need(cursor==3299254 and all(sum(p[3]==c for p in slots)==2929 for c in CARDS))
    expected={p[0]:('DT-B1-CL1307-a01',tuple(p),digest(hx)) for role,p,hx in route if role=='a01'}
    tails=[]
    unseen=[]
    for j,card in enumerate(CARDS):
        work=[p for p in slots if p[3]==card and p[0] not in expected]
        if seed==20261007:need(tuple(work)==todo[j])
        data=raw[j]
        need(type(data) is bytes and sha(data)==digest(raw_pins[j]))
        *complete,fragment=data.split(b'\n')
        need(len(complete)<=len(work))
        for i,line in enumerate(complete):
            p=work[i]
            hx=digest(json.loads(line)['sha256'])
            need(line==encode(dict(assignment=assignment,seed=seed,placement=p,sha256=hx)))
            need(p[0] not in expected)
            expected[p[0]]=('DT-B1-CL1322-%02d-a01'%(seed%100),p,hx)
        rest=work[len(complete):]
        need(not fragment or bool(rest))
        # A torn line, even valid JSON, is not evidence of a committed window.
        # The first missing window could have already consumed history and forwards.
        tails.append((card,rest[0] if rest else None,len(fragment),sha(fragment)))
        unseen.extend(rest)
    need(len(unseen)+len(expected)==5858)
    return dict(hold=True,metadata_candidates=expected,quarantine=tails,
                uncommitted=sorted(unseen),actions=sum(p[2] for p in unseen),
                repeated_call_upper=sum(p[2] for _,p,_,_ in tails if p))

def reconcile(candidates,local,parts):
    """For later authorized verification only. Each evidence record is an authenticated
    projection (attempt, placement, sha256, length) AFTER root/identity/full verification.
    Each part must already bind the ticket, key, range, host, index, offsets, attested
    remote identity, helper exit, signed full re-read and the exact intent/release.
    Unattested or conflicted items are preserved for disposition, never overwritten.
    """
    need(candidates['hold'] is True)
    exp=candidates['metadata_candidates']
    def match(i,e):
        a,p,h=exp[i]
        need(encode(e)==encode((a,p,h,p[2]*WIDTH)))
    for i,row in local.items():match(i,row)
    selected={i:('local',i) for i in local}
    start=0
    for j,(phase,first,end,receipt,entries) in enumerate(parts):
        need(phase in ('verified','release-intent','released'))
        need(first==start<end<=5858 and len(entries)==end-start)
        need(phase=='released' or j==len(parts)-1)
        for i,row in enumerate(entries,first):
            need(exp[i][0]=='DT-B1-CL1322-08-a01')
            match(i,row)
            if phase=='released':need(i not in local)
            if phase=='verified':need(i in local)
            if phase!='verified':selected[i]=('sealed',j,digest(receipt))
        start=end
    return dict(hold=True,unique_sources=selected,unresolved=sorted(set(exp)-set(selected)))
