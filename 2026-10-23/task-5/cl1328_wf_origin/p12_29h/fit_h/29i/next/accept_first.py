"""New integration only. No site, live process information, credentials, study data or original study run."""
import ast,hashlib,importlib,sys,threading,time
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime,timezone
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np

D = Path(__file__).resolve().parent
T = D.parents[4]
FILES={
 "15": [
  "cl1328_wf_origin/p12_29h/wf29h.py",
  "9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f"
 ],
 "16": [
  "cl1328_wf_origin/p12_29h/wire29h.py",
  "b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"
 ],
 "20": [
  "cl1329_keyan11/primary_29a/p12_29h/intake_h.py",
  "6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf"
 ],
 "22": [
  "cl1328_wf_origin/p12_29h/fit_h/kernels.py",
  "2a4c242db5a662925edef40396f05ff8aba94cfc1697649e0e769f5d1dc4eba9"
 ],
 "23": [
  "cl1328_wf_origin/p12_29h/fit_h/prepare_h.py",
  "bc2b8967fd29d454370f4093b01d3fddb2f1425fd022114a6b39228244d0ea75"
 ],
 "24": [
  "cl1328_wf_origin/p12_29h/fit_h/choose_h.py",
  "e3fb02498a43adce10c34e4521acaf30537f11f8fbfc3f87a252839e924d7d28"
 ],
 "40": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/common_link.py",
  "78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae"
 ],
 "43": [
  "cl1329_keyan11/primary_29a/shared/shared_target.py",
  "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"
 ],
 "58": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/custody_i.py",
  "771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6"
 ],
 "59": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/entry_i.py",
  "fc506736fd66021cbd60ff1888b44af6102542cb020205cf03d0d05449666ea0"
 ],
 "72": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "103": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/origins_i.py",
  "1951cdbeeba26ba9347da99e8bcabc2f51073086c63523c609c4e9db2fadf392"
 ],
 "104": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/port_i.py",
  "327040f12837c77ba4f56154c6d0945e01831bc08646522fe49332e8e27ed98c"
 ],
 "105": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/cell_i.py",
  "1d6aae8cc8944f55216221807133329f31465b1621f70e3d35471e4ce37839a4"
 ]
}
def ck(what, expected, actual):
    ok=expected==actual
    print(what,'expected',expected,'observed',actual,'MATCH' if ok else 'HOLD',file=o,flush=True)
    if not ok:raise SystemExit(2)
def fixed(x):
    v=np.asarray(x,np.float64)
    return np.frombuffer(v.tobytes(),np.float64).reshape(v.shape)
def load():
    bodies={}
    for name,(f,h) in FILES.items():
        b=(T/f).read_bytes()
        ck('source '+name,h,hashlib.sha256(b).hexdigest())
        bodies[name]=b
    sys.path.insert(0,str(D.parents[3]))
    mod=importlib.import_module('p12_29h.fit_h.29i.next.cell_i')
    ck('local entry',True,Path(mod.__file__).resolve()==D/'cell_i.py')
    return mod,importlib.import_module('p12_29h.fit_h.29i.entry_i'),importlib.import_module('p12_29h.fit_h.29i.port_i'),bodies
def extract(env,b,names):
    m=ast.parse(b)
    keep=[n for n in m.body if isinstance(n,(ast.ClassDef,ast.FunctionDef)) and n.name in names]
    ck('new connection functions',sorted(names),sorted(n.name for n in keep))
    exec(compile(ast.Module(body=keep,type_ignores=[]),'<pure>', 'exec'),env)
