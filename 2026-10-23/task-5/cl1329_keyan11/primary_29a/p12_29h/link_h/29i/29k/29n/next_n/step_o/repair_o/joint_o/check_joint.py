from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[10]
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
 "4406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py",
  "b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664"
 ],
 "4407": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/single_r3.py",
  "cbeded58a8fdc023edbd29bb668af3f5d492fd665d5f2763a743091753b9ead9"
 ],
 "4456": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/batch_n.py",
  "686ad7b9818ed743164454a471dcef7eeeb22c92c96e4da107fa88701edc7d36"
 ],
 "4535": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py",
  "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
 ],
 "4563": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/engine.py",
  "dc3759e46cf301b7911aee379f04781e815710eaf932ea0ab01b337fd17a6810"
 ],
 "4566": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/control.py",
  "ba79cda570e753407b66a2b352103355eb7e8ca3a9953aa4a2bb3a39125c25f2"
 ],
 "4569": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/SCOPE_JOINT_O.txt",
  "a001766c68bd411e20be332d67d2c0bf0f683110e254c9b39fb5cc76351ba4b8"
 ],
 "4570": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py",
  "89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926"
 ],
 "4571": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/PARENT_ONLY.tsv",
  "48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9"
 ],
 "5922": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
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
 "6294": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "6304": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/CALLS_29O.txt",
  "36431f8aba244718a8ada56c9699f48663f2a6617ff7088f9a8defecea793959"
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
 "6366": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/capacity_29o.sh",
  "fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8"
 ],
 "6429": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/WIRE.txt",
  "c91c6b46e02d1958c8a5b73a25426dddbcf7e2c4f54b34bde9c54d886aaaf380"
 ],
 "6443": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
  "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import json,inspect,importlib.util,ast
from dataclasses import replace
from contextlib import contextmanager
from copy import deepcopy

def load(i):
    spec=importlib.util.spec_from_file_location('pc_check_'+str(i),T/ref[str(i)][0])
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def refuse(label,msg,fn,*a,**kw):
    try:fn(*a,**kw)
    except ValueError as e:ck(label,str(e),msg)
    else:ck(label,'unexpected acceptance',msg)

def signature(i,fn):
    node,=[v for v in ast.parse('\n'.join(src[str(i)])).body if isinstance(v,ast.FunctionDef) and v.name==fn]
    return tuple(x.arg for x in node.args.args)

src={i:raw(i) for i in ref}
j=load(4570)
p=j.p
r=j.resource
dt=load(6305)
ndreq=json.loads('\n'.join(src['6250']))
dtreq=json.loads('\n'.join(src['6307']))
nd,ds='NDPNet','DenseTNT'
gen,place,ext,scr='a'*64,'b'*64,'c'*64,'d'*64
G=1<<30
M=1<<20
top=32*G
wall=86400*10**9
now=120

print('J1')
# Only ordinary local request source bytes. No shell execution or transport.
script=(T/ref['6366'][0]).read_bytes().replace(b'\r\n',b'\n')
fo=dict(version=1,state='sample_only',start_ns=100,end_ns=110,host_bytes=80*G,
        hard_headroom_bytes=77*G,usable_bytes=73*G,quota_microcores=2000000,
        visible_levels=dict(memory=2,cpu=2,pids=2),affinity_count=2,pid_headroom=8,
        soft_limits=dict(AS=-1,CPU=-1,NPROC=30,NOFILE=50))
data=dict(sample=fo,affinity=[2,3],placement=place,host='newslab-server-241',uid=1000090,
          home=dict(root=r.HOME,device=111,inode=222,free_bytes=5*M,free_inodes=64),
          effective_quota=None,commitments=None)
out=(json.dumps(data,separators=(',',':'))+'\n').encode()
meta=dict(n=41,rc=0,host='10.4.42.241',request_sha256=r.sha(script),stdout_sha256=r.sha(out),stderr_sha256=r.sha(b''))
frame=r.receive(script,out,b'',meta,0,41)
ck('original receive to project',frame==data,True)
q=dict(evidence=scr,home=(1000090,r.HOME,111,222),sampled_ns=110,placement=place,
       coverage='all-applicable',bytes=('remaining',3*M),inodes=('remaining',20))
c=dict(raw_sha256=r.sha(out),home=q['home'],placement=place,same_scope=True,scope_evidence='e'*64,
       sampled_ns=110,expires_ns=150,quota=q,available=73*G,spare_cpu_ids=(2,3),
       spare_microcores=2000000,spare_tasks=6,commitment_evidence='f'*64,
       commitments=((ext,2*G,G,M,4),),generation=gen,booked=())
