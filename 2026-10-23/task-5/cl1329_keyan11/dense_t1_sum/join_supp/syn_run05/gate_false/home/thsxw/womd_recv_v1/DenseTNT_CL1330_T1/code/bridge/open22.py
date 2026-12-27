"""B3 on 118 after the original Stage claim only. No private-table access.
Use the same order and unchanged Source body to project only 30 frames.
"""
import os,json
from .origin import MAIN, VOL, WINDOWS, data, document, canonical
from .transfer import need, sha, pinned, INDEX, B1, SEEDS
from .lineage22 import RUN, PREFIX_SHA, proof_hash
from .anchors22 import accepted_seed, local_source, validate_family, CARDS
from .reader import ident

def project(g,v,ticket_bytes,start,end,records,expected):
    # The trusted origin grant supplies independent administrative pins.
    s=g['seed']
    line=g['lineage']
    validate_family(line,expected)
    e=line['seeds'][str(s)]
    need(ident(g)==v['origin'] and v['family']==expected)
    for k in ('ticket','complete','outer_exit','start','build','environment','manifest'):
        need(e[k]==g[k])
    need(g['ticket']==v['ticket'] and g['complete']==v['complete'] and tuple(g['devices'])==CARDS)
    need(v['B1_receipt']==e['close_result'] and g['outer_exit']==v['outer_exit'])
    return accepted_seed(line,expected,s,ticket_bytes,start,end,records,g,v)

def open_local(cap,s,pipe):
    need(cap.role=='B3-source' and s==cap.current and cap.ch is pipe)
    need(('producer-evidence-and-source-lease',s) in cap.claimed)
    g=cap.verified_grant(cap.role,s,B1)
    v=cap.reg.e['closes'][str(s)]
    pin=cap.p['B1_closes']
    line=g['lineage']
    validate_family(line,pin)
    i=SEEDS.index(s)
    if i==0:
        from .origin23 import admin
        admin(line)
    e=line['seeds'][str(s)]
    root=VOL/RUN[i] if i else MAIN[0]
    issue=root/('issue' if i else 'issue-initial')
    folder=root/'all'
    raw_t=data(root/(e['ticket']+'.json'),e['ticket'])
    ticket=json.loads(raw_t)
    start=document(folder/'start',e['start'])
    need(data(issue/'rc',e['outer_exit'])==(b'0\n' if i else b'1\n'))
    need(not os.path.lexists(folder/'YIELD'))
    if i:
        need(not os.path.lexists(folder/'STOP'))
        end=document(folder/'complete',e['complete'])
        data(root/'reservation',e['registry'])
        b=document(root/'binding',e['binding'])
        need(b['ticket']==e['ticket'] and b['cmdsha']==start['outer']==data(issue/'cmd').split()[0].decode())
        need(b['manifest']==e['manifest'] and b['registry']==e['registry'])
        receipts=end['receipts']
    else:
        need(not os.path.lexists(folder/'complete'))
        end=None
        receipts=v['06_receipts']
        data(folder/'STOP',line['old']['stop'])
        for j,h in enumerate(line['old']['07_exits']):
            x=document(folder/f'20261007.{j}'/'exit',h)
            need(x['rc']==1 and x['result'] is None)
    records=[]
    for j in range(3):
        k=f'{s}.{j}'
        w=folder/k
        ex=document(w/'exit',receipts[k])
        need(ex['rc']==0 and ex['result']==v['results'][k])
        obj=document(w/'result',ex['result'])
        record=dict(exit=ex,result=obj,spawn=document(w/'spawn'),entered=document(w/'entered'))
        if j<2:
            for phase in ('before_load','after_load','actual','end'):
                record[phase]=document(w/phase,g['phases'][k][phase])
        records.append(record)
    anchor=project(g,v,raw_t,start,end,records,pin)
    need(ident(anchor)==cap.p['anchors'][str(s)])
    old_t=None
    prefix=None
    if not i:
        from cl1306_keyan10.dense import storage as st
        old_t=ticket
        windows=[]
        for j in (0,1):
            raw=data(folder/f'{s}.{j}'/'windows')
            rows=[json.loads(l) for l in raw.splitlines()]
            need(raw==b''.join(canonical(r)+b'\n' for r in rows))
            need(st.digest(rows)==records[j]['result']['output']['receipts'])
            need(all(r['placement'][3]==CARDS[j] for r in rows))
            windows.extend(rows)
        windows.sort(key=lambda r:r['placement'][0])
    else:
        windows=document(folder/f'{s}.2'/'provenance',e['provenance'])
        if i==1:
            oldh=line['old']['ticket']
            old_t=document(MAIN[0]/(oldh+'.json'),oldh)
            prefix=[data(MAIN[0]/'all'/f'{s}.{j}'/'windows',h) for j,h in enumerate(PREFIX_SHA)]
    raw=data(WINDOWS,INDEX)
    return local_source(cap,s,pipe,pin,anchor,raw,old_t,ticket,prefix,windows)
