from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='RESOURCE_RULE_PARALLEL_20261228'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
from datetime import datetime,timezone,timedelta
say('PC',datetime.now(timezone(timedelta(hours=8))).isoformat())
mt=home.parent
def bind(f,h,r,rh):
    ck(str(r),r.is_file(),True)
    b=r.read_bytes();ck('claims sha',sha(b),rh)
    v=b.decode('utf-8-sig').splitlines()
    ck('last',v[-1],'RESULT: PASS')
    ck('bound',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],[h])
    ck(str(f),f.is_file(),True)
    a=f.read_bytes();ck('body sha',sha(a),h)
    return a.decode('utf-8-sig').splitlines()
def order(k,h,rh):return bind(tc/(k+'.md'),h,tc/('CLAIMS_'+k+'.txt'),rh)


import hmac,copy
srcs={src:sys.argv[1],
      home/'admission28.py':'f21271d1f40c0227b0bace3353a77a05008bc77bf4890f6a71f887094535796c',
      home/'front28.py':'4f2b4998ba4bcc8adf542cc54d342232ce24ac8df6daa02cbd3b7bd5a6884316',
      home/'PLAN_INGRESS_28.md':sys.argv[2],
      home/'CLAIMS_PLAN_INGRESS_28.txt':sys.argv[3],
      root/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\custody28.py':'7deb979f16d0dc71e79026e59c5919255facd6f3d7a122bf3aef9e33609e1f4f',
      root/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\office28.py':'c60acf4c748a4835b95e4b062e8ce27beb94ba481d2987c9545b5df1c654c1f7',
      root/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\peer28.py':'64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d',
      root/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\route28.py':'7648664b1b2b6ccf3c96968beadd0d89e031e2f9f7c6491d5aaebe23226f33ed',
      root/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\reduce_remaining28.py':'c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5',
      root/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_remaining_pc_1228\admin27.py':'1ea1cfed1553013186a514fb47da45eed843fb59852907a2f2f57578fa3afc92',
      root/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py':'527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af',
      root/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\speed27.py':'40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0',
      root/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\segments01\segments.py':'2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09'}
def frozen(mark):
    for path,h in srcs.items():ck(mark+' '+path.name,sha(path.read_bytes()),h)
bind(home/'PLAN_INGRESS_28.md',sys.argv[2],home/'CLAIMS_PLAN_INGRESS_28.txt',sys.argv[3])
frozen('before')
sys.path.insert(0,str(home))
import admission28 as link
from front28 import j, s, CODE, PORT, CHANNELS, PAIR, Channels, wire, parse, ROLES, SEEDS
from custody28 import project_role

def p(t):
    return sha(('ingress-only/synthetic/'+t).encode())
seed=SEEDS[0]
P=dict(root_binding=p('auth'),order=p('order'),index=p('index'),manifest=p('manifest'),n=1)
task=p('administrative-fixture')
place=rec/'ingress_fixtures28'
place.mkdir()

def build(r,k):
    folder=s.ROOTS[k]+'/records_%d/stage_01'%seed
    members=['F_statistics','F_acted','F_product']
    receipts={n:p(r+'.'+n) for n in [*members,'F']}
    handed=dict(seed=seed,index=P['index'],receipts=receipts)
    raw={PAIR[0]:wire(dict(folders=[folder],rc=0,err='',out='seed %d, 1 windows, gate passed\nF ACCEPTED, C accepted\n'%seed)),
         PAIR[1]:wire(dict(release=p(r),seed=seed,open=[],differs=[],judged='none',acceptance=0,
                           closed='by the process of the read',handed=handed,folders=[folder]))}
    ex=wire(dict(seconds=0,rc=0,at='simulation',out=p('out'),err=p('err')))
    for n in SEEDS:
        raw['PRELABEL_%d.json'%n]=wire(dict(seed=n,release=p(r),index=P['index']))
        raw['EXIT_prelabel_%d_01.json'%n]=ex
    raw['EXIT_%d_01.json'%seed]=ex
    pins={n:sha(x) for n,x in raw.items()}
    b=dict(role=r,root=s.ROOTS[k],release=p(r),parent=P,input='/pc-only/manifest',npz_root='/pc-only/data',
           counts=[1],latest_closed=True,hold=[],release_verified=True,programs=s.MADE_CODE,design_proof=p('design'),
           joint=None,made_design_and_release_match=True,admin=pins)
    e=dict(seed=seed,exit_rc=0,check_rc=0,exited=True,open=[],judged='none',acceptance=0,
           head='gate passed',tail='F ACCEPTED, C accepted',latest_complete=True,past_label_opens=None,
           evidence=pins[PAIR[1]],folders=[folder],handed=handed,final={
               n:dict(name=n,folder=folder,sha256=receipts[n],copies=1) for n in members})
    # Handwritten independent expected projection, with no calls to project_role.
    a=dict(role=r,root=s.ROOTS[k],release=p(r),parent=P,administrative=sha(wire(b)),programs=s.MADE_CODE,
           design_proof=p('design'),entries=[e],prelabel_codes=[0,0,0],exited=True,
           unresolved_HOLD=[],proof_complete=True,joint=None)
    hands={str(seed):pins[PAIR[1]]}
    reg=dict(role=r,root=s.ROOTS[k],release=p(r),parent=P,programs=s.MADE_CODE,design_proof=p('design'),
             hands=hands,checks={str(seed):pins[PAIR[0]]},projection=sha(wire(a)),case=p(r+'/case'))
    owner=dict(identity=[r,s.ROOTS[k],p(r),P['index'],hands],members={},locations={},
               registration=reg,entries=[e])
    return raw,b,a,owner

# Exercise only the new supervised administrative exchange, using in-memory
# control tokens. No result generator, real reference, source or worker is run.
cases=[build(r,k) for k,r in enumerate(ROLES[:2])]
def test(label,outcome,reads,done,refs):
    basedir=place/label
    basedir.mkdir()
    ticket=p('PC-token-'+label)
    keys={u:os.urandom(32) for u in CHANNELS}
    a=dict(ticket=ticket,scope=j.SCOPE,code=list(CODE),request_pin=task,wrapper=PORT,lab_only=True,
           host='PC-only',parent=P,input='/pc-only/manifest',npz_root='/pc-only/data',
           location_pins={r:{} for r in ROLES},primary_pin=p('unused'),
           body_pins=[sha(wire(z[1])) for z in cases]+[p('unopened-b')],
           admin_pins=[sha(wire(z[2])) for z in cases]+[p('unopened-a')],
           case_pins=[p(r+'/case') for r in ROLES],review_pins=[p(r+'/review') for r in ROLES])
    bindid=sha(wire(a))
    cap=dict(free=5000,promised=20,budget=1200,peak=800)
    events=[];seen=[];acks=[]
    def exchange(who,msg):
        prefix,w,t,op,args,nonce=parse(msg)
        if (prefix,w,t)!=('front-v1',who,ticket):raise RuntimeError('wrong challenge')
        if op=='assignment':obj=a
        elif op=='status':obj=dict(ticket=t,revoked=False,sole=True,begin=0,end=4102444800,memory=cap,disk=cap)
        else:
            role=args[1];k=ROLES.index(role)
            events.append([who,op,role])
            if k>=2:raise RuntimeError('unexpected formal request')
            raw,body,proj,owner=cases[k]
            if op=='batch':obj=body
            elif op=='members':
                if args!=[bindid,role]:raise RuntimeError('ledger disclosure')
                obj=copy.deepcopy(owner)
                if k==1 and label=='registration':
                    obj['registration']['checks'][str(seed)]=p('other-original')
                if k==1 and label=='placement':
                    obj['entries'][0]['final']['F_product']['folder']=s.ROOTS[1]+'/records_%d/stage_02'%seed
            elif op=='contrast':
                if args!=[bindid,role,a['case_pins'][k]]:raise RuntimeError('result disclosure')
                context=[bindid,role,p(role+'/case'),sha(wire(proj)),sha(wire(owner['registration'])),list(acks)]
                if k==1 and label=='prior':context[-1][0]=p('wrong-predecessor')
                # Independent fixed structural reference only.
                ref={'stationary':{'P10':{'token':('alpha','beta')[k]},'near_stationary':{}},'middle_high':{}}
                obj=dict(ticket=t,role=role,case=a['case_pins'][k],authority=p(role+'/review'),
                         expected=ref,context=context)
            else:raise RuntimeError('operation')
        pay=wire(obj)
        return pay,hmac.digest(keys[who],msg+b'\0'+pay,'sha256')
    desk=link.AdmissionDesk(basedir,Channels(keys,exchange),ticket,task,
                            test_check=cases[0][1]['admin'][PAIR[0]])
    l=desk.claim(j.SCOPE,CODE)
    try:
        for k,r in enumerate(ROLES[:2]):
            body,loc=desk.open_role(ticket,r,tuple(acks))
            raw=cases[k][0]
            if k==0:
                # Administrative precursor solely for checking the new chronology.
                projected=wire(cases[0][2])
            else:
                def consume(path,h):
                    fn=path.split('/')[-1]
                    if path!=s.ROOTS[1]+'/admin/'+fn or fn in seen or h!=sha(raw[fn]):
                        raise RuntimeError('fixture identity')
                    seen.append(fn)
                    return raw[fn]
                projected=wire(project_role(l,k,body,consume,loc))
            receipt=desk.position_proof(ticket,r,projected)
            ck(label+' '+r+' independent position receipt',receipt,(ticket,r,l['admin_pins'][k]))
            summary=wire(dict(unit='mm',scope='single_only',passers=[seed],fallback=None,fold_counts_checked={},
                         stationary={'P10':{'token':'alpha' if not k else 'beta'},'near_stationary':{}},middle_high={}))
            case=a['case_pins'][k]
            h=sha(wire([ticket,list(CODE),r,a['admin_pins'][k],case,'pre06',[seed],sha(summary)]))
            z=dict(role=r,case_pin=case,review_pin=h,mode='pre06',seeds=[seed],status='passed')
            reply=desk.verify(ticket,k,z,summary)
            ck(label+' '+r+' intermediate confirmation',reply,(ticket,r,h,'accepted'))
            acks.append(h)
        decision='two-ack'
    except ValueError as exc:
        decision=str(exc)
    ck(label+' disposition',decision,outcome)
    ck(label+' exact blank software fields',sorted(seen),sorted(cases[1][0]) if reads else [])
    ck(label+' total unique blank fields',(len(seen),len(set(seen))),(reads,reads))
    ck(label+' approvals',(len(acks),len(desk.peer.done),len(desk.chan.closed_roles)),(done,done,done))
    ck(label+' chain exact',desk.peer.done==desk.chan.closed_roles==acks,True)
    ck(label+' requested sources',events,[[who,op,r] for k,r in enumerate(ROLES[:2])
       for who,op in [('ledger','batch'),('ownership','members'),('review','contrast')]
       if op!='contrast' or k<refs])
    ck(label+' no formal or final release',('formal' in desk.identities,desk.has_ref,
       (desk.place/'accepted.json').exists()),(False,False,False))
test('original','two-ack',9,2,2)
test('registration','archive-identity',0,1,1)
test('placement','not-handed',0,1,1)
test('prior','reference-history',9,1,2)
frozen('after')
say('RESULT: PASS')
