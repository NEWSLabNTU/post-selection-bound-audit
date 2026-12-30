from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[9]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "4456": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/batch_n.py",
  "686ad7b9818ed743164454a471dcef7eeeb22c92c96e4da107fa88701edc7d36"
 ],
 "4506": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/ADMIT_SCOPE.txt",
  "5549b5335629e1a0a5cc0c5189a5e0986ee62b75f07aa3a3887c0f2b7e4b4daa"
 ],
 "4534": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/PRECHECK_SCOPE.txt",
  "28e9842afdbeb3f66c8f24ea15d43661676bfd712febe1cc00853b5af37c86c4"
 ],
 "4535": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py",
  "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
 ],
 "6196": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "6248": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/HANDOFF_NDP_NEXT_N.md",
  "eec37a7dc77b2c2bb06d3ed6e6a5281f248678c81f239090f573fa5d8c9bd450"
 ],
 "6250": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/REQUEST_NDP_BATCH_29N.json",
  "3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494"
 ],
 "6281": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "6282": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "6283": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/owner_bridge.py",
  "737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a"
 ],
 "6284": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/start_n.py",
  "f7dcd0694141700249d70029053f55b3f36d33ebdd396b84c6a71da4b7c325a0"
 ],
 "6294": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "6301": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/HANDOFF_DENSE_29N.md",
  "73714deff258d36a7833680250272305875fee3ec3b519ea023bc1b0a0c6b7ce"
 ],
 "6305": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py",
  "a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440"
 ],
 "6306": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/render_n.py",
  "0cf906934ac7600696f2c0e66e3ae026d6e80deb363e34ddd862000024821790"
 ],
 "6307": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/REQUEST_DENSE_ENTRY_29N.json",
  "4ae97d764adda682efdeafdf2aaf1495cb087a52fbb697abf3fb3b48eafb6218"
 ],
 "6308": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/meter_r3.py",
  "9f49c6ef2a0ba92546cf4d243bcc2353ce09abd378fa532db34ddcf13613f4c8"
 ],
 "6330": [
  "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import sys,ast,json,inspect,importlib.util
from types import SimpleNamespace as NS
from contextlib import contextmanager
from dataclasses import replace

def module(no):
    path=T/ref[str(no)][0]
    spec=importlib.util.spec_from_file_location('checked_pc_'+str(no),path)
    x=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(x)
    return x

def bad(label,why,func,*a,**kw):
    try:
        func(*a,**kw)
    except ValueError as exc:
        ck(label,str(exc),why)
    else:ck(label,'unexpected acceptance',why)

lines={i:raw(i) for i in ref}
p=module(4535)
for k,i in [('bridge',6283),('start',6284),('dense',6305),('render',6306),('meter',6308),('batch',4456)]:
    ck('program binding '+k,p.PINS[k],ref[str(i)][1])
ndreq=json.loads('\n'.join(lines['6250']))
dtreq=json.loads('\n'.join(lines['6307']))
ck('templates unissued',(ndreq['issued'],dtreq['issued'],dtreq['authority']),(False,False,None))
bridge,start,dt=map(module,(6283,6284,6305))
nd,ds='NDPNet','DenseTNT'
G=1<<30
M=1<<20
cap=32*G
budget=86400*10**9
host=73*G
t=120
end=500+budget
g,loc='a'*64,'b'*64
sample=dict(state='sample_only',version=1,start_ns=100,end_ns=110,usable_bytes=host,
    hard_headroom_bytes=host,host_bytes=host,quota_microcores=2000000,pid_headroom=6)
s=p.Supply(g,loc,sample,150,host,(('c'*64,2*G,G),),2000000,6,(2,3),2*M,2*M,16,True,True,True)
n=p.Offer(nd,g,loc,'d'*64,2,3,M,8,115,500,end,tuple(ndreq['roles']),
    ('original-reference','landing','embedded-each','one-stream-at-once'),
    ndreq['resource']['work_bytes_estimate'],True,True,True)
d=p.Offer(ds,g,loc,'e'*64,3,3,M,8,115,500,end,dt.ROLES,
    ('original-closure','batch-proof','size-check-in-read','one-stream-at-once'),
    dt.PENDING-dt.SLACK,True,True,True)
both=(n,d)
print('Q1')
ck('role counts',(len(n.roles),len(d.roles)),(9,12))
ck('costs',(n.work_bound_bytes,d.work_bound_bytes),(29220745337,30*G))
ck('planning ceiling dense',dt.INPUT_LIMIT,2224194978)
ck('margins',(cap-n.work_bound_bytes,cap-d.work_bound_bytes),(5138993031,2*G))
for x in both:
    ck(x.cell+' sole role set',list(p.prepare(s,(x,),t)),[x.cell])
    for k,val,why in [('roles',x.roles[:-1],'coverage'),('coverage',x.coverage[1:],'coverage'),
                      ('work_bound_bytes',x.work_bound_bytes+1,'reprice'),
                      ('generation','f'*64,'generation'),('placement','f'*64,'generation'),
                      ('owner_costs_checked',False,'evidence'),('observer_bound',False,'evidence'),
                      ('deployment_bound',False,'evidence')]:
        bad(x.cell+' '+k,why,p.prepare,s,(replace(x,**{k:val}),),t)
bad('dense minimum disk','dense-disk',p.prepare,s,(replace(d,scratch=M-1),),t)
print('Q1 PASS')
print('Q2')
joint=p.prepare(s,both,t)
ck('order',p.prepare(s,(d,n),t)==joint,True)
for x,other in ((n,d),(d,n)):
    cell=x.cell
    view=joint[cell]
    ck(cell+' expected admission',view['row'],(cell,86400,cap,110,150))
    expected=dict(available=host,commitments=[['c'*64,2*G,G],[other.ref,cap,0]],
        cores=1000000,tasks=3,threads=3,scratch=M,quota=M,free_bytes=M,inodes=8,
        free_inodes=8,allocated_bytes=cap,wall_ns=budget)
    ck(cell+' net charges',view['resources']==expected,True)
    h=p.Held(other.cell,other.ref,other.cpu,g,loc,0,1000000,3,M,M,8)
    ck(cell+' booked peer',p.prepare(s,(x,),t,(h,))[cell]==view,True)
    shrunk=replace(s,available=host-5*G)
    h5=replace(h,reflected_bytes=5*G)
    after=p.prepare(shrunk,(x,),t,(h5,))[cell]
    ck(cell+' reflected once',after['resources']['commitments'][-1][1:],[cap,5*G])
    bad(cell+' reflection minus 1','insufficient',p.prepare,shrunk,(x,),t,(replace(h5,reflected_bytes=5*G-1),))
    bad(cell+' peer scope','held',p.prepare,s,(x,),t,(replace(h,generation='f'*64),))
    ck(cell+' survives pair shortfall',list(p.prepare(replace(s,available=host-1),(x,),t)),[cell])
for k in ('available','spare_microcores','spare_tasks','quota','free_bytes','free_inodes'):
    bad(k+' one short','insufficient',p.prepare,replace(s,**{k:getattr(s,k)-1}),both,t)
for k in ('same_scope','current_quota','complete_reservations'):
    bad(k+' unavailable','scope',p.prepare,replace(s,**{k:False}),both,t)
bad('unknown quota','bounds',p.prepare,replace(s,quota=None),both,t)
for k,v,why in [('ref',n.ref,'duplicate'),('cpu',2,'cpu-collision'),('cpu',4,'affinity')]:
    bad('second '+k,why,p.prepare,s,(n,replace(d,**{k:v})),t)
print('Q2 PASS')
print('Q3')
ck('seconds to ns',(p.U.SECONDS,p.WALL,dt.WALL),(86400,budget,budget))
ck('still open',p.prepare(s,both,149)==joint,True)
bad('admission closure','admission',p.prepare,s,both,150)
for x in both:
    ck(x.cell+' exactly one wall left',joint[x.cell]['expires_ns']-x.last_check_ns,budget)
    bad(x.cell+' one ns short','coverage-time',p.prepare,s,(replace(x,expires_ns=end-1),),t)
    bad(x.cell+' not yet admitted','coverage-time',p.prepare,s,(replace(x,admitted_ns=t+1),),t)
print('Q3 PASS')
print('Q4')
args=dict(root='/toy/tree/base',entry_digest='f'*64,keeper_digest='1'*64)
a=p.nd_args(s,(n,),t,**args)
want=args['root']+'/'+ndreq['relative_package']+'/entry_n.py'
ck('parent arguments',a['parent_args']==(want,'f'*64),True)
ck('parent API',tuple(inspect.signature(start.parent).bind(*a['parent_args']).arguments),('absolute_entry','entry_digest'))
ck('assembly API',tuple(inspect.signature(bridge.entry).bind(*a['assembly_args']).arguments),('keeper_hash',))
ck('assembly argument',a['assembly_args']==('1'*64,),True)
try:inspect.signature(start.parent).bind(want)
except TypeError:ck('legacy one argument','TypeError','TypeError')
else:ck('legacy one argument','accepted','TypeError')
for k,v,why in [('root','/toy/../base','root'),('entry_digest','bad','entry'),('keeper_digest',None,'entry')]:
    bad('NDP '+k,why,p.nd_args,s,(n,),t,**dict(args,**{k:v}))
events=[]
@contextmanager
def synthetic_acquire():
    events.append('open')
    try:yield NS(reference_bytes=b'X',landing_bytes=b'Y',members={})
    finally:events.append('close')
def child(accept):
    ck('no eager call',events,[])
    with accept() as data:
        ck('transfer',(data.reference_bytes,data.landing_bytes,data.members),(b'X',b'Y',{}))
        events.append('inside')
    return 'toy'
ck('original bridge',bridge.install(NS(child=child),synthetic_acquire),'toy')
ck('once zero argument',events,['open','inside','close'])
print('Q4 PASS')
print('Q5')
py='f'*64
z=p.dense_fields(s,both,t,interpreter_digest=py)
ck('delta fields',sorted(z),sorted('interpreter generation cpu admitted_ns expires_ns resources'.split()))
ck('dense conversion only',z==dict(interpreter=py,generation=g,cpu=3,admitted_ns=115,expires_ns=end,
                                 resources=joint[ds]['resources']),True)
bad('missing interpreter','interpreter',p.dense_fields,s,both,t,interpreter_digest=None)
tpl=dtreq['template']
ck('unsigned',tpl['grant'],None)
ck('matching resource names',set(z['resources'])==set(tpl['resources']),True)
ck('original pure capacity pair',dt.capacity(z['resources']),33*G)
ck('original pure capacity single',dt.capacity(p.dense_fields(s,(d,),t,interpreter_digest=py)['resources']),G)
# Artificial non-credential sentinel. Only in memory against the pure validator.
toy=dict(tpl,**z)
def pure(o,clock):
    return dt.validate(o,dt.sha(dt.raw(o)),clock,ref['6305'][1],py)
bad('unsigned template','binding',pure,toy,500)
synthetic=dict(toy,grant='1'*64)
ck('enough signed time arithmetic',pure(synthetic,500),33*G)
bad('late worker','time',pure,synthetic,501)
bad('field gap','resources',dt.capacity,{k:v for k,v in z['resources'].items() if k!='quota'})
render,=[fn for fn in ast.parse('\n'.join(lines['6306'])).body if isinstance(fn,ast.FunctionDef) and fn.name=='render']
ck('renderer signature only',tuple(arg.arg for arg in render.args.args),
    ('root','approval','expected_digest','approved_python_digest','at_ns'))
keys=('total','read','project-and-draw')+tuple(w+'/'+v for w in ('AB','none','A','B')
      for v in ('generate','fit-combine','fixed','profile'))
ck('meter list',p.U.f.STAGES,keys)
stages={k:dict(seconds=1,tree_peak_rss_bytes=10,misses=0,status='ok') for k in keys}
stages['total'].update(seconds=18,tree_peak_rss_bytes=cap)
receipt=dict(terminal='ok',worker_exit=0,sample_misses=0,unmeasured=[],failed_stages=[],stages=stages)
wait=dict(elapsed_ns=budget,child_peak_kib=cap//1024,exit=0,user_s=1,system_s=1)
clear=dict(elapsed_over=False,observed_rss_over=False)
for cell in (nd,ds):
    row=joint[cell]['row']
    ck(cell+' exact wait',p.reconcile(cell,row,wait,receipt),clear)
    ck(cell+' one KiB over',p.reconcile(cell,row,dict(wait,child_peak_kib=cap//1024+1),receipt),
       dict(clear,observed_rss_over=True))
    ck(cell+' one ns over',p.reconcile(cell,row,dict(wait,elapsed_ns=budget+1),receipt),
       dict(clear,elapsed_over=True))
    tree=dict(receipt,stages=dict(stages,total=dict(stages['total'],tree_peak_rss_bytes=cap+1)))
    ck(cell+' tree one byte over',p.reconcile(cell,row,wait,tree),dict(clear,observed_rss_over=True))
    bad(cell+' no exit','wait',p.reconcile,cell,row,{k:v for k,v in wait.items() if k!='exit'},receipt)
    bad(cell+' nonzero exit','wait',p.reconcile,cell,row,dict(wait,exit=1),receipt)
    bad(cell+' missing read','stages',p.reconcile,cell,row,wait,
        dict(receipt,stages={k:v for k,v in stages.items() if k!='read'}))
    bad(cell+' stage miss','meter',p.reconcile,cell,row,wait,
        dict(receipt,stages=dict(stages,read=dict(stages['read'],misses=1))))
    bad(cell+' global miss','coverage',p.reconcile,cell,row,wait,dict(receipt,sample_misses=1))
print('Q5 PASS')
for i in ref:raw(i)
print('RESULT: PASS')
