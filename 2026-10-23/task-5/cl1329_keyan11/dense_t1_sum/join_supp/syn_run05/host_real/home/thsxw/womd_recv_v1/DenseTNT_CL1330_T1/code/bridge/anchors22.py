"""PC review candidate for the local 118 branch. Only accepts administrative bytes
already authenticated by original custodians. No IO, issuer, storage rights or retry.
B1_rc denotes the individual readback exit. Outer state is a separate required field.
"""
from .lineage22 import RUN, OLD, CARDS, proof_hash, provenance, PREFIX_SHA
from .source22 import verify_anchor, LocalSource
from .transfer import need, pinned, sha, B1, INDEX, ACT, SEEDS, WEIGHTS, N, COMPLETE_B2
from .origin import canonical
import json

MANIFEST = '67ba0ed5a0d61e471e62ff42f76d44d82b018918fbf86a39e4bd3b02b0de9c50'
TICKET07 = '20c09a75b2ffbe20cd578b3c694d7d248e4ddda0af7fbfd0e2eed78a6cc20a96'
START07 = 'edf20edf4677541afbcf1609b6d09fd24039971bb08e606e837e04c4127d945e'
REG07 = 'cbccc9ecc6784e1eb2a7857981438097ddb878e6a883be8c49e359180835d455'
BIND07 = '6e5bc7011779a5ca82c9f7ca33b92df41021de7db7fec080cc1732fdf8151a64'
ASSIGN07 = 'ef686a3b3beed44f33bb2060a1cb274943aa39c47053273d7b7e5a56f4bb7cb4'
ROUTE07 = '2fe69411ebbe34382318079ac9fb85cfd372442447c5e53f5133eadc7ee6f8e0'

def validate_family(lineage, pin):
    pinned(pin)
    need(provenance(lineage)==pin)
    old=lineage['old']
    need(old['registry']=='499e87257d232886a342b88a1233a7d639c3a1781148d60ee62ae6a28c5f135d')
    need(old['binding']=='02c6306ffc41c221728e22bf7eb81eaabcbe23df3d5135d6d2cca2b3f0866593')
    six,seven,eight=[lineage['seeds'][str(s)] for s in SEEDS]
    from .origin23 import profile
    need(seven['manifest']==MANIFEST and six['storage']==seven['storage']=='local')
    profile(eight)
    need((seven['start'],seven['ticket'],seven['registry'],seven['binding'])==(START07,TICKET07,REG07,BIND07))
    need(seven['assignment']==ASSIGN07 and seven['ticket_route']==ROUTE07)
    need(seven['roots'][0]==six['roots'][0])
    need(len({tuple(z['roots'][1]) for z in (six,seven,eight)})==3)
    need(eight['previous']=={k:seven[k] for k in ('ticket','complete','start','binding','provenance')} |
         dict(outer=seven['outer_exit'],close=seven['close_result'],route=ROUTE07))
    for z in (seven,eight):
        for k in ('provenance','ticket_route','binding','registry'):pinned(z[k])
    return pin

