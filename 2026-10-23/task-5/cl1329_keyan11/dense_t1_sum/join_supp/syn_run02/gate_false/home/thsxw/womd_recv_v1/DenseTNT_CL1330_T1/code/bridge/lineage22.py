"""In-memory B3 route derivation only. Never issue, open files or manufacture a completion.
Install as bridge/lineage22.py with the reviewed plan07.py. Caller must verify the
actual old failure, result and close chain, grant and physical root identities before use.
"""
from hashlib import sha256
import json
from .transfer import B1, START_B1, B2, COMPLETE_B2, WEIGHTS, INDEX, ACT, SEEDS, pinned, need
from .plan07 import propose, CARDS, PREFIX_SHA

OLD = 'DT-B1-CL1307-a01'
RUN = (OLD,'DT-B1-CL1322-07-a01','DT-B1-CL1322-08-a01')
EXITS = ('caa96ecd1b2a6a2f8cbd68dc2fea3f3ce84a258712eb9471d12f01d779876e56',
         '101608018d332c77769d3d1fc4727b4a7b4b5592acc007e9e79deda3edfd40c9')
OWNER = '59f44d8f23029c5a1b7e4dc876127e7541fbab480593bdd1fedf51b8371403cf'
REQUEST = '62ffa66cb62323a4c1b61ae774c1c41bf997ae8ff26a8852a59a8376979a9deb'

def proof_hash(obj):
    return sha256(json.dumps(obj,sort_keys=True,allow_nan=False,
                             separators=(',',':')).encode('ascii')).hexdigest()

def provenance(e):
    """Administrative facts from independently authenticated close records at both peers."""
    need(e['owner']==OWNER and e['approval']==REQUEST)
    fail=e['old']
    need(fail['id']==OLD and fail['manifest']==B1 and fail['start']==START_B1)
    need(fail['stop']==EXITS[1] and tuple(fail['07_exits'])==EXITS)
    need(tuple(fail['prefix_sha'])==PREFIX_SHA and fail['complete'] is None)
    need(fail['outer_rc']==1 and fail['outer_exit']==sha256(b'1\n').hexdigest())
    for name in ('ticket','registry','binding','assignment','orphan_identity','06_receipts'):
        pinned(fail[name])
    need(e['B2']==B2 and e['B2_complete']==COMPLETE_B2)
    need(set(e['seeds'])==set(map(str,SEEDS)))
    previous=proof_hash(fail)
    for i,s in enumerate(SEEDS):
        a=e['seeds'][str(s)]
        need(a['id']==RUN[i] and a['seed']==s and a['weight']==WEIGHTS[s])
        need(a['native']==INDEX and a['actions']==ACT and a['build']==a['B2_build'])
        need(tuple(a['devices'])==CARDS and a['predecessor']==previous)
        need(a['exits']==[0,0,0] and a['independent'] is True)
        for field in ('ticket','manifest','start','close_result','close_hash','assignment',
                      'build','environment','routing','roots_hash','results_hash'):
            pinned(a[field])
        need(a['roots_hash']==proof_hash(a['roots']) and len(a['roots'])==2)
        if i==0:
            need(a['roots']==fail['roots'])
            need(a['ticket']==fail['ticket'] and a['manifest']==B1 and a['start']==START_B1)
            need(a['assignment']==fail['assignment'] and a['results_hash']==fail['06_receipts'])
            need(a['outer_rc']==1 and a['complete'] is None)
        else:
            need(a['outer_rc']==0 and a['outer_exit']==sha256(b'0\n').hexdigest())
            pinned(a['complete'])
            need(a['manifest']!=B1)
        previous=proof_hash(a)
    return proof_hash(e)

def local_route(seed, plan, old_items, entries, prefix_raw, receipts, evidence, expected_pin, close):
    """Exact (origin ID, physical disk, ordinal) for every window. Disk=1 for sealed 08 is the original staging identity, never a live file route.
    plan=original b12.layout, old_items=original placement, entries=current seed placement.
    receipts are ordered original dictionaries, never normalized in place.
    """
    from cl1306_keyan10.dense import storage as st
    pinned(expected_pin)
    need(provenance(evidence)==expected_pin)
    pos=SEEDS.index(seed)
    a=evidence['seeds'][str(seed)]
    need(proof_hash(close)==a['close_hash'])
    if pos==2:
        from .origin23 import profile
        profile(a)
        need(a['storage']==close.get('storage','local'))
        need(a['relay']['catalogue']==close.get('catalogue'))
    else:need(a['storage']=='local')
    need(close['seed']==seed and close['receipts']==st.digest(receipts))
    if pos:
        need(close['provenance']==proof_hash(receipts))
    orders=tuple(entries)
    need(len(orders)==len(receipts)==len(plan)==5858)
    if pos<2:
        need(st.digest((SEEDS,old_items))==evidence['old']['assignment'])
    if pos==0:
        need(tuple(map(tuple,old_items))==tuple(map(tuple,orders)))
    else:
        need(st.digest(((seed,),orders))==a['assignment'])
    if pos==1:
        _,routed=propose(old_items,prefix_raw)
    route=[]
    for index,((i,_,k,n,c),unit,rc) in enumerate(zip(plan,orders,receipts,strict=True)):
        disk=unit[4]
        need(type(disk) is int and disk in (0,1) and i==index and tuple(unit)==(i,k,n,c,disk))
        need(rc['placement']==list(unit) and rc['seed']==seed)
        pinned(rc['sha256'])
        run=RUN[pos]
        assignment=a['assignment']
        if pos==1:
            kind,entry,hx=routed[i]
            need(tuple(unit)==entry)
            if kind=='a01':
                run=OLD
                assignment=evidence['old']['assignment']
                need(rc['sha256']==hx)
            else:
                need(kind=='new' and disk==1)
        if a['storage']=='full60':need(pos==2 and disk==1 and run==RUN[2])
        need(rc['assignment']==assignment)
        if pos:
            need(rc['attempt']==run)
            origin=evidence['old'] if run==OLD else a
            need(rc['root']==origin['roots'][disk])
        route.append((run,disk,i,k,n,c,assignment,rc['sha256']))
    need(a['routing']==proof_hash(route))
    return tuple(route)
