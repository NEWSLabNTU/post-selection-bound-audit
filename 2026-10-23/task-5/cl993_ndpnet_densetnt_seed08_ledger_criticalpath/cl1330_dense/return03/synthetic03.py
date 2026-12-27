"""PC only. No remote call, event writes, real outcomes, authority or live files.
Original pure definitions selected by AST; all runtime storage and observations are fakes.
"""
import ast,base64,copy,dataclasses,hashlib,json,math,runpy,sys,re
from types import SimpleNamespace
from pathlib import Path
from unittest.mock import patch
D=Path(__file__).resolve().parent
c=SimpleNamespace(**runpy.run_path(str(D/'custody03.py')))
p=c.load_project()
need=p.need
def load(env,path,names):
    node=ast.parse(path.read_bytes())
    node.body=[n for n in node.body if getattr(n,'name','') in names]
    need(len(node.body)==len(names))
    exec(compile(node,str(path),'exec'),env)
def originals():
    root=c.K/'numeric_a03'
    k=root/'k6r3'
    env=dict(__file__=str(k/'series19.py'),__name__='__main__',json=json,math=math,Path=Path,
        sha256=hashlib.sha256,hashlib=hashlib,dataclasses=dataclasses,check=need)
    exec(compile(c.exact(k/'k6_method18.py','57c284483f060090ea76d1bbbccf59bb528010d48d519e8c6041aea3643a39bb'),'<method>','exec'),env)
    text=c.exact(k/'k6_pairs18.py','612640d8dca5e0a8dfc355c03a3840fc8c2c1da84efd40a1af589e904ba77e7e')
    m=ast.parse(text)
    m.body=[n for n in m.body if not isinstance(n,ast.ImportFrom)]
    exec(compile(m,'<anchor>','exec'),env)
    load(env,k/'series19.py',{'groups','diagnose','report'})
    env['PLAN']=next(ast.literal_eval(z.value) for z in ast.parse((k/'series19.py').read_bytes()).body
                     if isinstance(z,ast.Assign) and z.targets[0].id=='PLAN')
    load(env,root/'runtime24.py',{'canon','digest','need'})
    rt=ast.parse((root/'runtime24.py').read_bytes())
    cl=next(x for x in rt.body if getattr(x,'name','')=='Execution')
    cl.body=[n for n in cl.body if getattr(n,'name','') in
             ('restricted_group_receipt','accept_restricted_summary','seed_receipt','accept')]
    rt.body=[cl];exec(compile(rt,'<receipt>','exec'),env)
    return SimpleNamespace(**env)
def fixture(same=True,covered=True,solo=False):
    f={};seeds=p.SEEDS
    def write(k,x):
        need(k not in f)
        f[k]=p.compact(x)
        return p.sha(f[k])
    ctx=old.Execution()
    ctx.cfg=p.CFG;ctx.keys=tuple(plan);ctx.seeds=seeds;ctx.done=[];ctx.steps=[]
    ctx.record=None;ctx.choice=None;ctx.final=None;ctx.write=write
    ctx.opened=[(s,p.sha(p.compact(dict(pin=p.CFG,seed=s,scope='E9')))) for s in seeds]
    results={}
    for i,key in enumerate(plan):
        j,a,k,b=key
        if a=='P0':base=seeds[:1 if solo else 2]
        passing=seeds if not same and i==1 else base
        members=[[s] for s in seeds]+([list(passing)] if passing==base and len(base)>=2 else [])
        cells={}
        for support in members:
            for v in p.VIEWS:
                q=0.0 if a=='P0' or b else k*1.0
                r=old.Response(q,0.,q,0.,0.,0.)
                cells[tuple(support),v]={'W2':r,'W4':r}
        z=dict(passing=passing,cells=cells,choices={(s,v):1 for s in seeds for v in p.VIEWS},
               moves={s:dict(windows=100,moved=4,effective=2) for s in seeds})
        results[key]=z
        ctx.restricted_group_receipt(p.CFG,key,z)
        if i==0:
            ctx.choice='full107'
            ctx.record=write('budget',dict(first=ctx.first,choice=ctx.choice,configuration=p.CFG,pid=p.PID,
                 grid=p.PLAN,rest=p.sha(p.compact(plan[1:])),decision=p.sha(p.compact(p.decision(plan))),
                 init_seconds=1.,group_seconds=2.,first_seconds=3.,estimate_seconds=7468,peak_kib=1,
                 at_ns=1797733000000000000))
    package=old.report(SimpleNamespace(SEEDS=seeds,VIEWS=p.VIEWS),results,
        {s:(SimpleNamespace(desc={'mean':1.0}),None) for s in seeds},
        SimpleNamespace(coverage=lambda:dict(oracle_agrees=covered,cv_both=covered,faults_covered=covered)))
    ctx.accept_restricted_summary(p.CFG,3.0,package)
    for s in seeds:ctx.accept(s,ctx.seed_receipt(p.CFG,s,ctx.keys))
    argv=['/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python',
          '-IB',p.ROOT.as_posix()+'/code/worker24.py','241',p.EVENT]
    e=dict(event=p.EVENT,pid=p.PID,outer=1,argv=p.sha(p.wire(argv)),rc=0,returned='1'*64,
           when=1797800000000000000,elapsed_ns=7000000000000,maxrss_kib=2,user_s=1.,system_s=2.)
    return f,dict(exit=e,budget=dict(groups=107,choice='full107',budget=ctx.record,release=False))