def accepted_seed(lineage, pin, s, ticket_bytes, start, end, records, g, verified):
    """records is a three-element sequence of original spawn/entered/exit/result objects.
    verified is the independently granted administrative projection for this seed.
    No B1 data is consumed to make the authentication comparison.
    """
    validate_family(lineage,pin)
    i=SEEDS.index(s)
    e=lineage['seeds'][str(s)]
    need(e['id']==g['attempt']==RUN[i] and e['ticket']==sha(ticket_bytes))
    t=json.loads(ticket_bytes)
    need(canonical(t)==ticket_bytes and t['id']==RUN[i])
    need(proof_hash(start)==e['start'] and len(records)==3)
    need(t['wave']==(list(SEEDS) if i==0 else [s]))
    for k in ('roots','manifest','assignment','registry'):need(t[k]==e[k])
    need(e['outer_rc']==verified['outer_rc']==(1 if i==0 else 0))
    need(verified['outer_exit']==e['outer_exit'] and verified['B1_rc']==records[2]['exit']['rc']==0)
    need(verified['B1_readback'] is True and verified['B2_independent'] is True)
    need(verified['B1_build']==verified['B2_build']==e['build']==g['build'])
    need(start['seeds']==t['wave'] and start['ticket']==e['ticket'])
    need(start['roots']==e['roots'] and start['manifest']==e['manifest'])
    if i==0:
        need(end is None and e['complete'] is None)
        receipts=verified['06_receipts']
        need(proof_hash(receipts)==lineage['old']['06_receipts'])
    else:
        need(proof_hash(end)==e['complete'] and t['seed']==s)
        need(t['b2']['complete']==COMPLETE_B2 and t['b2']['build']==e['build'])
        need(t['owner']==lineage['owner'] and t['request']==lineage['approval'])
        need(t['route']==e['ticket_route']==start['route']==end['route'])
        need(end['assignment']==t['assignment'] and t['attempts']==1)
        for k in ('ticket','manifest','seeds','roots'):need(end[k]==start[k])
        receipts=end['receipts']
        history=t['history']
        if i==1:
            old=lineage['old']
            need(t['split'] is False and t['previous'] is None)
            for k in ('roots','ticket','assignment','start','registry','binding'):need(history[k]==old[k])
            need(proof_hash(history['orphan'])==old['orphan_identity'])
            need(tuple(r[-1] for r in history['lanes'])==PREFIX_SHA)
            need(tuple(r[-2] for r in history['lanes'])==tuple(old['07_exits']))
        else:
            from .origin23 import profile, REVIEW
            name=profile(e)
            need(history==e['previous']==t['previous'] and t['review']==REVIEW)
            need(t['split'] is (name=='split') and t.get('storage','local')==e['storage'])
            if e['storage']=='full60':
                need(t['entries'] and len(t['entries'])==5858 and t['weight08']==WEIGHTS[s])
    need(set(receipts)=={f'{s}.{j}' for j in range(3)})
    result_hashes={}
    for j,r in enumerate(records):
        key=f'{s}.{j}'
        ex=r['exit'];obj=r['result'];m=obj['meta']
        need(m==r['spawn']==r['entered']['meta'] and m['parent']==start['pid'])
        need(m['pid']==ex['pid'] and m['ticket']==e['ticket'] and m['manifest']==e['manifest'])
        need(obj['seed']==s and m['card']==(CARDS[j] if j<2 else ''))
        need(ex['rc']==0 and receipts[key]==proof_hash(ex) and ex['result']==proof_hash(obj))
        result_hashes[key]=ex['result']
        if j<2:
            need(proof_hash(obj['build'])==e['build'] and obj['build']['weight']==WEIGHTS[s])
            need(obj['build']['generator']==ACT and obj['build']['dd01']==g['dd01'])
            need(obj['output']['assignment']==e['assignment'])
            need(obj['events']==['before_load','after_load','actual','end'])
            for phase in obj['events']:
                record=r[phase]
                need(proof_hash(record)==g['phases'][key][phase] and record['phase']==phase)
                need(record['pid']==m['pid'] and record['uuid']==m['card'])
                if phase in ('actual','end'):need(record['build']==obj['build'])
    need(result_hashes==verified['results'] and e['close_result']==result_hashes[f'{s}.2'])
    need(e['results_hash']==(proof_hash(result_hashes) if i else proof_hash(receipts)))
    out=records[2]['result']['output']
    if i:
        need(out['route']==e['ticket_route'] and out['predecessor']==t['history'])
        need(out['provenance']==e['provenance'])
        need(out['phases']==[g['phases'][f'{s}.{j}'][p] for j in (0,1) for p in ('actual','end')])
    a={k:e[k] for k in ('ticket','assignment','manifest','close_result','environment','build','start','roots','complete')}
    a.update(lineage=lineage,attempt=e['id'],seed=s,checkpoint_sha256=WEIGHTS[s],native=INDEX,actions=ACT,
             transfer_grant=g['transfer_grant'],transfer_code=g['transfer_code'],close=out)
    need(verify_anchor(a,s,pin)==out)
    return a

def local_source(cap,s,pipe,expected,anchor,raw,old_ticket,ticket,prefix_raw,receipts):
    """Use just the original authorized B3 native bytes and in-memory close evidence.
    Caller owns one grant, one physical traversal and one endpoint per seed.
    """
    from cl1306_keyan10.dense import storage as st,b12
    from .plan07 import propose
    need(sha(raw)==INDEX)
    validate_family(anchor['lineage'],expected)
    need(proof_hash(ticket)==anchor['ticket'])
    plan=b12.layout(raw)
    i=SEEDS.index(s)
    old=None
    if i<2:
        need(proof_hash(old_ticket)==anchor['lineage']['old']['ticket'])
        old,used=st.placement(plan,[st.Budget(**v) for v in old_ticket['budgets']],SEEDS)
        need(list(used)==old_ticket['used'])
    if i==0:
        entries=old
    elif i==1:
        _,r=propose(old,prefix_raw)
        need(st.digest(r)==ticket['route']==ROUTE07)
        entries=tuple(k[1] for k in r)
    else:
        if ticket['split']:
            entries,used=st.placement(plan,[st.Budget(**v) for v in ticket['budgets']],(s,))
            need(list(used)==ticket['used'])
        else:
            entries=tuple((idx,start,n,c,1) for idx,_,start,n,c in plan)
            need(ticket['used']==[0,19296333824])
        need(st.digest(tuple(('new',e,None) for e in entries))==ticket['route'])
    if s==SEEDS[2] and anchor['lineage']['seeds'][str(s)]['storage']=='full60':
        from .origin23 import ArchiveSource
        need(ticket['entries']==list(map(list,entries)) and not ticket['split'])
        return ArchiveSource(cap,s,pipe,expected,anchor,raw,old,entries,prefix_raw,receipts)
    return LocalSource(cap,s,pipe,expected,anchor,raw,old,entries,prefix_raw,receipts)
