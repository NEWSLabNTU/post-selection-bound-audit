"""Future original-domain T1 only. No secrets or calibration values in exported facts."""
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
LINKS='de7e319f8eae74f14d1d55deb6d2568902be9be2f687d74f7aa41f1cfeb7fd8a'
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
    need(ident(g)==pin and g['owner']==g['ruling']!=ac.OWNER24 and g['B5']==ac.RESULT)
    need(g['scope']=='T1' and g['refs']==REF and g['links']==LINKS and g['request']!=ac.REQUEST24)
    need(g['attempt'] and time.time()<g['handoff_by']<g['expires_ns']/1e9)
    pinned(configuration)
    need(configuration==g['configuration'] and g['activation']==ACTIVE_T1)
    need(g['K6_groups']==107 and g['K6_decision']=='accepted' and g['private_scope']=='T1')
    need(g['accepted_K6']!=g['T1_private'] and g['prior']=='unspent')
    need(g['layout']==LAYOUT_T1 and len(set(g['pairs'].values()))==3 and set(g['pairs'])==set(KEYS))
    for k in ('owner','request','accepted_K6','T1_private','provider_code','registrar'):pinned(g[k])
    for key in ('activation','review','layout','provider_code'):pinned(g[key])
    l,r=facts['118'],facts['241']
    for host,v in facts.items():
        need(v['host']==host and v['attempt']==g['attempt'] and v['activation']==g['activation'])
        need(ident(v)==g['facts'][host] and v['pairs']==g['pairs'] and v['seconds']==g['seconds'])
        need(v['issued_at']+g['seconds']>=g['handoff_by'])
    event=r['event'];binding=event['binding']
    need(ident(event)==g['activation'] and binding['owner']==ac.OWNER24 and binding['B5']==ac.RESULT)
    need(binding['B4']==ac.P4 and binding['close']==ac.CLOSE and binding['B3']==ac.P3)
    need(r['layout']==g['layout'] and r['provider_code']==g['provider_code'])
    rows=l['rows'];need(set(rows)==set(binding['seeds'])==set(KEYS))
    for k,o in rows.items():
        w=binding['seeds'][k]
        need(all(o[n]==w[n] for n in ('B2_admin','ack','anchor')))
        need(o['grant']['build']==w['build'] and o['grant']['seed']==int(k))
    c19=dict(owner=parent19.OWNER,check=parent19.CHECK,sealed=parent19.SEALED,scope='T1',
             public={k:[f['offers'][k] for f in (l,r)] for k in KEYS},expiry=g['handoff_by'],seconds=g['seconds'])
    common=dict(scope='T1',model='DenseTNT',reader_scope='T1',configuration=configuration,refs=REF,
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
    reading=dict(model='DenseTNT',scope='T1',attempt=g['attempt'],configuration=configuration,table_plan=ident(target),
                 B1_closes=binding['B1_closes'],B4=ac.CLOSE,B5=ac.RESULT,ruling=g['ruling'],activation=g['activation'],
                 anchors={k:v['anchor'] for k,v in binding['seeds'].items()},
                 intakes={k:v['intake'] for k,v in binding['seeds'].items()})
    return source,target,reading

ACTIVE_T1='d8c5308d5bdbe838d547615d78c3e148864661fa21217be7cc6749453ca8bacb'
LAYOUT_T1='14ce4545b25aac7713fb4156a70e476b912d1f14fba5f7ddbc7ac7f4379ac8c8'
def configuration(approval,p,basis,close,main):
    # Authenticated original B4 and separately approved T1 facts before any grant.
    from pathlib import Path
    import json
    need(approval['ruling']!=ac.OWNER24 and approval['accepted_K6']!=approval['T1_private'])
    for key in ('ruling','accepted_K6','T1_private'):pinned(approval[key])
    need(ident(close)==ac.CLOSE and close['plan']==ident(p) and close['basis']==ident(basis)==p['basis'])
    need(basis['model']=='DenseTNT' and close['anchors']==p['anchors'] and close['intakes']==p['intakes'])
    raw=Path(main.__file__).with_name('train_refs.json').read_bytes()
    need(sha(raw)==REF and json.loads(raw)['family']==p['B1_closes'])
    return dict(basis,scope='T1',train_sha=REF,source=ACTIVE_T1,clearance=approval['ruling'],
                positive_control=approval['accepted_K6'],code=main.code(),ledgers=close['ledgers'])

def reconcile(transport,tx_pin,reader,reader_pin,approval,triple,obs):
    # Separate authenticated transport then reader grants. No self-referential hashes.
    need(ident(transport)==tx_pin and ident(reader)==reader_pin and tx_pin!=reader_pin)
    need(reader['transport']==tx_pin and reader['plans']==list(map(ident,triple)))
    need(reader['observed']==ident(obs) and reader['approval']==ident(approval))
    for k in ('owner','ruling','request','activation','attempt','configuration','scope','model','layout',
              'T1_private','accepted_K6','K6_groups','K6_decision','private_scope',
              'provider_code','registrar','expires_ns','B5'):
        need(transport[k]==reader[k])
    for k in ('ruling','accepted_K6','T1_private'):need(reader[k]==approval[k])
    need(reader['model']=='DenseTNT' and reader['scope']=='T1')
    need(triple[0]['authority']==triple[1]['authority']==tx_pin)
    need(triple[2]['ruling']==approval['ruling']==reader['owner']!=ac.OWNER24)
    return True
