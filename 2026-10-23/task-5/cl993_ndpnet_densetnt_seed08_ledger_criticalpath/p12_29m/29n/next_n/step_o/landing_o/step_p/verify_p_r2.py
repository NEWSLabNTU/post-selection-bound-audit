"""29P protocol seam only. No operator objects, station, shells, signatures or evidence.
Never call the live module with operator arguments. Use isolated function globals.
"""
from pathlib import Path
from types import FunctionType,SimpleNamespace as NS
from contextlib import contextmanager,nullcontext
from copy import deepcopy
import stat,sys,json,ast
D=Path(__file__).resolve().parent
P='0e8a2b688876312fbb2489b05f5080ca8910d7fb8d9e9cb92cdebcfe3ff4cf94'
def shield(event,args):
    if event.startswith(('subprocess.','socket.','os.spawn','os.system','os.exec','os.startfile','os.mkdir',
                          'os.rename','os.remove','os.chmod')):
        raise AssertionError('forbidden event')
    if event=='open' and (set(args[1] or '') & set('wax+')):raise AssertionError('write')
sys.addaudithook(shield)
sys.path.insert(0,str(D))
import recovery_p as rb
A=rb.a
m=A.dt
A.need(Path(rb.__file__)==D/'recovery_p.py' and rb.PORT==P,'load')
A.file(A.O/'fixture_o.py','b5f7e1b5bd8dc2ca33397923a97650cf0c58f0822a630f7cc6ba641e3a523118')
from fixture_o import FS,ck,rejected
import fixture_o
ck('fixture origin',Path(fixture_o.__file__)==A.O/'fixture_o.py',True)
# Only the invented input constructors from ready2/verify_delta. Inode numbers
# are those of FS and no original evidence or issued packet is accessed.
desk=m.desk
p=desk.p
j=m.j
e=m.e
t=1600000000000000000
G=1<<30
M=1<<20
s1=10**9
cell='DenseTNT'
extra=dict(frsize=4096,other_bytes=65536,other_inodes=1)
cost=m.increment(**extra)
def prior():
    receipt=j.wire(dict(state='SOFTWARE_READ_BACK',manifest='739bc5174f019ff98cec82db701df716cb0fc18f7b8794310046a7271d745231',
        parent=[9,11],root=[9,12],t5=[9,13],files=56,directories=65,bytes=418877))+b'\n'
    a=m.bridge
    key=j.key(1,'P12_DT_INSTALL_29O01','software')
    issued=j.wire(dict(key=key,wrapper=j.BASE,request=j.PIN,release=a.ORDER,timeout=180))
    reg=j.wire(dict(key=key,order=a.ORDER,claims=a.PROOF,wrapper=j.BASE,request=j.PIN,
                    entry=a.ENTRY,host=j.HOST,timeout=180))
    fields={'request.txt':j.sha(b'example'),'meta.json':j.sha(b'meta'),
            'stdout.txt':j.sha(receipt),'stderr.txt':j.sha(b'')}
    row=dict(number=1,exit=0,start='2020-01-01T00:00:00+08:00',end='2020-01-01T00:00:01+08:00',fields=fields)
    keep=j.wire(dict(issued=j.sha(issued),outer=0,evidence=[row]))
    return dict(issued=issued,registration=reg,wait=b'{"outer":0}',retained=keep,receipt=receipt)

sample=dict(state='sample_only',version=1,start_ns=t-200,end_ns=t-100,usable_bytes=60*G,
            hard_headroom_bytes=64*G,host_bytes=100*G,quota_microcores=1000000,pid_headroom=4)
s=p.Supply('2'*64,'3'*64,sample,t+60*s1,60*G,(('7'*64,2*G,G),),1000000,4,(1,),
           64*M,64*M,50,True,True,True)
o=p.Offer(cell,s.generation,s.placement,'4'*64,1,4,cost['scratch'],cost['inodes'],t-1,
          t+s1,t+s1+e.WALL,p.ROLES[cell],p.PROOFS[cell],30*G,True,True,True)
def args(supply=s,offer=o):
    group=(offer,)
    alloc=p.prepare(supply,group,t)
    return dict(choice=(supply,group,alloc),echo=deepcopy(alloc[cell]),now_ns=t,
                python_pin='5'*64,grant='6'*64)

