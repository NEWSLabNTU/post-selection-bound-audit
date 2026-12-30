"""Synthetic inputs only. No production software imports or remote entry."""
from pathlib import Path
import hashlib,importlib.util,json,copy
root=Path(__file__).parent
spec=importlib.util.spec_from_file_location('links',root/'links.py')
L=importlib.util.module_from_spec(spec)
def check(name,observed,expected):
    print(name,'observed=',observed,'expected=',expected,flush=True)
    if observed!=expected: raise SystemExit(2)
check('module',hashlib.sha256((root/'links.py').read_bytes()).hexdigest(),
      '93aabd7516c7718387de2cfb8624d2ac0e8019a0ec6f366e8ada901709ad0af5')
spec.loader.exec_module(L)
wire=L.wire
H=L.ident
seeds=L.SEEDS
def tok(x):return H(['fiction',str(x)])
def fake():
    a={k:tok(k) for k in ('plan','activation','session','reader','worker','tree','code',
                            'registrar','provider','layout','complete','writer')}
    a.update(attempt=L.ATTEMPT,stage='B3-intake',pid=42)
    src={};cert={};rcs={};a['seeds']={}
    cfg=tok('cfg')
    for k in seeds:
        z={n:tok((n,k)) for n in L.SEED_FIELDS}
        b=dict(seed=int(k),payload=tok('file'+k),footer=tok('foot'+k),index=tok('idx'+k),
               manifest=tok('manifest'+k),intake=z['intake'])
        z['ack']=H(b)
        src[k]=dict(seed=int(k),stage=a['stage'],step='ack-sent',plan=a['plan'],body=b,hash=H(b))
        a['seeds'][k]=z
        cert[k]=dict(seed=int(k),seed_sha=tok('seed'+k),rows=tok('rows'+k),components=tok('comps'+k))
        rcs[k]=dict(attempt=L.ATTEMPT,grant=a['reader'],config=cfg,previous=tok('before'+k),
                    stage='closed-'+k,body=cert[k]['seed_sha'])
    c=dict(attempt=L.ATTEMPT,reader=a['reader'],configuration=cfg,writer=a['writer'],members=cert)
    a['existing_members_pin']=H(c)
    s=dict(attempt=L.ATTEMPT,host='241',session=a['session'],pid=42,
           activation=a['activation'],entry=a['worker'],code=a['code'],layout=a['layout'],
           provider_code=a['provider'],configuration=cfg,sources={k:tok('source'+k) for k in seeds})
    g=dict(attempt=L.ATTEMPT,model='DenseTNT',scope='T1',private_scope='T1',
           sessions={'241':a['session']},configuration=cfg,facts={'241':H(s)},tree=a['tree'],
           registrar=a['registrar'],layout=a['layout'],provider_code=a['provider'],activation=a['activation'])
    j=dict(reader=a['reader'],both=['118','241'],grant=H(g))
    a['go']=H(j)
    return a,src,c,rcs,s,g,j

