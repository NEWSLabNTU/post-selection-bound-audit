"""Original-domain E9 only. No secrets or calibration values in exported facts."""
import os,time
from profile13 import need,ident,pinned
from registry_ab import A,I,B,prior,folder,write_once
from binding14 import prefix,journal
from bridge import parent19,admission
from bridge.transfer import SEEDS,B2,START_B2,COMPLETE_B2,ACT,WEIGHTS,sha
from bridge.controller import KEYS
from bridge.lineage22 import CARDS,proof_hash as H
from bridge.origin import TRAIN,document,data
import activation24 as ac
REF='4e9f6b40aadf9dcd3c115b975b289f64f4d1136d9b6e62786b22bd967fc781bb'
LINKS='11c599a07895c0ffefb5db11d11a41fda7499086f7671cd659bbd5e09e3d82bd'
S,T,R='B2-private-link','table-consumer','reader-input'
HOST={S:'118',T:'241',R:'241'}
def origin118(ab):
    # Metadata only. Do not call binding() or open any NPZ in this phase.
    need(ident(prior(ab,'closed24'))==ac.SRC)
    d=prior(ab,prefix(A)+'dossier');p=d['plan']
    need(ident(d)==prior(ab,prefix(A)+'parent')['pin'])
    need(prior(ab,'closed24')['end']['result']['plan']==ident(p))
    journal(ab,A)
    j=os.open('DenseTNT-CL1312-'+A,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=ab)
    try:acks={k:prior(j,k+'-acknowledged') for k in KEYS}
    finally:os.close(j)
    f=TRAIN/'all'
    a=document(f/'start',START_B2);z=document(f/'complete',COMPLETE_B2)
    need(a['ticket']==z['ticket'] and a['manifest']==z['manifest']==B2)
    need(data(TRAIN/'issue-initial/rc')==b'0\n' and not any(os.path.lexists(f/n) for n in ('STOP','YIELD')))
    out={}
    for s in SEEDS:
        k=str(s);c=d['evidence']['closes'][k]
        ack=acks[k]
        need(ack['stage']==A and ack['seed']==s and ack['step']=='acknowledged')
        need(ack['plan']==ident(p) and ack['hash']==ident(ack['body']))
        results={};phases={}
        for lane in (0,2):
            tag=k+'.'+str(lane);w=f/tag
            rec={n:document(w/n) for n in ('exit','result','spawn','entered')}
            results[tag]=H(rec)
            rc=rec['exit'];r=rec['result'];m=rec['spawn'];o=r['output']
            need(H(rc)==z['receipts'][tag] and rc['result']==H(r) and rc['rc']==0)
            need(m==r['meta']==rec['entered']['meta'] and m['pid']==rc['pid'] and m['parent']==a['pid'])
            need(m['ticket']==a['ticket'] and m['manifest']==B2 and r['seed']==s)
            need(m['card']==(CARDS[0] if lane==0 else ''))
            need(r['build']['weight']==WEIGHTS[s] and r['build']['generator']==ACT)
            if lane==0:
                need(o['bytes']==36854*5845 and r['events']==['before_load','after_load','actual','end'])
                build=H(r['build']);dd=r['build']['dd01'];pred=o['sha']
                phases[tag]={}
                for event in r['events']:
                    raw=data(w/event);v=document_bytes(raw)
                    need(v['pid']==m['pid'] and v['uuid']==CARDS[0] and v['phase']==event)
                    if event in ('actual','end'):need(v['build']==r['build'])
                    phases[tag][event]=sha(raw)
            else:
                need(o['prediction']==pred and o['independent'] is True and r['build']['dd01']==dd)
                close=rc['result'];table=o['table']
        admin=H([START_B2,COMPLETE_B2,results])
        need(admin==c['B2_admin'] and build==c['B2_build']==c['B1_build'])
        for h in (table,close,build,dd,a['ticket'],pred):pinned(h)
        g=dict(seed=s,attempt='DT-B2-CL1307-a02',ticket=a['ticket'],start=START_B2,complete=COMPLETE_B2,
               outer_exit=sha(b'0\n'),build=build,dd01=dd,environment=H(phases),devices=list(CARDS),phases=phases)
        out[k]=dict(grant=g,close=close,table=table,B2_admin=admin,ack=ack['hash'],anchor=p['anchors'][k])
    return out
