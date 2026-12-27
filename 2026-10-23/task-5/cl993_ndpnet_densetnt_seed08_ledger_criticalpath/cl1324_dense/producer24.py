"""118 only. Administrative record projection, never open payloads, native index or tables."""
import json,os
from bridge.lineage22 import RUN,EXITS,CARDS,PREFIX_SHA,OWNER,REQUEST,proof_hash as H,provenance
from bridge.transfer import B1,B2,START_B1,START_B2,COMPLETE_B2,SEEDS,INDEX,ACT,WEIGHTS,sha
from bridge.origin import MAIN,VOL,TRAIN,canonical,data,document
from bridge import origin23 as auto
from profile13 import ident,need,pinned
from site22 import anchor_pin
from cl1306_keyan10.dense.storage import digest
def record(w):
    o={k:document(w/k) for k in ('exit','result','spawn','entered')}
    need(o['exit']['result']==H(o['result']) and o['exit']['rc']==0)
    return o
def b2(s):
    f=TRAIN/'all'
    a=document(f/'start',START_B2)
    z=document(f/'complete',COMPLETE_B2)
    need(a['manifest']==z['manifest']==B2 and a['ticket']==z['ticket'])
    need(data(TRAIN/'issue-initial/rc')==b'0\n' and not any(os.path.lexists(f/n) for n in ('STOP','YIELD')))
    out={}
    for j in (0,2):
        k=f'{s}.{j}'
        r=record(f/k)
        m=r['spawn']
        need(m==r['entered']['meta']==r['result']['meta'] and m['pid']==r['exit']['pid'])
        need(m['ticket']==a['ticket'] and m['parent']==a['pid'] and m['manifest']==B2)
        need(m['card']==(CARDS[0] if j==0 else '') and r['result']['seed']==s)
        need(z['receipts'][k]==H(r['exit']))
        out[k]=H(r)
        o=r['result']['output']
        if j==0:
            need(r['result']['events']==['before_load','after_load','actual','end'] and o['bytes']==36854*5845)
            build=H(r['result']['build'])
            prediction=o['sha']
            pinned(prediction)
        else:
            need(o['independent'] is True and o['prediction']==prediction)
            pinned(o['table'])
    return build,H([START_B2,COMPLETE_B2,out])

