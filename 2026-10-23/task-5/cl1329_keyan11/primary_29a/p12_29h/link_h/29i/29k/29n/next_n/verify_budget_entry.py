from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[7]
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
 "4311": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "4400": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md",
  "201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"
 ],
 "4401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt",
  "84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"
 ],
 "4406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py",
  "b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664"
 ],
 "4408": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/meter_r3.py",
  "9f49c6ef2a0ba92546cf4d243bcc2353ce09abd378fa532db34ddcf13613f4c8"
 ],
 "4418": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "4450": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "4451": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt",
  "f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"
 ],
 "4456": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/batch_n.py",
  "686ad7b9818ed743164454a471dcef7eeeb22c92c96e4da107fa88701edc7d36"
 ],
 "4457": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/BUDGET_INCREMENT.txt",
  "383bf4a0b68998966a450434590f609d251f70ab855909aa34ffc9fa04f4a476"
 ],
 "4458": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "6174": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/REQUEST_DENSE_BATCH_29N.json",
  "3a54cabb2e8a8c0616353948cffd577854caede98294778f03fbe5039b871d4d"
 ],
 "6195": [
  "cl_mainline_coord_resume_20261226/takeover/records/resource_and_schedule_29n.txt",
  "e96545e48b8e71af56864087b8fb9b2918d55db2108bf510900a6d3b052f0379"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,sys,json
from dataclasses import replace
from types import SimpleNamespace as NS
for key in ref:raw(key)
sys.path.insert(0,str(D))
import run_approved as m
ck('origin',Path(m.__file__).resolve(),D/'run_approved.py')
def bad(label,why,fun):
    try:fun()
    except ValueError as e:v=str(e)
    else:v='accepted'
    ck(label,v,why)
def signature(i,func):
    f,=[f for f in ast.parse('\n'.join(raw(i))).body if isinstance(f,ast.FunctionDef) and f.name==func]
    return len(f.args.args)
ck('NDP parent and child signatures',(signature(4406,'supervise'),signature(4406,'worker')),(2,2))
ck('Dense parent and new child signatures',(signature(4408,'supervise'),signature(4456,'worker')),(1,2))
ck('batch pin',json.loads('\n'.join(raw(6174)))['software']['batch_n.py'],ref['4456'][1])
ck('owner original bound',m.f._which(m.DENSE,(m,D/'run_approved.py',ref['4458'][1])) is m,True)
bad('wrong pin','owner-version',lambda:m.f._which(m.DENSE,(m,D/'run_approved.py','f'*64)))
g=1<<30
host=98547527680
ck('sample size administrative source',str(host) in '\n'.join(raw(4450)),True)
sample=dict(version=1,state='sample_only',start_ns=100,end_ns=110,usable_bytes=host,
            hard_headroom_bytes=host,host_bytes=host,quota_microcores=24000000,pid_headroom=12)
growth=21238116352
env=m.b.Envelope(110,130,host,(('other',growth,0),),8*g,2000000,8,50000,2,True)
kw=dict(scratch=1000,inodes=1,tasks=3,minimum_margin=g)
n=m.request('NDPNet',8*g,5*g,15*g,3*g,**kw)
d=m.request('DenseTNT',16*g,3*g,9*g,3*g,**kw)
rows=m.reserve_rows(sample,env,(n,d),120)
ck('paired candidate',rows,(('NDPNet',86400,34359738368,110,130),('DenseTNT',86400,34359738368,110,130)))
less=replace(env,pending=(('other',growth+1,0),))
bad('one byte over joint','insufficient',lambda:m.reserve_rows(sample,less,(n,d),120))
ck('can still take just one',m.reserve_rows(sample,less,(d,),120),rows[1:])
bad('one byte above cell cap','reprice',lambda:m.request('DenseTNT',16*g,3*g,9*g,3*g+1,**kw))
bad('late','generation',lambda:m.reserve_rows(sample,env,(n,),130))
bad('reserve reduced','reserve',lambda:m.reserve_rows(sample,replace(env,reserve=8*g-1),(n,),120))
bad('wall time altered','approved-budget',lambda:m.reserve_rows(sample,env,(replace(n,wall_limit_s=86399),),120))
calls=[]
def batch_worker(handle,api):
    calls.append((handle,api is owner))
    return 0
owner=NS(worker=lambda *a:('old',a))
batch=NS(worker=batch_worker)
ck('new Dense worker',m._dispatch(m.DENSE,owner,'keeper',rows[1],batch),0)
ck('exact call',calls,[('keeper',True)])
bad('do not use old worker','batch-required',lambda:m._dispatch(m.DENSE,owner,'keeper',rows[1],None))
nd=NS(worker=lambda a,b:(a,b),Budget=lambda *a:a)
ck('NDP budget',m._dispatch(m.ND,nd,'acquire',rows[0],None),('acquire',('NDPNet',86400,34359738368)))
bad('different grant','grant',lambda:m._dispatch(m.ND,nd,'acquire',rows[1],None))
r=dict(stages={'total':{'tree_peak_rss_bytes':32*g}})
ck('within limits',m._overrun(rows[0],86400*10**9,r,32*g),dict(elapsed_over=False,observed_rss_over=False))
ck('elapsed over',m._overrun(rows[0],86400*10**9+1,r,32*g),dict(elapsed_over=True,observed_rss_over=False))
ck('observed peak over',m._overrun(rows[0],86400*10**9,r,32*g+1),dict(elapsed_over=False,observed_rss_over=True))
for i in ref:raw(i)
print('Synthetic costs, task slots, quota, scratch and time only. No actual admission.')
print('RESULT: PASS')
