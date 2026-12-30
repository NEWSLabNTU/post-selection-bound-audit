from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[7]
O=W.parents[2]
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
    from types import ModuleType, SimpleNamespace as NS
    from dataclasses import make_dataclass, replace
    from itertools import combinations
    from copy import deepcopy
    import ast, errno
    pair(W/'PLAN_29Q.md',sys.argv[2],sys.argv[3])
    pins={
     "C7106": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh",
      "8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104"
     ],
     "C7107": [
      "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py",
      "339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c"
     ],
     "C6443": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
      "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
     ],
     "C9108": [
      "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py",
      "89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926"
     ],
     "C9113": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/join_29p.py",
      "d3cd4025512e57a643bc8b80f5df310d0d505dc7df9fca28bf9bec354dbe943d"
     ],
     "C9204": [
      "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py",
      "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
     ],
     "C9207": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/finite_29q.py",
      "881bdf616cf40131d3bf8fb5be2e1970e311475d61f21477e9152c182a8d46b9"
     ]
    }
    src={k:pin(T/path,h) for k,(path,h) in pins.items()}
    checks=[]
    def case(key,got,want):
        eq(key,got,want)
        checks.append(key)
    # Compare selected source lines with exact signed originals, LF normalized.
    def lines(k,first,last):
        return src[k].decode('utf-8-sig').splitlines()[first-1:last]
    def retained(current):
        for k,a,b in [('C6443',73,81),('C6443',95,111),('C6443',112,116),
                      ('C9108',35,54),('C9108',64,78),('C9113',23,32)]:
            target='\n'.join(lines(k,a,b))+'\n'
            if current.count(target)!=1:return k+':'+str(a)
        return 'preserved'
    def minima(raw):
        return all(x in raw for x in ('free_bytes=min(d1[2],d2[2])','free_inodes=min(d1[3],d2[3])',
            'len(units)==4','free=[min(a[0],b[0],h["free_bytes"]),min(a[1],b[1],h["free_inodes"])]'))
    current=src['C9207'].decode().replace('\r\n','\n')
    sample_script=src['C7106'].decode()
    case('A.blocks',retained(current),'preserved')
    case('A.changed_select',retained(current.replace('U.options(', 'U.other(',1)),'C9108:64')
    case('A.original_checks',minima(sample_script),True)
    case('A.drop_endpoint',minima(sample_script.replace('d2[3]', 'd1[3]',1)),False)
    for k,first,last,file in [('C9113',15,37,'join'),('C6443',69,116,'project'),('C9108',28,78,'select')]:
        key={'join':'choose_29q','project':'_project','select':'_select'}[file]
        obj=next(n for n in ast.parse(current).body if isinstance(n,ast.FunctionDef) and n.name==key)
        delta=difflib.unified_diff(lines(k,first,last),current.splitlines()[obj.lineno-1:obj.end_lineno],
                                   k+' original',key,lineterm='')
        put(Z/(file+'.diff'),('\n'.join(delta)+'\n').encode())
    # Only pure definitions of named frozen PC sources. No load of common
    # runtime, filesystem probe, original schedule, station or real inputs.
    def module(k):
        m=ModuleType(k)
        exec(compile(src[k],k,'exec'),vars(m))
        return m
    q,rx,res=map(module,('C9207','C7107','C6443'))
    G=1<<30
    M=1<<20
    ND,DT='NDPNet','DenseTNT'
    def record(name,fields):
        return make_dataclass(name,[(a,object) for a in fields.split()],frozen=True)
    Env=record('Env','sampled_ns expires_ns available pending system spare_microcores spare_tasks scratch inodes same_scope')
    Need=record('Need','cell tasks scratch inodes')
    def request(cell,*parts,tasks,scratch,inodes,minimum_margin):
        return Need(cell,tasks,scratch,inodes)
    def feasible(e,needs):
        return (sum(n.scratch for n in needs)<=e.scratch and sum(n.inodes for n in needs)<=e.inodes
                and len(needs)*1000000<=e.spare_microcores and sum(n.tasks for n in needs)<=e.spare_tasks
                and len(needs)*32*G+8*G+sum(max(0,t-p) for _,t,p in e.pending)<=e.available)
    stepped=[]
    def options(s,e,needs,now):
        stepped.append(('options',len(needs)))
        return dict(options=[(tuple(n.cell for n in g),not feasible(e,g),None)
                            for count in range(len(needs),0,-1) for g in combinations(needs,count)])
    def reserve(s,e,needs,now):
        if not feasible(e,needs):raise AssertionError('over allocation')
        stepped.append(('project rows',len(needs)))
        return tuple((n.cell,86400,32*G,s['end_ns'],e.expires_ns) for n in needs)
    def validate(cell,row):
        if row!=(cell,86400,32*G,180,300):raise AssertionError('row')
    U=NS(ND=ND,DENSE=DT,SECONDS=86400,TREE=32*G,SYSTEM=8*G,b=NS(Envelope=Env),
         options=options,request=request,reserve_rows=reserve,_valid=validate)
    def defs(k,spans,**bindings):
        m=ModuleType(k)
        vars(m).update(bindings)
        tree=ast.parse(src[k])
        tree.body=[n for n in tree.body if any(a<=n.lineno and n.end_lineno<=b for a,b in spans)]
        exec(compile(tree,k,'exec'),vars(m))
        return m
    p=defs('C9204',[(4,11),(22,188),(190,193),(205,210)],U=U)
    desk=defs('C9108',[(5,13),(80,105)],p=p,U=U,ND=ND,DT=DT,resource=res)
    # All quantities below are invented independently. No admin log is read.
    def wire(x):return (json.dumps(x,separators=(',',':'))+'\n').encode()
    gen,place,old,nd,dt,alt=(c*64 for c in 'abcdef')
    def offer(cell,ref,cpu,space,nodes,work):
        return p.Offer(cell,gen,place,ref,cpu,3,space,nodes,190,270,270+86400*10**9,
                       p.ROLES[cell],p.PROOFS[cell],work,True,True,True)
    left=offer(ND,nd,2,64*M,64,29220745337)
    right=offer(DT,dt,5,66*M,72,30*G)
    def setup(status=('inactive_report',)*3, candidate='free', free=(200*M,210), ready=(left,right)):
        sample=dict(version=1,state='sample_only',start_ns=100,end_ns=180,host_bytes=100*G,
            hard_headroom_bytes=95*G,usable_bytes=94*G,visible_levels=dict(memory=1,cpu=1,pids=1),
            affinity_count=2,quota_microcores=2000000,pid_headroom=9,soft_limits=dict(AS=-1,CPU=-1,NPROC=128,NOFILE=128))
        home=dict(root='/home/thsxw',device=33,inode=44,free_bytes=free[0],free_inodes=free[1])
        frame=dict(sample=sample,affinity=[2,5],placement=place,host='newslab-server-241',uid=1000090,
                   home=home,effective_quota=None,commitments=None)
        observe=dict(interval=[150,170],device=33,inode=44,fs='ext-family',free=list(free),
                  status=list(status),account_candidate=list(free if candidate=='free' else candidate),policy=None)
        data=wire(dict(scope='P12_COMBINED_29P',frame=frame,core_interval=[110,145],quota=observe,unit=4096))
        req=src['C7106']
        meta=dict(rc=0,n=17,host='10.4.42.241',request_sha256=sha(req),stdout_sha256=sha(data),stderr_sha256=sha(b''))
        binding=dict(request_sha256=sha(req),number=17,stdout_sha256=sha(data),
                    projection_sha256=sha(wire(frame)),unit=4096,generation=gen)
        token=(1000090,home['root'],33,44)
        control=dict(raw_sha256=sha(wire(frame)),placement=place,home=token,
                    same_scope=True,scope_evidence=alt,sampled_ns=180,expires_ns=300,quota=None,
                    spare_cpu_ids=(2,5),available=90*G,spare_microcores=2000000,spare_tasks=8,
                    commitment_evidence=alt,commitments=((old,32*G,28*G,7*M,10),),generation=gen,booked=())
        parts={ND:(nd,(64*M,64),(0,0)),DT:(dt,(64*M,64),(2*M,8))}
        finite=dict(purpose='P12_29Q_SYNTHETIC_NO_TRUTH',generation=gen,placement=place,home=token,
                    sampled_ns=180,unit=4096,stdout_sha256=sha(data),remaining=(150*M,150),
                    limits=dict.fromkeys(('user','group','project','policy'),(None,None)),
                    costs={o.cell:parts[o.cell] for o in ready})
        return dict(submitted=req,stdout=data,stderr=b'',meta=meta,wrapper_rc=0,
              expected_number=17,binding=binding,control=control,now_ns=210,ready=ready,finite=finite)
    def decide(data):
        before=deepcopy(data)
        stepped.clear()
        try: value=q.choose_29q(desk,rx,**data)
        except ValueError as err:value=str(err)
        if data!=before:raise AssertionError('input mutation')
        if len(stepped)>2:raise AssertionError('duplicate options')
        return value
    def edit(data,path,new):
        data=deepcopy(data)
        obj=data
        *keys,k=path.split('.')
        for t in keys:obj=obj[t]
        if obj[k]==new:raise AssertionError('not a change')
        obj[k]=new
        return data
    def result(d):
        if type(d) is str:return d
        return (d.usable,tuple(b[0] for b in d.budgets))
    base=setup()
    good=decide(base)
    case('B.net',result(good),((150*M,150),(ND,DT)))
    case('B.unknown',(good.external,good.status,good.limits,good.outstanding,good.visible),
         ('UNKNOWN',('inactive_report',)*3,tuple((x,(None,None)) for x in ('user','group','project','policy')),(7*M,10),(200*M,210)))
    for name,path,value,why in [
       ('purpose','finite.purpose','other','purpose'),('outer','finite.stdout_sha256',alt,'finite binding'),
       ('number','binding.number',18,'receipt'),('era','finite.generation',alt,'finite binding'),
       ('unit','finite.unit',512,'finite binding'),('sample','finite.sampled_ns',178,'finite binding'),
       ('volume','finite.home',(1000090,'/home/thsxw',33,45),'finite binding'),
       ('stale','now_ns',300,'generation'),('inner','control.raw_sha256',alt,'projection'),
       ('coverage','finite.limits',{},'limit classes'),('sentinel','finite.limits.policy',('verified-unlimited',None),'quantity'),
       ('boolean','finite.remaining',(True,150),'quantity'),('missing','control.commitments',None,'accounting'),
       ('repeat','control.commitments',base['control']['commitments']*2,'commitment'),
       ('ref','finite.costs.NDPNet',(dt,(64*M,64),(0,0)),'cost reference'),
       ('private','finite.costs.DenseTNT',(dt,(64*M,64),(0,8)),'full incremental cost'),
       ('admin','finite.costs.NDPNet',(nd,(64*M,63),(0,0)),'administrative budget')]:
        case('B.'+name,result(decide(edit(base,path,value))),why)
    # Known headroom before old 7 MiB/10 inodes. The task allowance is already net.
    for name,data,expected in [
       ('room',setup(free=(137*M,146)),((130*M,136),(ND,DT))),
       ('bytes',setup(free=(137*M-4096,146)),((130*M-4096,136),(ND,))),
       ('inodes',setup(free=(137*M,145)),((130*M,135),(ND,))),
       ('one',setup(ready=(right,)),((150*M,150),(DT,))),
       ('order',edit(setup(ready=(right,left)),'finite.remaining',(127*M,150)),((127*M,150),(DT,))),
       ('policy',edit(base,'finite.limits.policy',(71*M,None)),((64*M,150),(ND,))),
       ('group',edit(base,'finite.limits.group',(None,73)),((150*M,63),())),
       ('project',edit(base,'finite.limits.project',(7*M,10)),((0,0),())),
       ('deficit',edit(base,'finite.limits.user',(7*M-1,None)),'reserved disk'),
       ('task',edit(base,'finite.remaining',(64*M-1,150)),((64*M-1,150),())),
       ('unknown',setup(('unknown',)*3,(None,None)),((150*M,150),(ND,DT))),
       ('active',setup(('active','inactive_report','inactive_report'),(75*M,86)),((68*M,76),(ND,))),
       ('cpu',edit(base,'control.spare_microcores',1000000),((150*M,150),(ND,))),
       ('slots',edit(base,'control.spare_tasks',2),((150*M,150),())),
       ('memory',edit(base,'control.available',76*G-1),((150*M,150),(ND,))),
       ('duplicate',edit(base,'control.booked',((ND,old,7),)),'already-booked')]:
        case('C.'+name,result(decide(data)),expected)
    mixed=setup(('active','inactive_report','active_unresolved'),(None,None))
    case('C.masked',result(decide(mixed)),'masked active limit')
    case('C.masked_known',result(decide(edit(mixed,'finite.limits.user',(76*M,80)))),((69*M,70),(ND,)))
    existing=dict(evidence=alt,home=base['control']['home'],sampled_ns=180,placement=place,
               coverage='all-applicable',bytes=('remaining',82*M),inodes=('remaining',105))
    case('C.real_limit',result(decide(edit(base,'control.quota',existing))),((75*M,95),(ND,)))
    case('C.bad_old_scope',result(decide(edit(base,'control.quota',dict(existing,sampled_ns=120)))),'quota scope')
    result_s,selected,rows=good.choice
    case('C.supply',(result_s.free_bytes,result_s.quota,result_s.free_inodes,result_s.spare_tasks,result_s.pending),
         (193*M,150*M,150,8,((old,32*G,28*G),)))
    nt=desk.nd_terms(good.choice,deepcopy(rows[ND]),220)
    dt_terms=desk.dense_delta(good.choice,deepcopy(rows[DT]),220,alt)['resources']
    case('C.terms',(nt['scope']['scratch'],nt['scope']['inodes'],nt['scope']['system'],
        dt_terms['quota'],dt_terms['free_bytes'],dt_terms['free_inodes'],dt_terms['cores'],dt_terms['tasks']),
        (150*M,150,8*G,86*M,129*M,86,1000000,5))
    def gate(echo=None,when=220):
        return q.WriteBudget(desk,good,DT,deepcopy(rows[DT]) if echo is None else echo,when)
    def refused(fn):
        try:fn()
        except ValueError as err:return str(err)
        return 'unexpected accept'
    case('D.time',refused(lambda:gate(when=300)),'expired')
    case('D.echo',refused(lambda:gate(dict(rows[DT],cpu=2))),'allocation')
    admin=(64*M,64)
    private=(2*M,8)
    actual=dict(admin=admin,private=private)
    w=gate()
    calls=[]
    def op():
        calls.append(1)
        return 'done'
    w.apply('private',private,op)
    w.apply('admin',admin,op)
    case('D.exact',(w.finish(actual),len(calls),w.failure),(True,2,None))
    case('D.closed',refused(lambda:w.apply('private',(0,0),op)),'held or closed')
    for name,part,v in [('bytes','admin',(64*M+1,64)),('inodes','admin',(64*M,65)),('private','private',(2*M,9))]:
        w=gate()
        calls.clear()
        case('D.'+name,(refused(lambda:w.apply(part,v,op)),len(calls),refused(lambda:w.finish(actual))),
             ('write ceiling',0,'held or closed'))
    w=gate()
    w.apply('private',private,op)
    w.apply('admin',admin,op)
    case('D.over_growth',refused(lambda:w.finish(dict(actual,private=(2*M+1,8)))),'uncovered growth')
    for name,code,late in [('ENOSPC',errno.ENOSPC,False),('EDQUOT',getattr(errno,'EDQUOT',122),False),
                           ('final',errno.ENOSPC,True)]:
        error=OSError(code,'synthetic '+name)
        def fail():raise error
        w=gate()
        try:
            if late:w.finish(actual,error=error)
            else:w.apply('admin',admin,fail)
        except OSError as caught:
            held=(caught is error,w.failure is error,refused(lambda:w.finish(actual)),refused(lambda:w.apply('admin',(0,0),op)))
        else:held=None
        case('D.'+name,held,(True,True,'held or closed','held or closed'))
    eq('counts',[sum(k.startswith(letter+'.') for k in checks) for letter in 'ABCD'],[4,19,22,11])
    eq('total',len(checks),56)
    for k,(path,h) in pins.items():eq('post '+k,sha((T/path).read_bytes()),h)
    log('Synthetic only. Original receiver and pure PC definitions. Common pool, planning and rows simulated. No live control, measurement, launch or write.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