def facts(grant,code):
    line=dict(owner=OWNER,approval=REQUEST,B2=B2,B2_complete=COMPLETE_B2,seeds={})
    stack={}
    for i,s in enumerate(SEEDS):
        k=str(s)
        rt=VOL/RUN[i] if i else MAIN[0]
        f=rt/'all'
        issue=rt/('issue' if i else 'issue-initial')
        a=document(f/'start',None if i else START_B1)
        pinned(a['ticket'])
        tb=data(rt/(a['ticket']+'.json'),a['ticket'])
        t=json.loads(tb)
        z=document(f/'complete') if i else None
        need(not os.path.lexists(f/'YIELD') and not os.path.lexists(f/('STOP' if i else 'complete')))
        outer=data(issue/'rc')
        need(outer==(b'0\n' if i else b'1\n'))
        records=[];ph={};results={};receipts={};rows=[]
        for j in range(3):
            u=f'{s}.{j}'; w=f/u
            r=record(w)
            receipts[u]=H(r['exit']);results[u]=r['exit']['result']
            if j<2:
                ph[u]={}
                for step in ('before_load','after_load','actual','end'):
                    r[step]=document(w/step)
                    ph[u][step]=H(r[step])
                if not i:
                    raw=data(w/'windows')
                    lane=[json.loads(v) for v in raw.splitlines()]
                    need(raw==b''.join(canonical(v)+b'\n' for v in lane))
                    need(digest(lane)==r['result']['output']['receipts'])
                    rows.extend(lane)
            records.append(r)
        out=records[2]['result']['output']
        if i:
            rows=document(f/(k+'.2')/'provenance',out['provenance'])
            need(H(rows)==out['provenance'])
        else:
            rows.sort(key=lambda v:v['placement'][0])
            need(data(f/'STOP',EXITS[1]))
            for j,h in enumerate(EXITS):need(document(f/f'20261007.{j}'/'exit',h)['rc']==1)
        need(len(rows)==5858 and digest(rows)==out['receipts'])
        route=[]
        for ix,v in enumerate(rows):
            n,start,count,card,disk=v['placement']
            run=v['attempt'] if i else RUN[0]
            need(n==ix and v['seed']==s and card in CARDS and disk in (0,1))
            need(run==RUN[i] or (i==1 and run==RUN[0]))
            need(v['assignment']==(t if run==RUN[i] else t['history'])['assignment'])
            route.append((run,disk,n,start,count,card,v['assignment'],v['sha256']))
        b,admin=b2(s)
        build=records[0]['result']['build']
        need(b==H(build)==H(records[1]['result']['build']))
        e=dict(id=RUN[i],seed=s,weight=WEIGHTS[s],native=INDEX,actions=ACT,build=b,B2_build=b,
               devices=list(CARDS),exits=[r['exit']['rc'] for r in records],independent=True,
               ticket=a['ticket'],manifest=t['manifest'],start=H(a),assignment=t['assignment'],
               roots=t['roots'],roots_hash=H(t['roots']),registry=t['registry'],storage='local',
               outer_rc=int(outer),outer_exit=sha(outer),complete=H(z) if i else None,
               close_result=results[k+'.2'],close_hash=H(out),environment=H(ph),routing=H(route),
               results_hash=H(results if i else receipts))
        if i:
            data(rt/'reservation',t['registry'])
            binding=document(rt/'binding')
            need(binding['ticket']==a['ticket'] and binding['registry']==t['registry'])
            need(binding['cmdsha']==a['outer']==data(issue/'cmd').split()[0].decode())
            e.update(provenance=out['provenance'],binding=H(binding),ticket_route=t['route'])
        if i==1:
            h=t['history']
            old={n:h[n] for n in ('ticket','assignment','start','registry','binding','roots')}
            old.update(id=RUN[0],manifest=B1,stop=EXITS[1],prefix_sha=list(PREFIX_SHA),complete=None,
                       outer_rc=1,outer_exit=sha(b'1\n'),orphan_identity=H(h['orphan']))
            old['06_receipts']=line['seeds']['20261006']['results_hash']
            old['07_exits']=list(EXITS)
            line['old']=old
        if i==2:
            e.update(previous=t['previous'],relay=dict(kit=auto.KIT,review=auto.REVIEW,branch='split',
              catalogue=None,accepted07='cb703a1290a6861511cb3b5946478393ab6a17030e572dbb88eba2d73b6b6ecc',
              choice='bb4d01b795ea57022165f31e6394e10c37a81d149c3748b044d831d103a9cf49',
              accepted08='a3f25d666fc5041d0ae5c67579f3f1cf9787d827d6bb3e9c579dcc42d1496189',
              **{'issue.intent':'701cc8f86f7035cf564d867cd414f82d4abc76afbdeb0604eb0fe6a9c67a5672'}))
        line['seeds'][k]=e
        stack[k]=(tb,a,z,records,ph,results,receipts,admin,build['dd01'])
    prev=line['old']
    for e in line['seeds'].values():
        e['predecessor']=H(prev)
        prev=e
    family=provenance(line)
    auto.admin(line)
    origin={};closes={}
    for k,e in line['seeds'].items():
        tb,a,z,records,ph,results,receipts,admin,dd=stack[k]
        g={n:e[n] for n in ('seed','devices','manifest','ticket','complete','start','build','environment','outer_exit')}
        g.update(attempt=e['id'],lineage=line,dd01=dd,phases=ph,transfer_grant=grant,transfer_code=code)
        v={n:e[n] for n in ('outer_rc','outer_exit','ticket','complete','B2_build')}
        v.update(B1_build=e['build'],family=family,B1_rc=0,B2_rc=0,B1_readback=True,B2_independent=True,
                 B1_receipt=e['close_result'],B2_admin=admin,results=results,origin=ident(g))
        if not z:v['06_receipts']=receipts
        v['anchor']=anchor_pin(g,tb,a,z,records,v,family)
        closes[k]=v;origin[k]=g
    return origin,closes