def clone(function,env):
    return FunctionType(function.__code__,vars(env),function.__name__,function.__defaults__,function.__closure__)
def copy_code(module):
    dest=NS(**vars(module))
    for k,func in vars(module).items():
        if type(func) is FunctionType and func.__globals__ is vars(module):
            setattr(dest,k,clone(func,dest))
    return dest
def proof(doc):
    return ('TEST ONLY\ndraft sha256 after fill: '+j.sha(doc)+'\nRESULT: PASS\n').encode()
def toy(name,output):
    data=dict(n=1,host=j.HOST,start='2020-09-13T20:26:43+08:00',end='2020-09-13T20:26:44+08:00',
       rc=0,request_sha256=j.sha(name),stdout_sha256=j.sha(output),stderr_sha256=j.sha(b''))
    return dict(approved_request_pin=j.sha(name),outer=0,
       group={'request.txt':j.win(name),'stdout.txt':output,'stderr.txt':b'',
              'meta.json':j.win(json.dumps(data,indent=1).encode())},
       raw_index=j.win((json.dumps(data)+'\n').encode()))

def setup():
    a=copy_code(A)
    b=copy_code(rb)
    b.a=a
    x=NS(**vars(A.x))
    a.x=x
    ctx=NS(now=t,held=False,calls=0,mode='ok',badargv=False,clock_advance=False)
    a.time=NS(time_ns=lambda:ctx.now)
    state={}
    class V:
        def __init__(self,path):self.path=path
        def __truediv__(self,name):return V(self.path/name)
        def __str__(self):return str(self.path)
        @property
        def name(self):return self.path.name
        def with_name(self,n):return V(self.path.with_name(n))
        def resolve(self):return self
        def relative_to(self,base):return self.path.relative_to(base)
        def is_file(self):return self.path in state
        def read_bytes(self):return state[self.path]
        def iterdir(self):
            return iter([V(k) for k in state if k.parent==self.path])
    root=V(a.T/'VIRTUAL_ONLY')
    support=root.with_name('VIRTUAL_ONLY_support')
    def save(place,data,user):
        if place.path in state:raise FileExistsError
        state[place.path]=data
    def read(at,user,name):return (at/name).read_bytes()
    @contextmanager
    def lock():
        assert not ctx.held
        ctx.held=True
        try:yield root,'FICTION'
        finally:ctx.held=False
    def held(*_):
        assert ctx.held
        return nullcontext()
    x.read=read
    x.locked=lock
    a.p=x.p=NS(held=held,write=save)
    x.inherited=held
    first=prior()
    for k,name in [('issued','issued1.json'),('registration','registration1.json'),
                   ('wait','wait1.json'),('retained','retained1.json')]:
        save(root/name,first[k],None)
    for name,item in [('outer1.err',b''),('outer1.out',b'fake'),('prepared.json',b'only pretend'),
                      ('ssh_log',None),('INSTALL_29O.sh',b'synthetic software\n'),
                      ('ssh_log.py',A.file(A.T/'cl131_post_seed2_tools/phase_b/ssh_log.py',j.BASE))]:
        save(root/name,item,None)
    # The already accepted prefix and underlying log verifications are a narrow
    # trust boundary of this test. Retain actual original before/after logic.
    def history(at,user,n):
        assert ctx.held and at.path==(root/'ssh_log').path and n in (1,2)
        return ([{'stdout.txt':first['receipt']}] + ([{'stdout.txt':b'report'}] if n==2 else [])),b'VIRTUAL'
    def log(groups,ix,requests,outer):
        assert ctx.held and ix==b'VIRTUAL' and len(groups)==len(requests)
        if outer!=0:raise ValueError('outer-exit')
        rec=json.loads(first['retained'])['evidence']
        if len(groups)==2:
            fields={'request.txt':j.sha(j.win(requests[1])),'stdout.txt':j.sha(b'report'),
                    'stderr.txt':j.sha(b''),'meta.json':j.sha(b'fictional')}
            rec.append(dict(number=2,exit=0,start='2020-09-13T20:26:40+08:00',
                            end='2020-09-13T20:26:42+08:00',fields=fields))
        return rec
    x.history=history
    a.j=b.j=x.j=NS(**dict(vars(j),logs=log,reconcile=log))
    x.prior=clone(A.x.prior,x)
    x.after=clone(A.x.after,x)
    before=contextmanager(clone(A.x.before.__wrapped__,x))
    @contextmanager
    def entering(*pass_args,**kw):
        with before(*pass_args,**kw) as argv:
            if ctx.clock_advance:ctx.now+=2*s1
            yield argv[:-1]+('7',) if ctx.badargv else argv
    x.before=entering
    def transport(argv,**kw):
        assert ctx.held and kw==dict(stdin=-3,stdout=-1,stderr=-1,check=False,shell=False)
        assert argv==(sys.executable,'-IB',str(root/'ssh_log.py'),j.HOST,'--script',
                      str(root/'CONTROL_AND_RUN.sh'),'--timeout','172800')
        assert (root/'registration2.json').is_file() and (root/'issued2.json').is_file()
        ctx.calls+=1
        if ctx.mode=='exception':raise OSError('offline')
        return NS(stdout=b'fictional',stderr=b'',returncode=0 if ctx.mode=='ok' else 9)
    a.subprocess=NS(run=transport,DEVNULL=-3,PIPE=-1)
    q=args()
    control=m.canonical(**q)
    q.pop('now_ns')
    terms=dict(**q,approved=control,control_pin=j.sha(control),**extra)
    cmd,binding=a.for_private_review(terms=terms)
    assert ctx.calls==0 and len(state)==10
    doc=('DT29P_SLOT DenseTNT control-supervise P12_DT_29P01 P12_DT_29O_AUDIT01 2 172800 '
         '2020-09-13T20:26:39+08:00 2020-09-13T20:27:39+08:00 [C01]\n'
         'DT29P_CODE '+P+' '+a.FILES+' '+j.BASE+' [C02]\n').encode()
    page=('DT29P_BIND '+j.sha(binding)+' '+j.sha(cmd)+'\nDT29P_TARGET T5\\VIRTUAL_ONLY\\CONTROL_AND_RUN.sh\n')
    for path,pin in ((D/'port_p.py',P),(root/'ssh_log.py',j.BASE),
                     (a.O/'custody_o.py',a.pins['custody_o.py']),
                     (a.O/'junction_o'/'fit_junction.py',a.pins['fit_junction.py'])):
        page+='TEST | exec | T5\\'+str(path.relative_to(a.T))+' | '+pin+'\n'
    page=page.encode()
    save(support/a.PAGE,page,None)
    save(support/a.ACK,proof(page),None)
    release=dict(doc=doc,proof=proof(doc),order_pin=j.sha(doc),proof_pin=j.sha(proof(doc)),entry_pin=P,
              annex_pin=j.sha(page),ack_pin=j.sha(proof(page)),request_pin=j.sha(cmd))
    observation=dict(key=a.index(),control=j.sha(control),generation=q['echo']['generation'],parent_pid=70,child_pid=71)
    def submit():return a.on_shift(terms=terms,release=release)
    def finish():return b.for_original_keeper(release=release,observation=observation)
    ctx.__dict__.update({key:value for key,value in locals().items() if key!='held'})
    return ctx