def run(change):
    a,q,c,y,s,g,j=fake()
    first,k,last=seeds
    bad=tok('other')
    if change=='missing-attestation': del a['existing_members_pin']
    if change=='ack-one-seed':q[k]['seed']=int(first)
    if change=='ack-body-seed':q[k]['body']['seed']=int(first)
    if change=='ack-intake':q[k]['body']['intake']=bad
    if change=='ack-payload':q[k]['body']['payload']=bad
    if change=='ack-plan':q[k]['plan']=bad
    if change=='ack-stage':q[k]['stage']='B3-source'
    if change=='ack-kind':q[k]['step']='intake-verified'
    if change=='ack-extra':q[k]['body']['surplus']=bad
    if change=='ack-substitute':q[k]=copy.deepcopy(q[first])
    if change=='ack-own-hash':q[k]['hash']=bad
    if change in ('ack-body-seed','ack-intake','ack-payload','ack-extra'):
        q[k]['hash']=H(q[k]['body'])
    if change=='wrong-member-key': c['members'][k]['seed']=int(first)
    if change=='wrong-attested-version':c['writer']=bad
    if change=='wrong-member-content':c['members'][k]['rows']=bad
    if change=='wrong-component':c['members'][k]['components']=bad
    if change=='closed-other-seed':y[k]['stage']='closed-'+last
    if change=='closed-other-body':y[k]['body']=bad
    if change=='closed-other-grant':y[k]['grant']=bad
    if change=='closed-other-config':y[k]['config']=bad
    if change=='closed-other-attempt':y[k]['attempt']='OTHER'
    if change=='image':s['code']=bad
    if change=='session':s['session']=bad
    if change=='entry':s['entry']=bad
    if change=='pid':s['pid']=43
    if change=='fact-source': del s['sources'][last]
    if change=='configuration':s['configuration']=bad
    if change=='scope':g['scope']='E9'
    if change=='registrar':g['registrar']=bad
    if change=='layout':g['layout']=bad
    if change=='build':g['tree']=bad
    if change=='activation':g['activation']=bad
    if change=='reader':j['reader']=bad
    # Re-sign the synthetic transport to isolate mismatch vs the independent version map.
    g['facts']['241']=H(s);j['grant']=H(g);a['go']=H(j)
    if change=='unsigned-replacement':s['entry']=bad
    called=[]
    def take(tag,seed):
        called.append((tag,seed))
        if tag=='ack-sent':
            if seed==int(k) and change=='ack-missing':return None
            b=wire(q[str(seed)])
            if seed==int(k) and change=='ack-duplicate-key':return b'{"seed":0,'+b[1:]
            if seed==int(k) and change=='ack-oversize':return b+b' '*65536
            return b
        if tag=='closed':return wire(y[str(seed)])
        raise SystemExit('unexpected provider')
    where='init'
    try:
        pc=L.Local(wire(a),bad if change=='root-pin' else H(a))
        where='ledger'
        pc.intake(take)
        if change=='second-call':pc.intake(take)
        where='deploy'
        pc.deployment(wire(j),wire(g),wire(s))
        where='members'
        pc.members(wire(c),take)
        res=pc.status()
        if not all(v==dict(ledger='HISTORICAL_STREAM_REFERENCE',image='START_BOUND',
                   member='ARCHIVED_ADMIN_MAP_ONLY',arm_contract='UNVERIFIED',
                   actual_gates='UNVERIFIED') for v in res.values()):raise SystemExit('false extension')
        if called!=[(tag,int(k)) for tag in ('ack-sent','closed') for k in seeds]:
            raise SystemExit('count')
        return 'accept'
    except L.Refuse:
        if len(called)!=len(set(called)):raise SystemExit('repeated handle')
        if change=='missing-attestation' and len(called)!=3:raise SystemExit('attempt without authority')
        if where!='init':
            original=list(called)
            try:pc.intake(take)
            except L.Refuse:pass
            else:raise SystemExit('unlocked')
            if called!=original:raise SystemExit('provider repeated')
            if any(v['actual_gates']!='UNVERIFIED' for v in pc.status().values()):raise SystemExit('inferred')
        return where
cases={'accept':'normal','init':'root-pin','ledger':'ack-one-seed ack-body-seed ack-intake ack-payload ack-plan ack-stage ack-kind ack-extra ack-substitute ack-own-hash ack-missing ack-duplicate-key ack-oversize second-call',
'deploy':'image session entry pid fact-source configuration scope registrar layout build activation reader unsigned-replacement',
'members':'missing-attestation wrong-member-key wrong-attested-version wrong-member-content wrong-component closed-other-seed closed-other-body closed-other-grant closed-other-config closed-other-attempt'}
for expected,tests in cases.items():
    for t in tests.split():check(t,run(t),expected)
print('cases',sum(len(g.split()) for g in cases.values()))