def document_bytes(raw):
    import json
    return json.loads(raw)

def receiver241(ab,activation):
    event=prior(ab,ac.ACTIVE)
    need(ident(event)==activation and event['intent']==ident(prior(ab,ac.CLAIM)))
    binding,p,basis,z,records,acks=ac.original(ab)
    need(event['binding']==binding and event['source']=='unified-B' and event['private'] is event['scoring'] is False)
    need(ident(records[ac.CLOSE])==ac.CLOSE)
    return event,p,basis,z,records,acks

def plans(g,pin,facts,configuration):
    need(ident(g)==pin and g['owner']==g['ruling']==ac.OWNER24 and g['B5']==ac.RESULT)
    need(g['scope']=='E9' and g['refs']==REF and g['links']==LINKS and g['request']==ac.REQUEST24)
    need(g['attempt'] and time.time()<g['handoff_by']<g['expires_ns']/1e9)
    pinned(configuration)
    for key in ('activation','review','numeric','coverage_code'):pinned(g[key])
    l,r=facts['118'],facts['241']
    for host,v in facts.items():
        need(v['host']==host and v['attempt']==g['attempt'] and v['activation']==g['activation'])
        need(ident(v)==g['facts'][host] and v['pairs']==g['pairs'] and v['seconds']==g['seconds'])
        need(v['issued_at']+g['seconds']>=g['handoff_by'])
    event=r['event'];binding=event['binding']
    need(ident(event)==g['activation'] and binding['owner']==ac.OWNER24 and binding['B5']==ac.RESULT)
    need(binding['B4']==ac.P4 and binding['close']==ac.CLOSE and binding['B3']==ac.P3)
    need(r['numeric']==g['numeric'] and r['oracle']==g['coverage_code'])
    rows=l['rows'];need(set(rows)==set(binding['seeds'])==set(KEYS))
    for k,o in rows.items():
        w=binding['seeds'][k]
        need(all(o[n]==w[n] for n in ('B2_admin','ack','anchor')))
        need(o['grant']['build']==w['build'] and o['grant']['seed']==int(k))
    c19=dict(owner=parent19.OWNER,check=parent19.CHECK,sealed=parent19.SEALED,scope='E9',
             public={k:[f['offers'][k] for f in (l,r)] for k in KEYS},expiry=g['handoff_by'],seconds=g['seconds'])
    common=dict(scope='E9',model='DenseTNT',reader_scope='E9',configuration=configuration,refs=REF,
                pair=g['pairs'],pins=admission.PINS,weights={str(s):WEIGHTS[s] for s in SEEDS},seeds=list(SEEDS),
                through_B3=False,payload_only='restricted-calibration',transport='DenseTNT-C18-pc-memory',
                direct=False,pc_persist=False,pc_decrypt=False,public_check=parent19.CHECK,c19=c19,
                builds={k:o['grant']['build'] for k,o in rows.items()},
                main_builds={k:w['build'] for k,w in binding['seeds'].items()},
                tables={k:o['table'] for k,o in rows.items()},closes={k:o['close'] for k,o in rows.items()},
                max_table_bytes=parent19.MAX_NPZ,authority=pin,review=g['review'],chain=ident(binding))
    def plan(role,v):
        return dict(common,stage=role,host=v['host'],attempt=g['attempt']+'/'+role,
                    host_identity=v['host_identity'],entry=v['entry'],code=v['code'],
                    environment=v['environment'],evidence=ident(v))
    source=plan(S,l);target=plan(T,r)
    source['origin']={k:o['grant'] for k,o in rows.items()}
    reading=dict(model='DenseTNT',scope='E9',attempt=g['attempt'],configuration=configuration,table_plan=ident(target),
                 B1_closes=binding['B1_closes'],B4=ac.CLOSE,B5=ac.RESULT,ruling=ac.OWNER24,activation=g['activation'],
                 anchors={k:v['anchor'] for k,v in binding['seeds'].items()},
                 intakes={k:v['intake'] for k,v in binding['seeds'].items()})
    return source,target,reading
