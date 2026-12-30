from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[12]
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
 "4535": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py",
  "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
 ],
 "4599": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/admin_charge.py",
  "c9c6a5366b9a2d1e095a918b0a7951c7b9696e34848fd2351e9ab8214bb82047"
 ],
 "4614": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md",
  "5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23"
 ],
 "4615": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt",
  "8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054"
 ],
 "4620": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/reserve_o.py",
  "d04b4fddff03aaf9127b42379cfff1c5306652e894babef2c782f9c3459fa328"
 ],
 "6196": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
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
 "6443": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py",
  "14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"
 ],
 "6614": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py",
  "89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import importlib.util, json
def load(i):
    spec=importlib.util.spec_from_file_location('pc_bound_'+str(i),T/ref[str(i)][0])
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
def negative(name,key,base,**args):
    try:land.offer(j,a,base,**args)
    except ValueError as e:ck(name,str(e),key)
    else:ck(name,'unexpected acceptance',key)

for k in ref:raw(k)
j,a,land=load(6614),load(4599),load(4620)
p,r=j.p,j.resource
nd,ds='NDPNet','DenseTNT'
gen,place,ext,scr='a'*64,'b'*64,'c'*64,'d'*64
G=1<<30
M=1<<20
B=67108864
wall=86400*10**9
now=120
def fields(name):
    return dict(cell=name,generation=gen,placement=place,ref=('1' if name==nd else '2')*64,
        cpu=2 if name==nd else 3,threads=3,admitted_ns=115,last_check_ns=500,expires_ns=500+wall,
        roles=p.ROLES[name],coverage=p.PROOFS[name],work_bound_bytes=29220745337 if name==nd else 32212254720,
        owner_costs_checked=True,deployment_bound=True,observer_bound=True)
def price(o):return (o.scratch,o.inodes)
print('B1')
# Artificial 4096 unit and one 4096 directory. The other charges are disjoint.
pn=dict(unit=4096,directory_and_metadata_bytes=4096,max_decimal_digits=4300,
        other_control=(4096,4096,1,1), other_private=(12288,4096,5,3))
n=land.offer(j,a,fields(nd),**pn)
ck('ND private beyond floor',price(n),(B+8192,66))
negative('ND missing private','private',fields(nd),**dict(pn,other_private=None))
negative('ND duplicate pricing','storage-fields',dict(fields(nd),scratch=B),**pn)
negative('ND inconsistent reflection','control',fields(nd),**dict(pn,other_control=(4096,4097,1,1)))
# Dense file blocks 8388608, directory 4096. Increment to floor is 58716160.
pd=dict(unit=4096,directory_and_metadata_bytes=4096,max_decimal_digits=None,
        other_control=(58720256,4096,57,2),other_private=(8192,8192,2,2))
d=land.offer(j,a,fields(ds),**pd)
ck('DT inclusive at floor',price(d),(B,64))
negative('DT missing admin node','control',fields(ds),**dict(pd,other_control=(58720256,4096,None,2)))
print('B1 PASS')
print('B2')
def larger(row):
    return land.offer(j,a,fields(ds),**dict(pd,other_control=row))
db=larger((58720257,4096,57,2))
di=larger((58720256,4096,58,2))
ck('DT reprice byte',price(db),(B+1,64))
ck('DT reprice node',price(di),(B,65))
for o in (n,d,db,di):
    ck(o.cell+' other fields intact',all(getattr(o,k)==v for k,v in fields(o.cell).items()),True)
fo=dict(version=1,state='sample_only',start_ns=100,end_ns=110,host_bytes=80*G,
        hard_headroom_bytes=77*G,usable_bytes=73*G,quota_microcores=2000000,
        visible_levels=dict(memory=2,cpu=2,pids=2),affinity_count=2,pid_headroom=8,
        soft_limits=dict(AS=-1,CPU=-1,NPROC=30,NOFILE=50))
data=dict(sample=fo,affinity=[2,3],placement=place,host='newslab-server-241',uid=1000090,
          home=dict(root=r.HOME,device=111,inode=222,free_bytes=200*M,free_inodes=195),
          effective_quota=None,commitments=None)
out=(json.dumps(data,separators=(',',':'))+'\n').encode()
frame=data
q=dict(evidence=scr,home=(1000090,r.HOME,111,222),sampled_ns=110,placement=place,
       coverage='all-applicable',bytes=('remaining',2*B+8192+M),inodes=('remaining',134))
c=dict(raw_sha256=r.sha(out),home=q['home'],placement=place,same_scope=True,scope_evidence='e'*64,
       sampled_ns=110,expires_ns=150,quota=q,available=73*G,spare_cpu_ids=(2,3),
       spare_microcores=2000000,spare_tasks=6,commitment_evidence='f'*64,
       commitments=((ext,2*G,G,M,4),),generation=gen,booked=())
def picked(control,offers):
    res=j.choose(frame,control,now,offers)
    return () if res is None else tuple(res[2])
ck('solo DT exact',picked(dict(c,quota=dict(q,bytes=('remaining',B+M),inodes=('remaining',68))),(d,)),(ds,))
one=dict(c,quota=dict(q,bytes=('remaining',B+M),inodes=('remaining',68)))
ck('over byte cannot use floor',picked(one,(db,)),())
ck('over node cannot use floor',picked(one,(di,)),())
print('B2 PASS')
print('B3')
ck('ND alone before peer',picked(c,(n,)),(nd,))
ck('both at exact net',picked(c,(n,d)),(nd,ds))
ck('one less byte blocks pair',picked(dict(c,quota=dict(q,bytes=('remaining',2*B+8192+M-1))),(n,d)),(nd,))
ck('one less node blocks pair',picked(dict(c,quota=dict(q,inodes=('remaining',133))),(n,d)),(nd,))
print('B3 PASS')
for k in ref:raw(k)
print('RESULT: PASS')
