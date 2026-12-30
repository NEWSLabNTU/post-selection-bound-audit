from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    import ast, io, stat
    from datetime import datetime
    from types import SimpleNamespace
    ds={"C9117":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/purpose06_k.py","9c35fd5363d6bc41710fbdd3ec697dbcd3d35ccabfd29ba8f6010aa819ce774d"],"C9118":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/review06_k.py","6257195e7637e61c9038d3874d0d13511585d80d219876284980f4deaf5f09ba"],"C9119":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CALL_ISSUE_30K.txt","0f92379d5827979e203777a0dd01490a57223fe55f82f8f7d780b4e9e76dc974"],"C9112":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/enter_request06_j.py","c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2"],"C9113":["cl131_post_seed2_tools/tools/cl131/common.py","26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"],"C9100":["cl_mainline_coord_resume_20261226/takeover/P06_ISSUE_PREP_30K.md","3b9a5b75dfbc204d674a0447a0eb4564193a2858aad5cbf6fb7fa107541554d8"],"C9101":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_ISSUE_PREP_30K.txt","3837e27c1085d0145363f4a4bf63adf753bfeeb9018631a5b9b10a23b216b05e"],"C9107":["cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/mtr_binding.py","e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"],"C6720":["cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md","f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"]}
    doc=pair(T/ds['C9100'][0],ds['C9100'][1],ds['C9101'][1])
    log('SCOPE 30K only, simulated names and roles in memory. No private input, data, SSH or real writer.')
    src={k:pin(T/p,h) for k,(p,h) in ds.items()}
    call=src['C9119'].decode().splitlines()
    env={'T5':T}
    exec(compile('\n'.join(call[11:24]),'load-only','exec'),env)
    m,v=env['maker'],env['checker']
    first=compile(call[24],'maker-call','exec')
    second=compile(call[28],'review-call','exec')
    def literals(k):
        return {s.targets[0].id:ast.literal_eval(s.value) for s in ast.parse(src[k]).body
                if isinstance(s,ast.Assign) and isinstance(s.targets[0],ast.Name)
                and s.targets[0].id in ('SOURCES','PLAN','PLAN_SHA','SIGNATURE','SIG_RECEIPT',
                                        'COMMON','PURPOSE','SEED')}
    entry,binding=literals('C9112'),literals('C9107')
    expected_pins={'entry':ds['C9112'][1],'common':ds['C9113'][1],
                   'answer':entry['SOURCES']['8922'][1],'application':entry['SOURCES']['1235'][1],
                   'signature':entry['SIGNATURE'],'signature_receipt':entry['SIG_RECEIPT'],
                   'decision':ds['C6720'][1]}
    eq('entry common',entry['COMMON'],expected_pins['common'])
    eq('entry plan',entry['PLAN'],binding['PLAN_SHA'])
    eq('order names one step','01_s06_f3' in doc.splitlines()[4],True)
    for a in (m,v):
        eq(a.__name__+' bindings',a.PINS,expected_pins)
        eq(a.__name__+' plan',a.PLAN,binding['PLAN_SHA'])
        eq(a.__name__+' prep',a.PREP,ds['C9100'][1])
        eq(a.__name__+' scope',a.SCOPE,dict(seed=binding['SEED'],step='01_s06_f3',
           windows=795,uses=1,split='dev',purpose=entry['PURPOSE']))
        eq(a.__name__+' host',a.HOST,'newslab-server-241')
        eq(a.__name__+' roles',(a.MAKER,a.REVIEWER),('MTR nuPlan 118 原岗','主线统筹'))
    # Mutate only ephemeral fixture globals, never the checked code or any disk input.
    # Not a real purpose, host, registration, seed, step, date, or approval.
    dummy={k:('UNUSABLE_FIXTURE/'+k).encode() for k in
           ('answer','application','signature','signature_receipt','decision','order')}
    dummy['entry']=src['C9112']
    dummy['common']=b"""def guard_path(p):
    if p not in ('/invalid/paper','/invalid/memory'): raise ValueError('fixture')
def check_split(s,p,r):
    guard_path(r['registration_path'])
    if p!='DUMMY_ONLY' or r['registration_path']!='/invalid/paper': raise ValueError('fixture')
    return dict(split=s,purpose=p,unlocked=True,registration_sha256=r['registration_sha256'])
"""
    scope=dict(step='INVALID',seed=-999,split='fixture',purpose='DUMMY_ONLY',windows=-1,uses=0)
    for a in (m,v):
        a.SCOPE=scope.copy()
        a.PINS={k:sha(b) for k,b in dummy.items() if k!='order'}
        a.PLAN=sha(b'UNUSABLE_FIXTURE/registration')
        a.HOST='no-host.invalid'
        a.MAKER,a.REVIEWER='dummy-builder','dummy-checker'
    stamp='2001-02-03T04:05:06+00:00'
    m.now=v.clock=lambda:datetime.fromisoformat(stamp)
    m.local_host=v.site=lambda:'no-host.invalid'
    d=dict(**scope,owner='虚构角色',order_id='not-issued',order_sha256=sha(dummy['order']),
           host='no-host.invalid',registration_path='/invalid/paper',gate_path='/invalid/memory',
           unused=True,exclusive=True,existing_sha256=None,approved_at='2001-02-03T04:00:00+00:00',
           accepted_at='2001-02-03T04:05:00+00:00',valid_from='2001-02-03T04:01:00+00:00',
           valid_until='2001-02-03T04:06:00+00:00')
    class RAM:
        O_DIRECTORY,O_RDONLY,O_CLOEXEC,O_NOFOLLOW,O_NONBLOCK,O_RDWR,O_CREAT,O_EXCL=1,0,2,4,8,16,32,64
        SEEK_SET=0
        path=SimpleNamespace(realpath=lambda p,strict:p)
        def __init__(self,image=None):
            self.image=image
            self.events=[]
            self.ino=61
        def open(self,name,flags,mode=None,dir_fd=None):
            if dir_fd is None:
                self.events.append(('parent',name,flags))
                return 80
            self.events.append(('open',name,flags,mode,dir_fd))
            if flags & self.O_CREAT and flags & self.O_EXCL and self.image is not None:
                raise FileExistsError('fixture')
            return 81
        def stat(self,*args,**kw):
            return SimpleNamespace(st_mode=stat.S_IFREG|0o600,st_nlink=1,st_dev=13,st_ino=self.ino,
                                   st_size=len(self.image),st_mtime_ns=111,st_ctime_ns=222)
        fstat=stat
        def write(self,fd,data):
            self.events.append(('write',fd))
            self.image=data
            return len(data)
        def fsync(self,fd):self.events.append(('sync',fd))
        def lseek(self,*args):self.events.append(('seek',)+args)
        def fdopen(self,fd,mode,closefd):
            self.events.append(('read',fd,mode,closefd))
            return io.BytesIO(self.image)
        def close(self,fd):self.events.append(('close',fd))
    def context(x=d,image=None,other=None,sources=None):
        m.os=v.os=RAM(image)
        return dict(env,holder_sources=dict(dummy if sources is None else sources),review_sources=dict(dummy),
                    holder_fields=dict(x),desk_fields=dict(other if other is not None else x),review_fields=dict(x))
    def new(x):
        exec(first,x)
        return x['packet']
    def check_ref(x):
        exec(second,x)
        return x['approved_gate_ref']
    def wire(x):
        return (json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n').encode()
    cases=[]
    def test(name,actual,want):
        eq('CASE '+name,actual,want)
        cases.append(name)
    def stopped(f,x):
        try:f(x)
        except (m.Hold,v.Stop) as e:return str(e)
        return 'accepted'
    x=context()
    p=new(x)
    expected_row=dict(**scope,owner='虚构角色',approved_at=d['approved_at'],accepted_at=d['accepted_at'],
        valid_from=d['valid_from'],valid_until=d['valid_until'],recorded_at=stamp,
        order_id=d['order_id'],order_sha256=d['order_sha256'],host=d['host'],
        registration_path=d['registration_path'],registration_sha256=m.PLAN,draft=False,
        phrase='DEV-UNBLIND:DUMMY_ONLY:'+m.PLAN,signature_source=sha(dummy['answer']),
        prepared_by='dummy-builder',application_sha256=sha(dummy['application']),
        decision_sha256=sha(dummy['decision']),signature_a_sha256=sha(dummy['signature']),
        signature_receipt_sha256=sha(dummy['signature_receipt']))
    expected_raw=wire(expected_row)
    expected_ref=dict(path=d['gate_path'],sha256=sha(expected_raw))
    open_dir=('parent','/invalid',7)
    read_close=[('read',81,'rb',False),('close',81),('close',80)]
    events=[open_dir,('open','memory',126,384,80),('write',81),('sync',81),('sync',80),
            ('seek',81,0,0)]+read_close
    test('A1', (p[0]==expected_raw,check_ref(x),m.os.events), (True,expected_ref,events))
    for name,field,val,reason in [('A2','seed',-998,'scope'),('A3','unused',False,'use state'),
            ('A4','exclusive',False,'use state'),('A5','host','other.invalid','site'),
            ('A6','valid_until',stamp,'time window'),('A7','owner','dummy-builder','decision role')]:
        x=context(dict(d,**{field:val}))
        test(name,(stopped(new,x),m.os.events),(reason,[]))
    x=context(other=dict(d,order_id='different'))
    test('A8',(stopped(new,x),m.os.events),('independent fields',[]))
    for name,k in [('A9','answer'),('A10','application'),('A11','signature'),
                   ('A12','signature_receipt'),('A13','decision'),('A14','order')]:
        x=context(sources=dict(dummy,**{k:b'not-same'}))
        test(name,(stopped(new,x),m.os.events),('live order' if k=='order' else 'evidence.'+k,[]))
    x=context(image=b'occupied')
    test('B1',(stopped(new,x),m.os.image,m.os.events),('issue stopped, retain original state',
            b'occupied',[open_dir,('open','memory',126,384,80),('close',80)]))
    prev={k:expected_row[k] for k in ('purpose','registration_sha256','registration_path','owner',
          'seed','phrase','draft','recorded_at','signature_source')}
    existing=wire(prev)
    old=dict(d,existing_sha256=sha(existing))
    x=context(old,existing)
    new(x)
    one=[open_dir,('open','memory',14,384,80)]+read_close
    test('B2',(check_ref(x),m.os.events,m.os.image==existing),
         (dict(path=d['gate_path'],sha256=sha(existing)),one,True))
    x=context(dict(old,existing_sha256=sha(b'incorrect')),existing)
    test('B3',(stopped(new,x),m.os.events),('existing digest',one))
    for name,field,val in [('C1','draft',True),('C2','seed',-998),
                            ('C3','registration_sha256',sha(b'not-registered')),
                            ('C4','purpose','other')]:
        x=context()
        x['packet']=(wire(dict(expected_row,**{field:val})),p[1],p[2])
        test(name,stopped(check_ref,x),'value.'+field)
    x=context()
    x['packet']=p
    x['review_sources']['answer']=b'other'
    test('C5',stopped(check_ref,x),'source.answer')
    x=context()
    x['packet']=p
    x['review_fields']['order_id']='other'
    test('C6',stopped(check_ref,x),'custody projection')
    x=context(old,existing)
    x['packet']=(existing,(13,61,len(existing),111,222),wire(old))
    m.os.ino=62
    test('C7',stopped(check_ref,x),'identity')
    x=context(old,existing)
    x['packet']=(existing,(13,61,len(existing),111,222),wire(old))
    v.clock=lambda:datetime.fromisoformat(d['valid_until'])
    test('C8',stopped(check_ref,x),'current window')
    eq('case order',cases,[tag+str(i) for tag,n in [('A',14),('B',3),('C',8)] for i in range(1,n+1)])
    for k,(path,h) in ds.items():eq('after '+k,sha((T/path).read_bytes()),h)
    log('SUMMARY',len(cases),'planned fixture checks. No live issuance and no operational command.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