def sample(f,t):
    keys=[]
    def get(k):
        need(k not in keys);keys.append(k)
        return f[k]
    y=p.project(get,plan,t)
    need(len(keys)==112 and set(keys)==set(f))
    need(y['release'] is y['certified'] is False and len(y['passing'])==107)
    need(not any(w in p.wire(y) for w in (b'"cells"',b'"choices"',b'"moves"',b'"original"',b'"residual"',b'"amplitude"')))
    return y
def refuse(label,fn):
    try:fn()
    except (ValueError,KeyError,TypeError,FileExistsError):
        print('REJECT',label);return
    raise AssertionError(label)
def alter(f,fun):
    # Change an already-closed summary and re-pin the three fake closes to isolate deeper guards.
    x=json.loads(f['restricted']);fun(p.obj(x['summary']))
    # Mutate by reference on the pairs lists. Scalars are handled by the caller.
    d=dict(f,restricted=p.compact(x))
    for s in p.SEEDS:
        k='close-'+str(s)
        d[k]=p.compact(dict(json.loads(f[k]),summary=p.sha(d['restricted'])))
    return d
if __name__=='__main__':
    raw=c.verify_inputs(p)
    old=originals();plan=p.order(raw)
    need(plan==old.groups())
    print('PC source pins OK, native order',len(plan),'rest',p.decision(plan)['rest'])
    f,t=fixture()
    y=sample(f,t)
    need(y['joint_support'] and len(y['diagnostics'])==8)
    print('PASS original synthetic report + canon + 107 digests + 3 closes, 112 single reads, joint, 8 view records')
    q=sample(*fixture(False))
    need(not q['joint_support'] and not q['same'] and len(q['diagnostics'])==6)
    q=sample(*fixture(True,False,True))
    need(not q['joint_support'] and q['same'] and q['fault_set_if_covered'] is None)
    need(q['diagnostics'][0]['missing_coverage'] and q['diagnostics'][0]['implementation_disagreement'])
    print('PASS changed cohort / sole passing / missing coverage not promoted')
    for key in ('budget','group-064','close-20261008','restricted'):
        bad=dict(f);bad[key]=b'{}'
        refuse(key,lambda:sample(bad,t))
    bad=alter(f,lambda z:z['groups']['pairs'].reverse())
    refuse('reordered groups',lambda:sample(bad,t))
    bad=alter(f,lambda z:p.obj(z['groups']['pairs'][1][1])['passing'].reverse())
    refuse('altered passing vs original digest',lambda:sample(bad,t))
    bad=alter(f,lambda z:z['diagnostics']['pairs'].pop())
    refuse('missing view',lambda:sample(bad,t))
    for k,v in [('rc',1),('event','a'*64),('pid',1)]:
        refuse(k,lambda:sample(f,dict(t,exit=dict(t['exit'],**{k:v}))))
    need(base64.b32encode(b'{}')==b'PN6Q====')
    shell=c.pack(p,raw,p.sha(p.wire(t)))
    compile(shell.split(b"<<'K6DONE'\n")[1].split(b'\nK6DONE\n')[0],'<inert>','exec')
    guard=runpy.run_path(str(c.LOG))
    need(not guard['DENY'].search(shell.decode()) and not guard['RM'].search(shell.decode()))
    print('PASS inert envelope compiled + original ssh_log text guard only')
    a=dict(op='exit',attempt=p.A,operator=c.THREAD,authority=c.RULE,session=p.EVENT,go=p.GO,
           exclusive=True,slot241=True,in_flight=False,terminal_confirmed=True,fault=False,
           until=p.DEADLINE,terminal_evidence_sha256='1'*64,allocation_sha256='2'*64,
           terminal=t,role11='offline_not_collecting',no_prior_request=True)
    with patch('time.time',return_value=p.DEADLINE-600):
        c.validate(p,a,'exit')
        for k,v in [('role11','online'),('in_flight',True),('no_prior_request',False),('exclusive',False),
                    ('terminal_confirmed',False),('until',p.DEADLINE-600)]:
            refuse(k,lambda:c.validate(p,dict(a,**{k:v}),'exit'))
    print('SYNTHETIC ONLY, no site, no watcher, no approval, no release')
