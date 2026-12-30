from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[6]
O=W.parent.parent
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
    import ast
    from types import ModuleType,SimpleNamespace as NS
    from copy import deepcopy
    pins={
     "C6366": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/capacity_29o.sh",
      "fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8"
     ],
     "C6443": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
      "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
     ],
     "C7105": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/PLAN.txt",
      "9d7b5ea54164b28f795522b803eed8da589190e61a06b3ab55a3863f23c49312"
     ],
     "C7106": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh",
      "8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104"
     ],
     "C7107": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py",
      "339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c"
     ],
     "C7108": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/first.txt",
      "1b265ab78f7e3b4a04aa79bac8a00155b6e5c7008d19de9069e9b75fab69621b"
     ],
     "C9106": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/P12_HOME_EFFECTIVE_29O.sh",
      "064507542809db0db5c9b89d55912ac5a472ba89db2737b21d1b3e6adf6e5ec8"
     ],
     "C9107": [
      "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/SHIFT_O.txt",
      "5a663f6a12f884791dcd396e129b98a15e943145af2d83b00070f55098280953"
     ],
     "C9108": [
      "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py",
      "89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926"
     ],
     "C9113": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/join_29p.py",
      "d3cd4025512e57a643bc8b80f5df310d0d505dc7df9fca28bf9bec354dbe943d"
     ]
    }
    pair(W/'PLAN_PORT_118.md',sys.argv[2],sys.argv[3])
    bin={k:pin(T/path,h) for k,(path,h) in pins.items()}
    def source(raw):
        header,cut,tail=raw.decode('ascii').partition(" -c '")
        if cut=='' or not tail.rstrip().endswith("'"):raise ValueError('shell')
        return header,ast.parse(tail.rstrip()[:-1])
    core,q,dual=(bin[k] for k in ('C6366','C9106','C7106'))
    def diff(old,new,a,b,dst):
        out=''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),a,b))
        put(Z/dst,out.encode('utf-8'))
    diff(core.decode(),dual.decode(),'capacity_29o.sh','combined_29p.sh','core_to_combined.diff')
    diff(q.decode(),dual.decode(),'P12_HOME_EFFECTIVE_29O.sh','combined_29p.sh','home_to_combined.diff')
    diff('',bin['C9113'].decode(),'no prior join','join_29p.py','join_only.diff')
    def refs(t):
        return {n.name:ast.dump(n) for n in t.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
    def methods(t):
        return {x.name:ast.dump(x) for x in ast.walk(t) if isinstance(x,ast.FunctionDef) and x.name in ('quota','floor')}
    def access(t):
        rows=[]
        for n in ast.walk(t):
            if not isinstance(n,ast.Call):continue
            name=ast.unparse(n.func)
            if name.startswith(('io.','abi.','os.','resource.','self.lib.','c.','f.')) or name in ('read','open'):
                rows.append(ast.unparse(n))
        return set(rows)
    p,a=source(core)
    p2,b=source(q)
    def inspect(raw):
        header,t=source(raw)
        if p!=p2 or p!=header:return 'header'
        env=[n.value.value for n in t.body if isinstance(n,ast.Assign) and n.targets[0].id=='HOME']
        if env!=['/home/thsxw','/home/thsxw']:return 'home'
        funcs=refs(t)
        for k,v in refs(a).items():
            if k!='directory' and funcs.get(k)!=v:return 'core '+k
        for k in ('Linux','limits'):
            if funcs.get(k)!=refs(b)[k]:return 'quota '+k
        if methods(t)!=methods(b):return 'quota/floor'
        if set(funcs)!=(set(refs(a))-{'directory'})|{'measure','limits','Linux'}:return 'definitions'
        added=access(t)-(access(a)|access(b))
        if added:return 'external '+repr(sorted(added))
        return 'original reads'
    checks=[]
    def case(k,got,want):
        eq(k,got,want)
        checks.append(k)
    case('A.scope',inspect(dual),'original reads')
    case('A.one_directory',inspect(dual.replace(b'HOME="/home/thsxw"',b'HOME="/not_used"',1)),'home')
    _,t=source(dual)
    log('A external syntax sites from combined. Compare against the union of both originals.',sorted(access(t)))
    desk=ast.parse(bin['C9108'])
    chooser=next(n for n in desk.body if isinstance(n,ast.FunctionDef) and n.name=='choose')
    log('original choose arguments',ast.unparse(chooser.args))
    for x in ast.walk(chooser):
        if isinstance(x,ast.Call) and ast.unparse(x.func) in ('resource.project','p.Supply','U.options','p.prepare'):
            log('original desk static', x.lineno, ast.unparse(x))
    # Test only the connection. Do not import the controller or any of its dependencies.
    def module(k):
        m=ModuleType(k)
        exec(compile(bin[k],k+'.py','exec'),vars(m))
        return m
    resource,rx,port=map(module,('C6443','C7107','C9113'))
    # Independent canonical bytes and a hand-computed budget. No probe or real receipt.
    def wire(o):
        return (json.dumps(o,separators=(',',':'))+chr(10)).encode()
    marker='a'*64
    placement='b'*64
    ref='c'*64
    sample=dict(version=1,state='sample_only',start_ns=100,end_ns=180,host_bytes=50<<30,
        hard_headroom_bytes=48<<30,usable_bytes=46<<30,visible_levels=dict(memory=1,cpu=1,pids=1),
        affinity_count=2,quota_microcores=1800000,pid_headroom=10,soft_limits=dict(AS=-1,CPU=-1,NPROC=80,NOFILE=128))
    home=dict(root='/home/thsxw',device=33,inode=44,free_bytes=409600,free_inodes=55)
    frame=dict(sample=sample,affinity=[2,5],placement=placement,host='newslab-server-241',uid=1000090,
               home=home,effective_quota=None,commitments=None)
    quota=dict(interval=[150,170],device=33,inode=44,fs='ext-family',free=[409600,55],
               status=['inactive_report','inactive_report','active_unresolved'],account_candidate=[None,None],policy=None)
    outer=dict(scope='P12_COMBINED_29P',frame=frame,core_interval=[110,145],quota=quota,unit=4096)
    data=wire(outer)
    transport=dict(rc=0,n=17,host='10.4.42.241',request_sha256=sha(dual),stdout_sha256=sha(data),stderr_sha256=sha(b''))
    link=dict(request_sha256=sha(dual),number=17,stdout_sha256=sha(data),
              projection_sha256=sha(wire(frame)),unit=4096,generation=marker)
    token=(1000090,home['root'],33,44)
    # Known joint floor supplied separately, despite unresolved per-project data.
    proof=dict(evidence='d'*64,home=token,sampled_ns=180,placement=placement,
               coverage='all-applicable',bytes=('remaining',307200),inodes=('remaining',52))
    control=dict(raw_sha256=link['projection_sha256'],placement=placement,home=token,
                 same_scope=True,scope_evidence='e'*64,sampled_ns=180,expires_ns=300,quota=proof,
                 spare_cpu_ids=(2,),available=45<<30,spare_microcores=1400000,spare_tasks=9,
                 commitment_evidence='f'*64,commitments=((ref,8<<30,3<<30,12288,5),),
                 generation=marker,booked=())
    args=dict(submitted=dual,stdout=data,stderr=b'',meta=transport,wrapper_rc=0,
              expected_number=17,binding=link,control=control,now_ns=210,ready=('synthetic-ready',))
    def probe(change=None,empty=False):
        vals=deepcopy(args)
        if change is not None:
            path,replacement=change
            container=vals
            parts=path.split('.')
            for p0 in parts[:-1]:container=container[p0]
            if container[parts[-1]]==replacement:raise AssertionError('single change')
            container[parts[-1]]=replacement
        before=deepcopy(vals)
        calls=[]
        def echo(f,c,now,offers):
            calls.append('choose')
            if f!=frame or c is not vals['control'] or now!=vals['now_ns'] or offers is not vals['ready']:
                raise AssertionError('changed call')
            _,env,pool=resource.project(NS(Envelope=lambda *a:a),f,c,now)
            return None if empty else (env,pool)
        try:
            got=port.choose_29p(NS(resource=resource,choose=echo),rx,**vals)
        except ValueError as e:got=str(e)
        if vals!=before:raise AssertionError('mutated inputs')
        return got,len(calls)
    expected=((180,300,45<<30,((ref,8<<30,3<<30),),8<<30,1000000,9,294912,47,True),(2,))
    case('B.verified',probe(),(expected,1))
    other=sha(wire(dict(outer,core_interval=[111,145])))
    different='1'*64
    for name,key,val,why in [
        ('request','binding.request_sha256',different,'receipt'),
        ('number','binding.number',18,'receipt'),
        ('outerAsInner','binding.projection_sha256',sha(data),'projection'),
        ('innerAsOuter','binding.stdout_sha256',sha(wire(frame)),'stdout'),
        ('changedOuterSameFrame','binding.stdout_sha256',other,'stdout'),
        ('wrongRaw','control.raw_sha256',sha(data),'projection'),
        ('unit','binding.unit',512,'unit'),
        ('era','binding.generation',different,'generation')]:
        case('B.'+name,probe((key,val)),(why,0))
    case('C.noProof',probe(('control.quota',None)),('quota evidence',0))
    for name,key,val,why in [
        ('stale','now_ns',300,'generation'),
        ('mixedSample','control.sampled_ns',179,'generation'),
        ('quotaEra','control.quota.sampled_ns',179,'quota scope'),
        ('quotaUnknown','control.quota.bytes',('unknown',None),'quota bytes'),
        ('outstandingUnknown','control.commitments',None,'accounting'),
        ('duplicateOld','control.commitments',control['commitments']*2,'commitment'),
        ('placement','control.placement',different,'scope')]:
        case('C.'+name,probe((key,val)),(why,1))
    case('C.nonePreserved',probe(empty=True),(None,1))
    eq('counts', [sum(x.startswith(y+'.') for x in checks) for y in ('A','B','C')],[2,9,9])
    eq('total',len(checks),20)
    for k,(path,h) in pins.items():eq('post '+k,sha((T/path).read_bytes()),h)
    log('Only new join checked. No live sample, original tests, schedule, approval or ledger operation.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