n=p.Offer(nd,gen,place,'1'*64,2,3,M,8,115,500,500+wall,tuple(ndreq['roles']),p.PROOFS[nd],
          ndreq['resource']['work_bytes_estimate'],True,True,True)
d=p.Offer(ds,gen,place,'2'*64,3,3,M,8,115,500,500+wall,dt.ROLES,p.PROOFS[ds],
          dt.PENDING-dt.SLACK,True,True,True)
# Simulate one original critical section. Never issue an actual reservation.
event=[]
@contextmanager
def fake_allocation():
    event.append('enter')
    try:yield c
    finally:event.append('leave')
with fake_allocation() as locked:
    both=j.choose(frame,locked,now,(n,d))
    s,group,alloc=both
    echoes=deepcopy(alloc)
    event.append(tuple(echoes))
ck('one atomic projection',event,['enter',(nd,ds),'leave'])
ck('net disk bounds',(s.quota,s.free_bytes,s.free_inodes),(2*M,4*M,16))
ck('projected CPU/tasks',(s.spare_microcores,s.spare_tasks,s.cpu_ids),(2000000,6,(2,3)))
ck('installed bytes already charged',s.pending==((ext,2*G,G),),True)
peer=dict(c,spare_cpu_ids=(3,),spare_microcores=1000000,spare_tasks=3,
          commitments=c['commitments']+((n.ref,top,5*G,M,8),),booked=((nd,n.ref,2),),available=68*G)
one=j.choose(frame,peer,now,(d,))
ck('booked peer net once',(one[0].quota,one[0].free_bytes,one[0].free_inodes,one[0].spare_tasks,
                           one[0].spare_microcores),(M,3*M,8,3,1000000))
ck('peer remaining growth',dt.capacity(one[2][ds]['resources']),28*G)
refuse('peer absent from commitments','ledger',j.choose,frame,dict(peer,commitments=c['commitments']),now,(d,))
refuse('booked CPU leaked','ledger',j.choose,frame,dict(peer,spare_cpu_ids=(2,3)),now,(d,))
refuse('peer offered again','already-booked',j.choose,frame,peer,now,(n,d))
refuse('frame substitution','scope',j.choose,frame,dict(c,raw_sha256=ext),now,(n,d))
print('J1 PASS')

print('J2')
def selected(control,ready):
    plan=j.choose(frame,control,now,ready)
    return tuple(plan[2]) if plan is not None else ()
ck('two selected',tuple(alloc),(nd,ds))
ck('only one admitted CPU',selected(dict(c,spare_cpu_ids=(3,)),(n,d)),(ds,))
ck('two alternatives same core',selected(c,(n,replace(d,cpu=2))),(nd,))
ck('one cell ready',selected(c,(n,)),(nd,))
ck('priority when only one fits',selected(dict(c,spare_tasks=5),(d,n)),(ds,))
ck('independent smaller fits',selected(dict(c,quota=dict(q,bytes=('remaining',2*M))),
                                      (replace(n,scratch=2*M),d)),(ds,))
ck('nothing issuable',selected(dict(c,quota=dict(q,bytes=('remaining',M))),(n,d)),())
ck('no usable CPU',selected(dict(c,spare_cpu_ids=()),(n,d)),())
refuse('changed observation','generation',j.choose,frame,dict(c,generation='9'*64),now,(n,d))
refuse('not in one-cell selection','unselected',j.committed,one,nd,echoes[nd],now)
refuse('commit after deadline','expired',j.committed,both,ds,echoes[ds],150)
print('J2 PASS')
print('J3')
terms=j.nd_terms(both,echoes[nd],now)
# Fresh module instance as in the original separate protected parent.
u=load(6282)
ck('separate budget instance',u.b is j.U.b,False)
env=u.b.Envelope(**terms['scope'])
chosen=tuple(u.b.Need(**x) for x in terms['chosen'])
ck('original row in other instance',u.f.row_for(nd,terms['sample'],env,chosen,now),echoes[nd]['row'])
ck('group shape',tuple(x.cell for x in chosen),(nd,ds))
ck('runtime two args only',signature(4406,'supervise'),('entry','entry_digest'))
ck('chain through one child',signature(5922,'supervise'),('name','entry','digest'))
ck('original worker receives provider',signature(4563,'worker'),('acquire',))
a=p.nd_args(s,group,now,root='/toy/nd/t5',entry_digest='6'*64,keeper_digest='7'*64)
owner=(object(),'/toy/runtime_n.py','8'*64)
bound=inspect.signature(u.parent).bind(nd,owner,a['parent_args'],'/toy/attempt',terms['sample'],env,
                                       chosen,terms['confirmed_row'])
