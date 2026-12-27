'''Pure byte assembly ONLY inside the independently authenticated 241 CPU issuer.
No filesystem, registration, imports from the reader, CLI, signature or trigger.
order is the verified independent order before grant and child registration.
Caller authenticates all decisions, checks and evidence before calling build.
Pass the pinned original received.json, WF21.json and WF21_static.json bytes.
'''
import hashlib,json,re,time
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(o):return (json.dumps(o,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def need(x):
    if not x:raise ValueError('WF grant hold')
def pin(h):return type(h)==str and re.fullmatch('[0-9a-f]{64}',h) and len(set(h))>1
RUN='WF-MAIN-CL1313-a01'
OP='01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
HOST='newslab-server-241'
TREE='a047d1a9b10086e995863a5cffd1b30859b88a29db51b70ced89a8ac8c11e759'
MAP='1dfd48f660043d1cb5282581df3054f836c4e4704557e1c7980eb44e6e128fe1'
STATIC='e6cca625793a10950f5b59f6fc5f538a59d3fbdec756b6b63d1332fda10be988'
METHOD='9787b49800905fb8175a39717609744f3d5a73c9c359151371d6a8a9d9ef7712'
HAND='8c77ba0d12293da9584efc2e8014bcc961decceaaf12f04605c82fb1b356cb43'
SCHEDULE='04c3c07a98faf65ed54323183f77b3aeed9a528babd7ce99a7372b5d06c012f8'
ANCHORS=dict(owner_transfer='5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b',
    transfer_exit='eda757a31d2501e7a98d7293603bd4e11374cbd85f4686a163792cfee88c35a9',
    root39='43e386983d1903321143ff33bb1ec913ab37adec7745a00c7fde7a5f3584409c',
    O_readback='36eba3de75614485fbc3a8703498d2886a9b0dc42f587cdd31d85e15a956ac75',
    positive='7d65db8d1c2e44186a3f2ef63ba5f40bda41c76c3fdbb6f5f2ed6426c16702d3',
    transport='aca1d24037e79b786fe40ec5311eae863fd6bb6b70b41fdbadf6396b8e1f0570',
    reader=TREE)
PROOFS=set('review pc_off slot custody peaks runtime operator isolation freeze timestamp first_read table_use final_admin'.split())
CHECKS=set('owner_text freeze_effective positive originals eligibility_scope independent resources isolation sole_unused private_custody timing'.split())
SEEDS=[20261006,20261007,20261008]

def evidence(proofs,extra):
    # extra = independently verified exact deployment, reviewer, callback,
    # walk, evidence review and restricted sink records (not inferred approvals).
    need(set(extra)==set('deployment reader_review parent walk evidence private_sink'.split()))
    ev=dict(ANCHORS,**extra,review=sha(proofs['review']),isolation=sha(proofs['isolation']),
            final_freeze=sha(proofs['freeze']),owner_main=sha(proofs['first_read']),
            owner_use=sha(proofs['table_use']))
    need(len(ev)==18 and all(pin(h) for h in ev.values()))
    return ev

def build(order,proofs,received,layout,static):
    d=order
    need(set(proofs)==PROOFS and all(type(b)==bytes and b for b in proofs.values()))
    need(d['proofs']=={k:sha(b) for k,b in proofs.items()} and 'registration' not in d)
    need(d['decision']=='APPROVED_ONCE' and d['review']=='PASS' and d['issuer']=='server-241')
    need(d['exclusive'] is True and d['pc_disabled'] is True and d['downstream_release'] is False)
    need((d['host'],d['op'],d['run'],d['owner'])==(HOST,OP,RUN,SCHEDULE))
    need(d['manifest']==d['reviewed_manifest'] and pin(d['manifest']) and pin(d['prepared']))
    need(d['handover']==HAND and d['receipt']==sha(received)==ANCHORS['O_readback'])
    need(d['timestamp']==sha(proofs['timestamp']) and d['settled']['verified_final']==sha(proofs['final_admin']))
    need(d['settled']['operator_exit']==0 and type(d['settled']['operator_exit']) is int)
    need(d['settled']['layout']=='4de6718b484deb0579b22f6aa2b05002d1ef049d30a4e264b76fcf1e583c634d')
    need(d['settled']['COORD_SIGNED']=='f759e9847625eb5106f3c190481de21f30930b863a1c46f29b0cdcd3921d3245')
    need(d['settled']['COORD_SETTLED']=='e1270a5b359d016632f1851832abe85aadb54d213e189ebc881a82a20f409a9b')
    need(d['settled']['RETURN25']=='d533914c7f69458bc861357400290e6c270c0343ed4c9636b4bba01c40a9e1b0')
    need(sha(layout)==MAP and sha(static)==STATIC)
    code=json.loads(layout)['code']
    st=json.loads(static)
    need(len(code)==81 and sha(wire(code))==st['code']==TREE and code['admin/ADMIN39.tsv']==ANCHORS['root39'])
    need(len(set(st['p7']))==len(st['p7'])==39 and set(st['full_actions'])==set(map(str,SEEDS)))
    need(set(st['full_actions'].values())<=set(st['p7']))
    r=json.loads(received)
    need(r['downstream_release'] is False)
    pins,wait,pr=r['o_pins'],r['o_wait'],r['o_priority']
    need(set(pins)=={'grant','intent','complete'}|{'%02d_%s'%(i,k) for i in range(6)
          for k in ('start','pid','claim','commit','raw','exit')})
    need(set(pr)==set('review site_receipt shared priority_confirmation pc_prerecord'.split()))
    need(pr['shared']==SCHEDULE and all(pin(h) for h in [*pr.values(),*pins.values()]))
    need(wait['run']=='WF-O-CL1307-a01' and wait['grant']==pins['grant'])
    need(wait['shell_rc']==wait['outer_rc']==0 and wait['shell_wait']!=wait['outer_wait'])
    v=d['adjudicated_evidence']
    need(evidence(proofs,{k:v[k] for k in 'deployment reader_review parent walk evidence private_sink'.split()})==v)
    checks=d['checks']
    need(set(checks)==CHECKS and all(x is True for x in checks.values()))
    start=max(d['effective_ns'],d['from_ns'])
    now=time.time_ns()
    need(d['freeze_ns']<=d['timestamp_ns']<=d['effective_ns']<=start<=now)
    need(now+d['budget']['seconds']*10**9<d['until_ns'])
    n=d['numbers']
    need(n==d['freeze_terms']['numbers']==dict(tol_mm=1e-7,tol_feature=1e-10,eps=1e-9))
    plan=dict(code_root='/home/thsxw/'+RUN+'.entry27',code=code,reads=METHOD,evidence=v,
        positive_pass=checks['positive'],p7=st['p7'],o_priority=pr,o_pins=pins,o_wait=wait,
        tolerance=[n['tol_mm'],n['tol_feature']],eps=n['eps'])
    A=dict(decision='APPROVED',scope='freeze_three',record=v['final_freeze'],reads=METHOD)
    B=dict(decision='APPROVED',scope='first_read_W3_12b',record=v['owner_main'],
           table_use=v['owner_use'],seeds=SEEDS,attempt=1)
    need(d['A']==A and d['B']==B)
    g=dict(operator=OP,run=RUN,package='wf16',host=HOST,uid=1000090,attempt=1,
        status='ACTIVE_ONCE',role=B['scope'],units=['WF-MAIN-CL1313-%02d-a01'%i for i in (6,7,8)],
        valid_from_ns=start,expires_ns=d['until_ns'],additional_purposes=[],downstream_release=False,
        A=A,B=B,plan=plan,plan_sha=sha(wire(plan)),checks=checks,full_actions=st['full_actions'],
        verified=dict(evidence=v,priority=pr,p7=st['p7'],wait=wait,o_pins=pins,code=TREE))
    return dict(proofs,grant=wire(g))
