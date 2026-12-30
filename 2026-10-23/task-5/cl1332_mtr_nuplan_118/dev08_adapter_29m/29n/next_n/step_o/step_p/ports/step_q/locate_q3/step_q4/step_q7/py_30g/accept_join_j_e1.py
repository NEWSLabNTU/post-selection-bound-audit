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
    import ast, copy, shlex, stat
    from types import ModuleType, SimpleNamespace as NS
    ds={"C6731":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/pack_join_j.py","18a78166cee2dc9224acb6900d4d7a31b46b9a89263ad9c4e597159ceada439e"],"C6732":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_join_j.py","ca6199c03f8a3fbca8578bc888074235025036f31ef0683ae85b14978eac4c99"],"C6730":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/probe_join_j.py","76ed299b48052c1df1eae043b5252a1744215925fc900f8a4eea2e0cb8c870fb"],"C8627":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json","be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722"],"C5010":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py","74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"],"C6113":["cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py","69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"],"C5811":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RUNTIME_06H.json","a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5"],"C6126":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in","1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"],"C6117":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json","8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"],"C6315":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_06I2.json","ac280e3f3b9cde2a53af9c9f12f552d374624203f3b4229d6bbdff2507265eef"],"C6127":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json","62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"],"C6111":["cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py","6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"],"C5046":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py","0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"],"C6129":["cl1332_mtr_nuplan_118/primary_29a/entry29.py","f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"],"C3895":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C6717":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in","2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"],"C5013":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py","45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"],"C6720":["cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md","f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"],"C6721":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt","2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a"],"C6722":["cl_mainline_coord_resume_20261226/takeover/records/OWNER_06_F3_30J.json","78570e0a5f3dcf912e959798b430d9b71e818fe648ae93f34f8946a5cfc77e67"],"C6723":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_06_H.json","69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb"]}
    data={k:pin(T/p,h) for k,(p,h) in ds.items()}
    def load(k):
        mod=ModuleType(k)
        exec(compile(data[k],k,'exec',dont_inherit=True),vars(mod))
        return mod
    pack,probe,rx,entry,admin,receiver=map(load,('C6731','C6730','C6732','C6129','C5046','C6111'))
    cases=[]
    def check(name,actual,expected):
        eq(name,actual,expected)
        cases.append(name)
    def reject(name,call,reason):
        try:call()
        except (ValueError,probe.Hold,receiver.Hold,entry.Block) as e:got=str(e)
        else:got='ACCEPT'
        check(name,got,reason)
    log('SCOPE synthetic only. No OS probes, no shell execution, no real path lookup on behalf of the collector.')
    draft=pack.template(data)
    draft_pin=sha(draft)
    real="/synthetic/part's file/DEV_TRUTH_ACCESS_LOG.md"
    real_pin=sha(real.encode())
    raw=pack.bind(draft,draft_pin,real,real_pin)
    lines=raw.decode().splitlines()
    command=shlex.split(raw.decode().split('\nexec ',1)[1])
    code=command[-1]
    tree=ast.parse(code)
    last=tree.body[-1].value
    cfg,path,disk_b,meas_b=map(ast.literal_eval,last.args)
    compile(code,'pc_only','exec',dont_inherit=True)
    compile(meas_b,'measure_only','exec',dont_inherit=True)
    compile(disk_b,'disk','exec',dont_inherit=True)
    worker=json.loads(data['C8627'])['worker_template'].splitlines()
    env,=[w for w in worker if w.startswith('export ')]
    prefix,=[w.split(' ./start_probe.py ')[0] for w in worker if w.startswith('ionice ') and ' ./start_probe.py ' in w]
    check('A1 transport',(lines[:5],command[:-1],last.func.id,path),
          (['nvidia-smi --help >/dev/null 2>&1 || exit $?','set -eu','ulimit -c 0','cd /',env],shlex.split(prefix)+['-c'],'main',real))
    check('A2 no authorization or log text',(b'OWNER_06_F3' in draft,b'@LOG@' in draft,b'open_access(' in draft,pack.MARK in raw),(False,False,False,False))
    check('A3 original bytes',(sha(disk_b),sha(meas_b),cfg['runtime']==json.loads(data['C6315'])['runtime']),
          (ds['C6113'][1],sha(b''.join(data['C5010'].splitlines(keepends=True)[:39])),True))
    reject('A4 path pin',lambda:pack.bind(draft,draft_pin,real,'0'*64),'custodian_path')
    reject('A5 source',lambda:pack.template(dict(data,C6113=data['C6113']+b' ')),'source.C6113')
    reject('A6 draft',lambda:pack.bind(draft+b' ',draft_pin,real,real_pin),'draft')
    reject('A7 no name',lambda:pack.bind(draft,draft_pin,'',real_pin),'realpath')
    base=1704067200000000000
    control=cfg['control']
    class API:
        O_DIRECTORY,O_NOFOLLOW,O_CLOEXEC,O_PATH,W_OK,X_OK=1,2,4,8,16,32
        path=NS(realpath=lambda p,strict:p)
        def __init__(self):
            self.attempt=False
            self.mode=stat.S_IFREG
            self.opened=[]
            self.closed=[]
            self.metadata=[]
        def open(self,p,flags,**kw):
            if flags!=15 or p==real:raise AssertionError('unexpected open')
            self.opened.append(p)
            return len(self.opened)
        def close(self,fd):self.closed.append(fd)
        def stat(self,p,**kw):
            self.metadata.append(p)
            if p=='attempt':
                if self.attempt:return NS()
                raise FileNotFoundError()
            if p!=real or kw.get('follow_symlinks') is not False:raise AssertionError('unexpected stat')
            return NS(st_dev=12,st_ino=87,st_size=45,st_mode=self.mode)
        def access(self,*a,**kw):return True
        def fstat(self,fd):return NS(st_dev=12,st_ino=32,st_uid=13,st_mode=stat.S_IFDIR|0o700)
    api=API()
    c=probe.control(control,api=api)
    m=probe.identity(real,api=api)
    check('B1 fixed components',(api.opened,api.closed,api.metadata),(['/']+control.split('/')[1:],list(range(1,len(control.split('/'))+1)),['attempt',real]))
    check('B2 metadata',(c,m),(dict(real=control,dev=12,inode=32,owner=13,mode=448,writable=True,searchable=True,attempt_absent=True),
                              dict(real=real,regular=True,writable=True,dev=12,inode=87,length=45)))
    api.attempt=True
    reject('B3 busy',lambda:probe.control(control,api=api),'attempt_exists')
    api.attempt=False
    api.mode=stat.S_IFDIR
    reject('B4 not regular',lambda:probe.identity(real,api=api),'not_regular')
    api.mode=stat.S_IFREG
    calls=[]
    def disks(parents,root,*,interval_s,io):
        calls.append(('disks',interval_s,root==control))
        def point(j):
            pp={}
            for i,k in enumerate(('home','evo')):
                pp[k]=dict(resolved=parents[k],directory=True,writable=True,searchable=True,
                    st_dev=12+i,underlying=['ab'[i]*64],f_bavail=80000000-i, f_frsize=4096,write_sectors=5+(i+1)*j)
            return dict(at_ns=base+(j+1)*10**9,parents=pp)
        return dict(control=control,control_dev=12,rounds=[point(0),point(1)])
    disk=NS(CONTROL=control,PARENTS=cfg['parents'],disks=disks)
    rt=json.loads(data['C5811'])
    def measure(b):
        calls.append(('measure',b==cfg['bundle']))
        return copy.deepcopy(rt)
    sysfake=NS(platform='linux',executable=cfg['python'],flags=NS(dont_write_bytecode=True),
          orig_argv=['python','-B','-c'],path=[cfg['bundle']]+cfg['env']['PYTHONPATH'].split(':'),modules={})
    def sample(ctrl=c,meta=m,measurer=measure,e=None):
        tick=iter((base,base+3*10**9))
        ci,mi=iter((c,ctrl)),iter((m,meta))
        return probe.observation(disk,NS(measure=measurer),cfg,real,inspect=lambda p:next(ci),
               meta=lambda p:next(mi),clock=lambda:next(tick),io=object(),system=sysfake,env=cfg['env'] if e is None else e)
    frame=sample()
    check('C1 single call each',calls,[('measure',True),('disks',1,True)])
    reject('C2 control swap',lambda:sample(ctrl=dict(c,inode=33)),'control_change')
    reject('C3 metadata swap',lambda:sample(meta=dict(m,inode=88)),'log_change')
    reject('C4 worker',lambda:sample(e=dict(cfg['env'],OMP_NUM_THREADS='2')),'worker_environment')
    reject('C5 reference',lambda:sample(measurer=lambda b:dict(rt,host='other')),'runtime_delta')
    def wire(v):
        return (json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
    def args(f=frame):
        stream=wire(f)
        mm=dict(n=17,host='10.4.42.241',start='2024-01-01T08:00:00+08:00',end='2024-01-01T08:00:04+08:00',
              rc=0,request_sha256=sha(raw),stdout_sha256=sha(stream),stderr_sha256=sha(b''))
        files={'meta.json':wire(mm),'stdout.txt':stream,'stderr.txt':b'','request.txt':raw.replace(b'\n',b'\r\n')}
        term=dict(cmd=pack.COMMAND,exit_code=0,output=stream.decode()+'\n[ssh_log] #17 host=10.4.42.241 rc=0\n')
        return dict(draft_pin=draft_pin,real=real,real_pin=real_pin,request_pin=sha(raw),command=pack.COMMAND,files=files,
              terminal=term,number=17,start='2024-01-01T07:59:59+08:00',until='2024-01-01T08:01:00+08:00')
    receive=lambda a:rx.receive(pack,data,**a)
    result=receive(args())
    check('D1 packets',(sorted(result['packets']),result['authorization'],result['interval_ns']),
          (['disks','log_meta','runtime_observed'],False,(base,base+3*10**9)))
    reject('D2 wrapper number',lambda:receive(dict(args(),number=18)),'number')
    reject('D3 stale',lambda:receive(dict(args(),until='2024-01-01T08:00:04+08:00')),'window')
    reject('D4 request',lambda:receive(dict(args(),request_pin='f'*64)),'unreleased')
    bad=args()
    bad['terminal']['exit_code']=1
    reject('D5 outer exit',lambda:receive(bad),'exit')
    bad=args()
    bad['files']['stderr.txt']=b'error'
    reject('D6 stderr',lambda:receive(bad),'stderr')
    def change(keys,value):
        fake=copy.deepcopy(frame)
        obj=fake
        for k in keys[:-1]:obj=obj[k]
        obj[keys[-1]]=value
        return receive(args(fake))
    for name,keys,value,why in (
        ('D7 role',['scope','step'],'02_s06_score','scope'),
        ('D8 control',['control','attempt_absent'],False,'control'),
        ('D9 metadata',['log_meta','regular'],False,'log_metadata'),
        ('D10 runtime',['runtime_observed','versions','h5py'],'other','runtime_delta'),
        ('D11 frame time',['begin_ns'],base-2*10**9,'sample_window'),
        ('D12 extra field',['detail'],1,'scope'),
        ('D13 authorization',['authorization'],True,'scope')):
        reject(name,lambda:change(keys,value),why)
    # The complete dispatcher enters the pinned modules but replaces all observation I/O.
    # The fake observer never calls witness.measure or disk.disks in this call.
    from contextlib import redirect_stdout,redirect_stderr
    from io import StringIO
    runner=load('C6730')
    import posixpath
    runner.os=NS(path=posixpath)
    def pure(diskmod,witnessmod,cfg2,p):
        if p!=real or cfg2!=cfg or diskmod.CONTROL!=control or not callable(witnessmod.measure):
            raise AssertionError('arguments')
        return frame
    runner.observation=pure
    outbuf,errbuf=StringIO(),StringIO()
    with redirect_stdout(outbuf),redirect_stderr(errbuf):
        runner.main(cfg,path,disk_b,meas_b)
    check('D14 main',(outbuf.getvalue().encode()==wire(frame),errbuf.getvalue()),(True,''))
    outbuf,errbuf=StringIO(),StringIO()
    with redirect_stdout(outbuf),redirect_stderr(errbuf):
        try:runner.main(cfg,pack.MARK.decode(),disk_b,meas_b)
        except SystemExit as stop:rc=stop.code
        else:rc=0
    check('D15 unbound',(rc,outbuf.getvalue(),errbuf.getvalue()),(41,'','P06_JOIN_30J_HOLD unbound\n'))
    scope=dict(pack.SCOPE,issue='synthetic',lease='only_test')
    call=lambda v,h:rx.final_inputs(pack,result,v,h,approved_scope=scope,approved_request='7'*64)
    full,sample_final=call(scope,'7'*64)
    proof=entry._sample(admin,NS(PARENTS=cfg['parents']),sample_final,dict(scope=scope,station_log={k:v for k,v in m.items() if k!='regular'}),True)
    check('E1 full sample',(full['scope']==scope,sample_final['request'],proof['parents']['home']['writes'],proof['parents']['evo']['writes'],
            proof['parents']['home']['free'],proof['station_log']['length']), (True,'7'*64,512,1024,327680000000,45))
    reject('E2 scope',lambda:call(dict(scope,lease='other'),'7'*64),'final_scope')
    reject('E3 request',lambda:call(scope,'8'*64),'final_request')
    # One initial metadata join, in the old receiver with two synthetic sources.
    heads=dict(last=3,length=45,prefix='9'*64)
    origin='SYNTHETIC_HOLDER'
    initial=dict(custodian='SYNTHETIC',pc_log_id='fixture',pc_head=heads,station_head=heads,
                 station_log={k:v for k,v in m.items() if k!='regular'})
    holder=dict(recipient=receiver.RECEIVER,custodian=initial['custodian'],pc_log_id=initial['pc_log_id'],
                origin=origin,evidence='3'*64,group='test')
    def join(ino,receipt):
        pkt=dict(scope=pack.SCOPE,recipient=receiver.RECEIVER,kind='initial',origin=origin,body=initial)
        other=copy.deepcopy(result['packets']['log_meta'])
        other['body']['inode']=ino
        packets=dict(initial=pkt,log_meta=other)
        refs={k:dict(receipt=('4'*64 if k=='initial' else receipt),projection=admin.pin(v),group='test',origin=v['origin']) for k,v in packets.items()}
        route=dict(parents=cfg['parents'])
        got=receiver.receive(admin,NS(PARENTS=cfg['parents']),entry,route,packets,refs,holder)
        return got['review']['log_match']
    check('E4 pair',join(87,'5'*64),'PAIR_ONLY')
    reject('E5 wrong inode',lambda:join(88,'5'*64),'file_identity')
    reject('E6 receipt reuse',lambda:join(87,'4'*64),'same_metadata')
    log('SUMMARY original receiver bridged, no authority. total',len(cases),'names',cases)
    put(W/'P06_JOIN_30J.sh.in',draft)
    log('COMMAND AFTER NEW ORDER AND PATH BINDING ONLY',pack.COMMAND)
    log('DRAFT',draft_pin,'BYTES',len(draft))
    for k,(p,h) in ds.items():eq('post '+k,sha((T/p).read_bytes()),h)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