v=setup()
ck('candidate and caps',(A.index()['attempt'],A.TIMEOUT,A.MAX_BYTES,A.MAX_INODES,A.WALL),
   ('P12_DT_29P01',172800,67108864,64,86400))
ck('review only',v.calls,0)
ck('business pending',v.submit(),(A.EXPECTED,'PRIVATE_RECONCILIATION_REQUIRED'))
ck('same lock and same bytes',(v.held,v.calls,(v.root/'CONTROL_AND_RUN.sh').read_bytes()==v.cmd,
       v.cmd.count(b' --supervise '),v.cmd.count(b'\nexec ')),(False,1,True,1,1))
rejected('never reuse',v.submit,'occupied')
ck('no replay',v.calls,1)
cmd,receive=v.finish()
ck('separate administrative frame',(cmd.count(b'\nexec '),b'--supervise' in cmd,cmd.startswith(m.r.ENV.encode()),
   b' -IBS - ' in cmd,cmd.endswith(b'\nDT29P_RETURN\n')),(1,False,True,True,True))
code=cmd.split(b"<<'DT29P_RETURN'\n")[1].split(b'\nDT29P_RETURN\n')[0]
defs,line=code.rsplit(b'\nraise SystemExit(admin_only(bytes.fromhex(',1)
ck('frozen reader prefix',defs.startswith((D.parent/'held_exit.py').read_bytes()+b'\n'),True)
space={'__name__':'synthetic_only'}
exec(compile(defs,'<virtual-reader-defs>','exec'),space)
payload=bytes.fromhex(ast.literal_eval(line[:-3].decode()))
ids,rest=space['_unpack'](payload)
ck('authenticated readback join',(rest['expected'],rest['lease']==v.observation['control'],
   rest['request_log_pin']==j.sha(j.win(v.cmd)),rest['row']==v.terms['echo']['row']),
   (A.EXPECTED,True,True,True))