def run():
    module,e,port,bodies=load()
    # Bind symbolic identities for this process only. No production FS call.
    e.w.CODE_LOCK='toy'
    e.c.SCOPE='local-fixture'
    e.c.R=dict(manifest_pin='M',build='B',code=dict(history='h',storage='s',ledger='l',adapter='a'),
               pins=dict(stage='x',excluded='y',F='z',cache='c'))
    worlds=('blank','direct','move','both')
    tags=('06','07','08')
    keys=('w6','w3','w1','w4','w2','off')
    anchors=tuple('anchor/'+x for x in keys)
    roles={'stage':('x','B'),'excluded':('y','B'),'configuration':('z','M')}
    for name in ('history-index','history'):roles[name]=('c','h','s')
    for name in ('ledger-header','ledger-index','trajectory'):roles[name]=('z','c','l','s','a')
    z=fixed(np.zeros((30,2)))
    base=tuple(NS(key=k,fold=i%5,actions=(),positions=(32,) if i<5 else (),delta=z[None]) for i,k in enumerate(keys))
    cell=NS(name='Wayformer',keys=keys,columns=('toy',),live=tuple(range(5)),records=(base,)*3)
    events=[]
    class ToyView:
        name='F0'
        cell='Wayformer'
        columns=('toy',)
        axis=keys
        pins=anchors
        def __init__(self,keeper):self.keeper=keeper
        def read_cell(self):
            self.keeper.take_scope('local-fixture',9,'py','toy','M','B',e.c.ROLES)
            events.append('read')
            return cell
    e.c.Origin=ToyView
    # Exercise the supplied meter, with an artificial parent and child. No real process queries.
    class Process:
        def __init__(self,pid):self.pid=pid
        def memory_info(self):return NS(rss=self.pid)
        def children(self,recursive):
            if recursive is not True:raise ValueError('recursive')
            return [Process(7)]
        def create_time(self):return 0
    def need(ok,why):
        if not ok:raise ValueError(why)
    env=dict(os=NS(getpid=lambda:13),psutil=NS(Process=Process,Error=OSError),time=time,
             threading=threading,datetime=datetime,timezone=timezone,contextmanager=contextmanager,
             np=np,dataclass=dataclass,need=need,project=lambda x:x,TAGS=tags,WORLDS=worlds,
             _fixed=fixed,bridge=NS(_coords=lambda y,shape,name:y),object_sentinel=object(),
             entry=NS(bind=lambda *args:None,groups=lambda rows,errors:len(rows)),
             check_arm=lambda src,b:b,combine_one=lambda b,i,w,x:((b.seed,i),b.windows[i],(0.,)*6))
    extract(env,bodies['72'],{'utc','Meter'})
    extract(env,bodies['20'],{'shared'})
    extract(env,bodies['43'],{'Window'})
    extract(env,bodies['40'],{'four','bind_view','target_bank','field','mask','Outer','align','assemble','original_draws'})
    def take():
        events.append('decision')
        whole=roles.copy()
        if case=='no_config':del whole['configuration']
        return dict(scope='local-fixture',pid=9,executable='py',lock='toy',manifest='M',build='B',complete_no_label=whole)
    def generate(c,v,w):
        events.append(w)
        return c.name,v.name,w,tuple((key,pin,z) for key,pin in zip(keys,anchors))
    def packets(c,bank):
        prepared=NS(bank=bank)
        for tag in tags:
            for a in range(5):
                block=tuple(dict(key=k,fold=r.fold,anchor=h,target=y,cal=z,speed=0,
                                 train={'F0':bool(r.positions and r.fold!=a)},utility={'F0':r.fold!=a},
                                 arms={} if r.positions else None) for (k,h,y),r in zip(bank,base))
                yield (tag,a,block),prepared,NS(tag=tag,outer=a)
    port.packets=packets
    def combine(c,b,p,f):
        if c is not cell or f.tag!=tags[b.seed] or f.outer!=b.a or len(b.windows)!=6 or b.live!=cell.live:
            raise ValueError('combiner-identity')
        if case=='interrupt' and b.seed==1 and b.a==1:raise ValueError('interrupted')
        events.append((b.seed,b.a))
        return {'low':1,'high':1},{i:i for i in b.held}
    def schedule(n):
        events.append(('schedule',n))
        return (n,2000)
    def paired(c,rows,ids):
        if ids!=(6,2000) or rows!=tuple((s,i) for s in range(3) for i in range(5)):raise ValueError('pair')
        events.append('paired')
        return None,None,range(1999 if case=='short' else 2000),range(2000),dict(undefined=1),None
    env['paired_h']=NS(N=2000,paired=paired,schedule=schedule)
    host=NS(four=env['four'],original_draws=env['original_draws'],WORLDS=worlds,paired_h=env['paired_h'])
    plan=('total','read')+tuple(w+'/'+s for w in worlds for s in ('generate','fit','downstream'))
    case='good'
    report={}
    entry=module.FirstCell(take,host,generate,combine)
    result=entry.run(report)
    ck('worlds',worlds,tuple(result))
    ck('original undefined interval',[(15,1,None)]*4,[(g,t[4]['undefined'],t[5]) for g,t in result.values()])
    seq=['decision','read']
    for w in worlds:seq+=[w]+[(s,a) for s in range(3) for a in range(5)]+[('schedule',6),'paired']
    ck('entire sequence once',seq,events)
    ck('all stages',plan,tuple(report['stages']))
    ck('sampled parent+child synthetic, no missed reads',[(20,2,0,'ok')]*14,
       [(x['tree_peak_rss_bytes'],x['max_processes'],x['misses'],x['status']) for x in report['stages'].values()])
    def refusal(test,match,fn):
        msg='unexpected-return'
        try:fn()
        except ValueError as err:msg=str(err)
        ck(test,match,msg)
    refusal('no second call','WF_ALREADY_USED',lambda:entry.run({}))
    ck('no new reads',seq,events)
    for change,code in [('omitted','WF_MEASURE_STAGES'),('miss','WF_MEASURE_ROW'),('tree','WF_MEASURE_TREE')]:
        clone=dict(report,stages={k:dict(v) for k,v in report['stages'].items()})
        if change=='omitted':del clone['stages']['move/fit']
        if change=='miss':clone['stages']['both/downstream']['misses']=1
        if change=='tree':clone['resource_error']='artificial'
        refusal(change,code,lambda:module.check_resources(clone))
    for case,code,fail in [('no_config','WF_SCOPE_ROLES','read'),('interrupt','interrupted','blank/fit'),
                           ('short','WF_PAIRED_COUNT','blank/downstream'),('no_combiner','WF_PORTS',None)]:
        events.clear()
        state={}
        q=module.FirstCell(take,host,generate,None if case=='no_combiner' else combine)
        refusal(case,code,lambda:q.run(state))
        ck(case+' observed through',[] if fail is None else [fail,'total'],
           sorted(k for k,v in state.get('stages',{}).items() if v['status']=='failed'))
        ck(case+' reads',0 if fail in (None,'read') else 1,events.count('read'))
        ck(case+' no next world',False,'direct' in events)
        before=list(events)
        refusal(case+' closed','WF_ALREADY_USED',lambda:q.run({}))
        ck(case+' unchanged',True,before==events)
    print('Original four / align / assemble / dispatch functions, virtual process tree, virtual provider, no real fits, draws, files or performance result.',file=o)
    print('RESULT: PASS',file=o)
with (D/'records/first.txt').open('x',encoding='utf8',newline='\n') as o:run()