ck('parent args at boundary',bound.arguments['args']==('/toy/nd/t5/'+ndreq['relative_package']+'/entry_n.py','6'*64),True)
ck('no extra supervisor argument',tuple(bound.arguments),('name','owner','args','attempt','sample','scope','chosen','confirmed_row'))
refuse('wrong CPU in authenticated echo','allocation',j.nd_terms,both,dict(echoes[nd],cpu=3),now)
refuse('wrong reservation in echo','allocation',j.nd_terms,both,dict(echoes[nd],ref=ext),now)
keys=('total','read','project-and-draw')+tuple(w+'/'+v for w in ('AB','none','A','B')
      for v in ('generate','fit-combine','fixed','profile'))
stages={k:dict(seconds=1,tree_peak_rss_bytes=100,misses=0,status='ok') for k in keys}
stages['total'].update(seconds=18,tree_peak_rss_bytes=200)
report=dict(terminal='ok',worker_exit=0,sample_misses=0,unmeasured=[],failed_stages=[],stages=stages)
end=dict(start_ns=121,end_ns=121+wall,elapsed_ns=wall,max_child_rss_bytes=top,
         child_cpu_seconds=3,report=deepcopy(report))
clear=dict(elapsed_over=False,observed_rss_over=False)
rss=dict(clear,observed_rss_over=True)
late=dict(clear,elapsed_over=True)
nr=echoes[nd]['row']
ck('native end fields',j.nd_limits(nr,end,clear,report),clear)
ck('retain excessive native peak',j.nd_limits(nr,dict(end,max_child_rss_bytes=top+1),rss,report),rss)
refuse('incorrect saved limit','nd-limits',j.nd_limits,nr,end,rss,report)
refuse('wrong original report','nd-end',j.nd_limits,nr,dict(end,report={}),clear,report)
print('J3 PASS')

print('J4')
delta=j.dense_delta(both,echoes[ds],now,'9'*64)
resources=delta['resources']
ck('committed joint to Dense capacity',dt.capacity(resources),33*G)
ck('raw side bounds after peer',(resources['quota'],resources['free_bytes'],resources['free_inodes']),(M,3*M,8))
ck('two paths same net disk CPU tasks',all(resources[k]==one[2][ds]['resources'][k]
   for k in ('quota','free_bytes','free_inodes','cores','tasks')),True)
ck('Dense unsigned only',('grant' in delta, dtreq['template']['grant']),(False,None))
ck('Dense render binding',signature(6306,'render'),('root','approval','expected_digest','approved_python_digest','at_ns'))
ck('Dense original parent',signature(6308,'supervise'),('parent',))
ck('Dense batch arity',len(signature(4456,'worker')),2)
refuse('wrong generation in echo','allocation',j.dense_delta,both,dict(echoes[ds],generation=ext),now,'9'*64)
lease='5'*64
wait=dict(lease=lease,exit=0,elapsed_ns=wall,child_peak_kib=top//1024,user_s=1,system_s=2)
dr=echoes[ds]['row']
ck('same original wait',j.dense_limits(dr,wait,report,lease),clear)
ck('retain time flag',j.dense_limits(dr,dict(wait,elapsed_ns=wall+1),report,lease),late)
refuse('different lease','dense-lease',j.dense_limits,dr,dict(wait,lease=ext),report,lease)
print('J4 PASS')

print('J5')
for name in (nd,ds):
    key=(name,'exercise','toy','alias',2)
    values=dict(wrapper_exit=0,parent_exit=0,worker_exit=0,flags=clear)
    ck(name+' match',j.close_index(key,key,**values)==key,True)
    for pos in range(5):
        changed=list(key)
        changed[pos]=3 if pos==4 else 'other'
        refuse(name+' changed association '+str(pos),'index',j.close_index,key,tuple(changed),**values)
    for k in ('wrapper_exit','parent_exit','worker_exit'):
        for code in (None,1):
            refuse(name+' '+k+' '+str(code),'exit',j.close_index,key,key,**dict(values,**{k:code}))
    refuse(name+' peak hold','hold',j.close_index,key,key,**dict(values,flags=rss))
    refuse(name+' wall hold','hold',j.close_index,key,key,**dict(values,flags=late))
    refuse(name+' missing flags','hold',j.close_index,key,key,**dict(values,flags={}))
print('J5 PASS')
for i in ref:raw(i)
print('RESULT: PASS')