fs=FS()
fs.add(fs.home+'/P12_DT_29O01',stat.S_IFDIR|0o700)
fs.add(fs.home+'/P12_DT_29O01/t5',stat.S_IFDIR|0o700)
def post(**kw):
    fd=kw.pop('t5_fd')
    assert kw.pop('t5_identity')==tuple(ids[-1]) and kw==rest
    assert fs.handles[fd][0]==fs.home+'/P12_DT_29O01/t5'
    return dict(elapsed_over=False,observed_rss_over=False),kw['expected']
anchored=space['_anchored']
ck('root to exact handle',anchored(fs,ids,rest,post)==b'00\n',True)
bad=deepcopy(ids)
bad[1][1]+=55
rejected('root replaced',lambda:anchored(fs,bad,rest,post),'placement')
ck('virtual handles released and no new six reads',(len(fs.handles),len(fs.reads)),(0,0))
ck('closure only on exact private return',receive(**toy(cmd,b'00\n'))[1]==A.EXPECTED,True)
rejected('no second result',lambda:receive(**toy(cmd,b'00\n')),'consumed')
for bits in (b'10',b'01',b'11'):
    flags,key=v.b._once(cmd)(**toy(cmd,bits+b'\n'))
    ck('held overrun '+bits.decode(),(flags['elapsed_over'],flags['observed_rss_over'],key),
       (bits[0]==49,bits[1]==49,None))
for name,kw,cause in [('partial',toy(cmd,b'00'),'status'),('no index',dict(toy(cmd,b'00\n'),raw_index=b''),'admin-meta'),
          ('wrong request',dict(toy(cmd,b'00\n'),approved_request_pin='4'*64),'admin-audit')]:
    rejected(name,lambda:v.b._once(cmd)(**kw),cause)
v.observation['parent_pid']=71
rejected('observer collision',v.finish,'observer')
v.observation['parent_pid']=70
v.state[(v.root/'wait2.json').path]=b'{"outer":2}'
rejected('missing positive wait',v.finish,'no-wait')
for label,cause in [('mismatch','independent-request'),('annex','papers'),('slot','slot-time'),
                    ('clock','term'),('argv','original-wrapper'),('exception','OSError'),('fail','outer-exit')]:
    w=setup()
    if label=='mismatch':w.release['request_pin']='7'*64
    if label=='annex':w.release['ack_pin']='2'*64
    if label=='slot':w.now=t-2*s1
    if label=='clock':w.clock_advance=True
    if label=='argv':w.badargv=True
    if label in ('exception','fail'):w.mode=label
    rejected('refuse '+label,w.submit,cause)
    ck('emulated calls '+label,(w.calls,w.held),(int(label in ('exception','fail')),False))
    if label=='exception':ck('preserve unknown',(w.root/'unresolved2.json').is_file(),True)
    if label=='fail':ck('preserve exit',(w.root/'wait2.json').read_bytes()==j.wire(dict(outer=9)),True)
ck('original software remains pinned',A.code()==A.pins,True)
print('Fiction only. No real journal or credentials. No transport. No original tests rerun.')
